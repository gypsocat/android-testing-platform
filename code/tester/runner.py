import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from playwright.sync_api import (
    Browser,
    ConsoleMessage,
    Page,
    Request,
    Response,
    TimeoutError,
    sync_playwright,
)


DEFAULT_TIMEOUT_MS = 8_000
NAVIGATION_TIMEOUT_MS = 20_000
MAX_PAGES = 5
MAX_INPUTS_PER_PAGE = 5
MAX_SELECTS_PER_PAGE = 3
MAX_BUTTONS_PER_PAGE = 5


@dataclass
class TestRunResult:
    artifacts_dir: Path
    steps: list[dict[str, Any]]
    errors: list[dict[str, Any]]


def _safe_name(value: str, fallback: str) -> str:
    cleaned = "".join(
        character if character.isalnum() or character in "-_" else "-"
        for character in value
    ).strip("-")
    return cleaned[:80] or fallback


def _record_step(
    steps: list[dict[str, Any]],
    page: Page,
    artifacts_dir: Path,
    *,
    action: str,
    target: str,
    detail: str = "",
) -> None:
    screenshot_name = f"{len(steps) + 1:02d}-{_safe_name(action, 'step')}.png"
    screenshot_path = artifacts_dir / screenshot_name
    try:
        page.screenshot(path=str(screenshot_path), full_page=True)
    except Exception:
        screenshot_name = ""

    steps.append(
        {
            "index": len(steps) + 1,
            "action": action,
            "target": target,
            "detail": detail,
            "screenshot": screenshot_name,
            "url": page.url,
        }
    )


def _record_error(
    errors: list[dict[str, Any]],
    *,
    error_type: str,
    message: str,
    page: Page | None = None,
    detail: dict[str, Any] | None = None,
) -> None:
    error: dict[str, Any] = {
        "index": len(errors) + 1,
        "type": error_type,
        "message": message[:4000],
    }
    if page is not None:
        error["url"] = page.url
    if detail:
        error.update(detail)
    errors.append(error)


def _attach_error_listeners(page: Page, errors: list[dict[str, Any]]) -> None:
    def on_page_error(exception: Exception) -> None:
        _record_error(
            errors,
            error_type="javascript-error",
            message=str(exception),
            page=page,
        )

    def on_console(message: ConsoleMessage) -> None:
        if message.type != "error":
            return
        _record_error(
            errors,
            error_type="console-error",
            message=message.text,
            page=page,
            detail={"location": message.location},
        )

    def on_request_failed(request: Request) -> None:
        failure = request.failure
        _record_error(
            errors,
            error_type="network-error",
            message=failure or "Request failed",
            page=page,
            detail={
                "request_url": request.url,
                "method": request.method,
                "resource_type": request.resource_type,
            },
        )

    def on_response(response: Response) -> None:
        if response.status < 500:
            return
        _record_error(
            errors,
            error_type="http-5xx",
            message=f"HTTP {response.status} {response.status_text}",
            page=page,
            detail={
                "request_url": response.url,
                "method": response.request.method,
                "resource_type": response.request.resource_type,
                "status": response.status,
                "status_text": response.status_text,
            },
        )

    def on_crash() -> None:
        _record_error(
            errors,
            error_type="page-crash",
            message="Page crashed during the test",
            page=page,
        )

    page.on("pageerror", on_page_error)
    page.on("console", on_console)
    page.on("requestfailed", on_request_failed)
    page.on("response", on_response)
    page.on("crash", on_crash)


def _control_label(control: Any, fallback: str) -> str:
    for attribute in ("aria-label", "name", "placeholder", "id", "type"):
        value = control.get_attribute(attribute)
        if value:
            return value
    text = control.inner_text().strip()
    return text[:80] or fallback


def _exercise_inputs(
    page: Page,
    steps: list[dict[str, Any]],
    artifacts_dir: Path,
    errors: list[dict[str, Any]],
) -> None:
    inputs = page.locator("input:visible").all()
    for index, control in enumerate(inputs[:MAX_INPUTS_PER_PAGE]):
        input_type = (control.get_attribute("type") or "text").lower()
        target = _control_label(control, f"input[{index}]")
        if input_type in {"hidden", "submit", "button", "reset", "file", "image"}:
            continue

        try:
            if input_type in {"checkbox", "radio"}:
                if not control.is_checked():
                    control.check(timeout=DEFAULT_TIMEOUT_MS)
                action = "check-input"
                detail = f"type={input_type}"
            else:
                value = (
                    "test@example.com"
                    if input_type == "email" or "email" in target.lower()
                    else "Test input"
                )
                control.fill(value, timeout=DEFAULT_TIMEOUT_MS)
                action = "fill-input"
                detail = f"type={input_type}"
            _record_step(
                steps,
                page,
                artifacts_dir,
                action=action,
                target=target,
                detail=detail,
            )
        except Exception as exc:
            _record_error(
                errors,
                error_type="input-error",
                message=str(exc),
                page=page,
                detail={"target": target},
            )
            _record_step(
                steps,
                page,
                artifacts_dir,
                action="input-error",
                target=target,
                detail=str(exc),
            )


def _exercise_selects(
    page: Page,
    steps: list[dict[str, Any]],
    artifacts_dir: Path,
    errors: list[dict[str, Any]],
) -> None:
    selects = page.locator("select:visible").all()
    for index, control in enumerate(selects[:MAX_SELECTS_PER_PAGE]):
        target = _control_label(control, f"select[{index}]")
        try:
            options = control.locator("option").all()
            if len(options) <= 1:
                continue
            option_value = options[1].get_attribute("value")
            if option_value is None:
                continue
            control.select_option(option_value, timeout=DEFAULT_TIMEOUT_MS)
            _record_step(
                steps,
                page,
                artifacts_dir,
                action="select-option",
                target=target,
                detail=f"value={option_value}",
            )
        except Exception as exc:
            _record_error(
                errors,
                error_type="select-error",
                message=str(exc),
                page=page,
                detail={"target": target},
            )
            _record_step(
                steps,
                page,
                artifacts_dir,
                action="select-error",
                target=target,
                detail=str(exc),
            )


def _exercise_buttons(
    page: Page,
    steps: list[dict[str, Any]],
    artifacts_dir: Path,
    errors: list[dict[str, Any]],
) -> None:
    buttons = page.locator("button:visible, input[type=button]:visible").all()
    for index, control in enumerate(buttons[:MAX_BUTTONS_PER_PAGE]):
        target = _control_label(control, f"button[{index}]")
        try:
            if not control.is_enabled():
                continue
            control.click(timeout=DEFAULT_TIMEOUT_MS)
            page.wait_for_timeout(250)
            _record_step(
                steps,
                page,
                artifacts_dir,
                action="click-button",
                target=target,
            )
        except Exception as exc:
            _record_error(
                errors,
                error_type="button-error",
                message=str(exc),
                page=page,
                detail={"target": target},
            )
            _record_step(
                steps,
                page,
                artifacts_dir,
                action="button-error",
                target=target,
                detail=str(exc),
            )


def _exercise_controls(
    page: Page,
    steps: list[dict[str, Any]],
    artifacts_dir: Path,
    errors: list[dict[str, Any]],
) -> None:
    _exercise_inputs(page, steps, artifacts_dir, errors)
    _exercise_selects(page, steps, artifacts_dir, errors)
    _exercise_buttons(page, steps, artifacts_dir, errors)


def _same_origin_links(page: Page, origin: str) -> list[dict[str, str]]:
    links = page.locator("a[href]:visible").evaluate_all(
        """elements => elements.map(element => ({
            href: element.href,
            text: (element.textContent || '').trim()
        }))"""
    )
    return [
        link
        for link in links
        if urlparse(link["href"]).netloc == origin
        and urlparse(link["href"]).scheme in {"http", "https"}
    ]


def _visit_pages(
    page: Page,
    origin: str,
    steps: list[dict[str, Any]],
    artifacts_dir: Path,
    errors: list[dict[str, Any]],
) -> None:
    visited: set[str] = {page.url}
    pending = _same_origin_links(page, origin)

    while pending and len(visited) < MAX_PAGES:
        link = pending.pop(0)
        href = link["href"].split("#", maxsplit=1)[0]
        if href in visited:
            continue
        visited.add(href)
        try:
            page.goto(href, wait_until="domcontentloaded", timeout=NAVIGATION_TIMEOUT_MS)
            _record_step(
                steps,
                page,
                artifacts_dir,
                action="open-link",
                target=link["text"] or href,
                detail=href,
            )
            _exercise_controls(page, steps, artifacts_dir, errors)
            pending.extend(_same_origin_links(page, origin))
        except TimeoutError:
            _record_error(
                errors,
                error_type="navigation-timeout",
                message=f"Navigation timed out: {href}",
                page=page,
                detail={"target": href},
            )
            _record_step(
                steps,
                page,
                artifacts_dir,
                action="navigation-timeout",
                target=href,
            )
        except Exception as exc:
            _record_error(
                errors,
                error_type="navigation-error",
                message=str(exc),
                page=page,
                detail={"target": href},
            )
            _record_step(
                steps,
                page,
                artifacts_dir,
                action="navigation-error",
                target=href,
                detail=str(exc),
            )


def run_test(url: str, task_id: int, output_root: Path) -> TestRunResult:
    artifacts_dir = output_root / str(task_id)
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    steps: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []

    try:
        with sync_playwright() as playwright:
            proxy_server = os.getenv("TEST_BROWSER_PROXY")
            proxy = (
                {"server": proxy_server, "bypass": "localhost,127.0.0.1,[::1]"}
                if proxy_server
                else None
            )
            browser: Browser = playwright.chromium.launch(headless=True, proxy=proxy)
            context = browser.new_context(
                viewport={"width": 1440, "height": 900},
                ignore_https_errors=True,
            )
            context.set_default_timeout(DEFAULT_TIMEOUT_MS)
            page = context.new_page()
            _attach_error_listeners(page, errors)
            try:
                try:
                    page.goto(
                        url,
                        wait_until="domcontentloaded",
                        timeout=NAVIGATION_TIMEOUT_MS,
                    )
                    _record_step(
                        steps,
                        page,
                        artifacts_dir,
                        action="open-page",
                        target=url,
                        detail=page.title(),
                    )
                    _exercise_controls(page, steps, artifacts_dir, errors)
                    _visit_pages(
                        page,
                        urlparse(url).netloc,
                        steps,
                        artifacts_dir,
                        errors,
                    )
                except TimeoutError as exc:
                    _record_error(
                        errors,
                        error_type="navigation-timeout",
                        message=str(exc),
                        page=page,
                        detail={"target": url},
                    )
                    raise
                except Exception as exc:
                    _record_error(
                        errors,
                        error_type="navigation-error",
                        message=str(exc),
                        page=page,
                        detail={"target": url},
                    )
                    raise
            finally:
                context.close()
                browser.close()
    finally:
        (artifacts_dir / "steps.json").write_text(
            json.dumps(steps, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        (artifacts_dir / "errors.json").write_text(
            json.dumps(errors, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    return TestRunResult(artifacts_dir=artifacts_dir, steps=steps, errors=errors)
