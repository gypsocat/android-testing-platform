# Codex conversation

## User

分析android-testing-platform文件夹里的项目的架构和实现功能，列出与本项目的区别，各自的优劣，android-testing-platform是本项目的最终实现必须包含的项目功能

## Assistant

我会先梳理仓库结构和文档，再对照 `android-testing-platform` 的模块、功能与实现方式。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem -Force | Select-Object Mode,Length,LastWriteTime,Name; rg --files -g AGENTS.md -g README* -g 'pom.xml' -g 'build.gradle*' -g 'settings.gradle*' -g 'package.json'"
    status: Completed · exit 0
      
      README.md
      ai\README.md
      windows_worker\README.md
      reports\README.md
      backend\README.md
      frontend\README.md
      frontend\package.json
      tester\README.md
      android-testing-platform\README.md
      frontend\node_modules\@jridgewell\gen-mapping\README.md
      frontend\node_modules\@jridgewell\gen-mapping\package.json
      frontend\node_modules\@jridgewell\resolve-uri\README.md
      frontend\node_modules\@jridgewell\resolve-uri\package.json
      frontend\node_modules\@jridgewell\sourcemap-codec\package.json
      frontend\node_modules\@jridgewell\sourcemap-codec\README.md
      frontend\node_modules\@jridgewell\trace-mapping\package.json
      frontend\node_modules\@jridgewell\trace-mapping\README.md
      frontend\node_modules\csstype\README.md
      frontend\node_modules\js-tokens\README.md
      frontend\node_modules\@alloc\quick-lru\package.json
      frontend\node_modules\fastq\README.md
      frontend\node_modules\csstype\package.json
      frontend\node_modules\anymatch\README.md
      frontend\node_modules\anymatch\package.json
      frontend\node_modules\js-tokens\package.json
      frontend\node_modules\fastq\package.json
      frontend\node_modules\busboy\README.md
      frontend\node_modules\busboy\package.json
      frontend\node_modules\fast-glob\README.md
      frontend\node_modules\fast-glob\package.json
      frontend\node_modules\@next\swc-linux-x64-gnu\README.md
      frontend\node_modules\@nodelib\fs.walk\README.md
      frontend\node_modules\nanoid\url-alphabet\package.json
      frontend\node_modules\jiti\README.md
      frontend\node_modules\@next\swc-linux-x64-gnu\package.json
      frontend\node_modules\nanoid\README.md
      frontend\node_modules\nanoid\package.json
      frontend\node_modules\nanoid\non-secure\package.json
      frontend\node_modules\@types\react-dom\README.md
      frontend\node_modules\@types\react-dom\package.json
      frontend\node_modules\cssesc\README.md
      frontend\node_modules\cssesc\package.json
      frontend\node_modules\jiti\package.json
      frontend\node_modules\@nodelib\fs.walk\package.json
      frontend\node_modules\any-promise\README.md
      frontend\node_modules\nanoid\async\package.json
      frontend\node_modules\browserslist\README.md
      frontend\node_modules\browserslist\package.json
      frontend\node_modules\any-promise\package.json
      frontend\node_modules\@next\env\README.md
      frontend\node_modules\@next\env\package.json
      frontend\node_modules\braces\README.md
      frontend\node_modules\braces\package.json
      frontend\node_modules\mz\README.md
      frontend\node_modules\mz\package.json
      frontend\node_modules\micromatch\README.md
      frontend\node_modules\micromatch\package.json
      frontend\node_modules\merge2\README.md
      frontend\node_modules\merge2\package.json
      frontend\node_modules\binary-extensions\package.json
      frontend\node_modules\loose-envify\README.md
      frontend\node_modules\baseline-browser-mapping\README.md
      frontend\node_modules\baseline-browser-mapping\package.json
      frontend\node_modules\fast-glob\node_modules\glob-parent\README.md
      frontend\node_modules\fast-glob\node_modules\glob-parent\package.json
      frontend\node_modules\loose-envify\package.json
      frontend\node_modules\lines-and-columns\README.md
      frontend\node_modules\lines-and-columns\package.json
      frontend\node_modules\@types\react\README.md
      frontend\node_modules\@types\react\package.json
      frontend\node_modules\caniuse-lite\README.md
      frontend\node_modules\caniuse-lite\package.json
      frontend\node_modules\lilconfig\package.json
      frontend\node_modules\is-number\README.md
      frontend\node_modules\is-number\package.json
      frontend\node_modules\@swc\helpers\_\_class_private_field_init\package.json
      frontend\node_modules\escalade\package.json
      frontend\node_modules\is-glob\README.md
      frontend\node_modules\is-glob\package.json
      frontend\node_modules\@swc\helpers\_\_class_private_field_get\package.json
      frontend\node_modules\@swc\helpers\_\_write_only_error\package.json
      frontend\node_modules\is-extglob\README.md
      frontend\node_modules\commander\package.json
      frontend\node_modules\@nodelib\fs.stat\README.md
      frontend\node_modules\@nodelib\fs.stat\package.json
      frontend\node_modules\is-extglob\package.json
      frontend\node_modules\@types\prop-types\README.md
      frontend\node_modules\@types\prop-types\package.json
      frontend\node_modules\es-errors\README.md
      frontend\node_modules\es-errors\package.json
      frontend\node_modules\@swc\helpers\_\_wrap_native_super\package.json
      frontend\node_modules\client-only\package.json
      frontend\node_modules\electron-to-chromium\README.md
      frontend\node_modules\electron-to-chromium\package.json
      frontend\node_modules\@swc\helpers\_\_wrap_async_generator\package.json
      frontend\node_modules\autoprefixer\README.md
      frontend\node_modules\autoprefixer\package.json
      frontend\node_modules\dlv\README.md
      frontend\node_modules\dlv\package.json
      frontend\node_modules\@swc\helpers\_\_class_private_field_destructure\package.json
      frontend\node_modules\@swc\helpers\_\_using\package.json
      frontend\node_modules\is-core-module\README.md
      frontend\node_modules\is-core-module\package.json
      frontend\node_modules\@swc\helpers\_\_class_name_tdz_error\package.json
      frontend\node_modules\didyoumean\README.md
      frontend\node_modules\didyoumean\package.json
      frontend\node_modules\@swc\helpers\_\_update\package.json
      frontend\node_modules\is-binary-path\package.json
      frontend\node_modules\@swc\helpers\_\_class_extract_field_descriptor\package.json
      frontend\node_modules\function-bind\README.md
      frontend\node_modules\function-bind\package.json
      frontend\node_modules\@swc\helpers\_\_unsupported_iterable_to_array\package.json
      frontend\node_modules\@swc\helpers\_\_class_check_private_static_field_descriptor\package.json
      frontend\node_modules\chokidar\README.md
      frontend\node_modules\chokidar\package.json
      frontend\node_modules\hasown\README.md
      frontend\node_modules\hasown\package.json
      frontend\node_modules\@nodelib\fs.scandir\README.md
      frontend\node_modules\@nodelib\fs.scandir\package.json
      frontend\node_modules\@swc\helpers\_\_type_of\package.json
      frontend\node_modules\fraction.js\README.md
      frontend\node_modules\fraction.js\package.json
      frontend\node_modules\@swc\helpers\_\_class_check_private_static_access\package.json
      frontend\node_modules\fill-range\README.md
      frontend\node_modules\fill-range\package.json
      frontend\node_modules\graceful-fs\README.md
      frontend\node_modules\graceful-fs\package.json
      frontend\node_modules\@swc\helpers\_\_ts_values\package.json
      frontend\node_modules\@swc\helpers\_\_class_call_check\package.json
      frontend\node_modules\arg\README.md
      frontend\node_modules\arg\package.json
      frontend\node_modules\glob-parent\README.md
      frontend\node_modules\glob-parent\package.json
      frontend\node_modules\@swc\helpers\_\_ts_param\package.json
      frontend\node_modules\pirates\README.md
      frontend\node_modules\pirates\package.json
      frontend\node_modules\camelcase-css\README.md
      frontend\node_modules\camelcase-css\package.json
      frontend\node_modules\@swc\helpers\_\_class_apply_descriptor_update\package.json
      frontend\node_modules\readdirp\README.md
      frontend\node_modules\readdirp\package.json
      frontend\node_modules\@swc\helpers\_\_ts_metadata\package.json
      frontend\node_modules\@swc\helpers\_\_class_apply_descriptor_set\package.json
      frontend\node_modules\picomatch\README.md
      frontend\node_modules\picomatch\package.json
      frontend\node_modules\read-cache\README.md
      frontend\node_modules\read-cache\package.json
      frontend\node_modules\@swc\helpers\_\_ts_generator\package.json
      frontend\node_modules\@swc\helpers\_\_class_apply_descriptor_get\package.json
      frontend\node_modules\chokidar\node_modules\glob-parent\README.md
      frontend\node_modules\chokidar\node_modules\glob-parent\package.json
      frontend\node_modules\picocolors\README.md
      frontend\node_modules\@swc\helpers\_\_ts_decorate\package.json
      frontend\node_modules\picocolors\package.json
      frontend\node_modules\resolve\test\resolver\symlinked\package\package.json
      frontend\node_modules\@swc\helpers\_\_class_apply_descriptor_destructure\package.json
      frontend\node_modules\path-parse\README.md
      frontend\node_modules\path-parse\package.json
      frontend\node_modules\@swc\helpers\_\_to_property_key\package.json
      frontend\node_modules\object-hash\package.json
      frontend\node_modules\@swc\helpers\_\_check_private_redeclaration\package.json
      frontend\node_modules\normalize-path\README.md
      frontend\node_modules\normalize-path\package.json
      frontend\node_modules\react-dom\README.md
      frontend\node_modules\react-dom\package.json
      frontend\node_modules\@swc\helpers\_\_to_primitive\package.json
      frontend\node_modules\object-assign\package.json
      frontend\node_modules\node-releases\README.md
      frontend\node_modules\node-releases\package.json
      frontend\node_modules\normalize-range\package.json
      frontend\node_modules\@swc\helpers\_\_to_consumable_array\package.json
      frontend\node_modules\postcss-nested\README.md
      frontend\node_modules\postcss-nested\package.json
      frontend\node_modules\@swc\helpers\_\_await_value\package.json
      frontend\node_modules\@types\node\README.md
      frontend\node_modules\@swc\helpers\_\_await_async_generator\package.json
      frontend\node_modules\@types\node\package.json
      frontend\node_modules\postcss-js\README.md
      frontend\node_modules\postcss-js\package.json
      frontend\node_modules\@swc\helpers\_\_to_array\package.json
      frontend\node_modules\util-deprecate\README.md
      frontend\node_modules\util-deprecate\package.json
      frontend\node_modules\postcss-import\README.md
      frontend\node_modules\postcss-import\package.json
      frontend\node_modules\@swc\helpers\_\_apply_decorated_descriptor\package.json
      frontend\node_modules\postcss\README.md
      frontend\node_modules\postcss\package.json
      frontend\node_modules\@swc\helpers\_\_throw\package.json
      frontend\node_modules\resolve\test\resolver\nested_symlinks\mylib\package.json
      frontend\node_modules\@swc\helpers\_\index\package.json
      frontend\node_modules\react\README.md
      frontend\node_modules\react\package.json
      frontend\node_modules\update-browserslist-db\README.md
      frontend\node_modules\update-browserslist-db\package.json
      frontend\node_modules\next\README.md
      frontend\node_modules\next\package.json
      frontend\node_modules\queue-microtask\README.md
      frontend\node_modules\queue-microtask\package.json
      frontend\node_modules\@swc\helpers\_\_async_to_generator\package.json
      frontend\node_modules\@swc\helpers\_\_array_with_holes\package.json
      frontend\node_modules\@swc\helpers\_\_tagged_template_literal_loose\package.json
      frontend\node_modules\postcss-value-parser\README.md
      frontend\node_modules\postcss-value-parser\package.json
      frontend\node_modules\@swc\helpers\_\_array_without_holes\package.json
      frontend\node_modules\resolve\test\resolver\multirepo\packages\package-b\package.json
      frontend\node_modules\resolve\package.json
      frontend\node_modules\@swc\helpers\_\_tagged_template_literal\package.json
      frontend\node_modules\next\node_modules\postcss\README.md
      frontend\node_modules\next\node_modules\postcss\package.json
      frontend\node_modules\@swc\helpers\_\_async_iterator\package.json
      frontend\node_modules\resolve\test\resolver\multirepo\packages\package-a\package.json
      frontend\node_modules\resolve\test\resolver\multirepo\package.json
      frontend\node_modules\@swc\helpers\_\_super_prop_base\package.json
      frontend\node_modules\resolve\test\resolver\invalid_main\package.json
      frontend\node_modules\@swc\helpers\_\_async_generator_delegate\package.json
      frontend\node_modules\undici-types\README.md
      frontend\node_modules\undici-types\package.json
      frontend\node_modules\@swc\helpers\_\_sliced_to_array_loose\package.json
      frontend\node_modules\resolve\test\resolver\incorrect_main\package.json
      frontend\node_modules\@swc\helpers\_\_async_generator\package.json
      frontend\node_modules\@swc\helpers\_\_array_like_to_array\package.json
      frontend\node_modules\@swc\helpers\_\_sliced_to_array\package.json
      frontend\node_modules\resolve\test\resolver\false_main\package.json
      frontend\node_modules\typescript\README.md
      frontend\node_modules\typescript\package.json
      frontend\node_modules\@swc\helpers\_\_assert_this_initialized\package.json
      frontend\node_modules\resolve\test\resolver\dot_slash_main\package.json
      frontend\node_modules\@swc\helpers\_\_apply_decs_2203_r\package.json
      frontend\node_modules\postcss-selector-parser\README.md
      frontend\node_modules\postcss-selector-parser\package.json
      frontend\node_modules\@swc\helpers\_\_skip_first_generator_next\package.json
      frontend\node_modules\resolve\test\resolver\dot_main\package.json
      frontend\node_modules\resolve\test\resolver\baz\package.json
      frontend\node_modules\@swc\helpers\_\_set_prototype_of\package.json
      frontend\node_modules\resolve\test\resolver\browser_field\package.json
      frontend\node_modules\source-map-js\README.md
      frontend\node_modules\source-map-js\package.json
      frontend\node_modules\@swc\helpers\_\_get_prototype_of\package.json
      frontend\node_modules\@swc\helpers\_\_set\package.json
      frontend\node_modules\@swc\helpers\_\_class_static_private_method_get\package.json
      frontend\node_modules\tinyglobby\README.md
      frontend\node_modules\tinyglobby\package.json
      frontend\node_modules\@swc\helpers\package.json
      frontend\node_modules\@swc\helpers\_\_read_only_error\package.json
      frontend\node_modules\supports-preserve-symlinks-flag\README.md
      frontend\node_modules\supports-preserve-symlinks-flag\package.json
      frontend\node_modules\@swc\helpers\_\_possible_constructor_return\package.json
      frontend\node_modules\scheduler\README.md
      frontend\node_modules\scheduler\package.json
      frontend\node_modules\resolve\test\module_dir\zmodules\bbb\package.json
      frontend\node_modules\@swc\helpers\_\_object_without_properties_loose\package.json
      frontend\node_modules\tinyglobby\node_modules\picomatch\README.md
      frontend\node_modules\tinyglobby\node_modules\picomatch\package.json
      frontend\node_modules\@swc\helpers\_\_class_static_private_field_update\package.json
      frontend\node_modules\@swc\helpers\_\_object_without_properties\package.json
      frontend\node_modules\tinyglobby\node_modules\fdir\README.md
      frontend\node_modules\tinyglobby\node_modules\fdir\package.json
      frontend\node_modules\sucrase\README.md
      frontend\node_modules\sucrase\package.json
      frontend\node_modules\run-parallel\README.md
      frontend\node_modules\run-parallel\package.json
      frontend\node_modules\@swc\helpers\_\_object_spread_props\package.json
      frontend\node_modules\@swc\helpers\_\_object_spread\package.json
      frontend\node_modules\thenify-all\README.md
      frontend\node_modules\thenify-all\package.json
      frontend\node_modules\@swc\helpers\_\_object_destructuring_empty\package.json
      frontend\node_modules\styled-jsx\package.json
      frontend\node_modules\thenify\README.md
      frontend\node_modules\thenify\package.json
      frontend\node_modules\streamsearch\README.md
      frontend\node_modules\streamsearch\package.json
      frontend\node_modules\@swc\helpers\_\_non_iterable_spread\package.json
      frontend\node_modules\@swc\helpers\_\_non_iterable_rest\package.json
      frontend\node_modules\@swc\helpers\_\_class_static_private_field_spec_set\package.json
      frontend\node_modules\@swc\helpers\_\_new_arrow_check\package.json
      frontend\node_modules\@swc\helpers\_\_jsx\package.json
      frontend\node_modules\@swc\helpers\_\_iterable_to_array_limit_loose\package.json
      frontend\node_modules\@swc\helpers\_\_iterable_to_array_limit\package.json
      frontend\node_modules\@swc\helpers\_\_iterable_to_array\package.json
      frontend\node_modules\@swc\helpers\_\_is_native_reflect_construct\package.json
      frontend\node_modules\@swc\helpers\_\_is_native_function\package.json
      frontend\node_modules\tailwindcss\src\value-parser\README.md
      frontend\node_modules\@swc\helpers\_\_interop_require_wildcard\package.json
      frontend\node_modules\@swc\helpers\_\_interop_require_default\package.json
      frontend\node_modules\@swc\counter\README.md
      frontend\node_modules\@swc\counter\package.json
      frontend\node_modules\@swc\helpers\_\_instanceof\package.json
      frontend\node_modules\@swc\helpers\_\_initializer_warning_helper\package.json
      frontend\node_modules\@swc\helpers\_\_class_private_field_update\package.json
      frontend\node_modules\@swc\helpers\_\_class_private_field_set\package.json
      frontend\node_modules\@swc\helpers\_\_initializer_define_property\package.json
      frontend\node_modules\@swc\helpers\_\_class_private_field_loose_key\package.json
      frontend\node_modules\@swc\helpers\_\_inherits_loose\package.json
      frontend\node_modules\@swc\helpers\_\_class_private_field_loose_base\package.json
      frontend\node_modules\@swc\helpers\_\_inherits\package.json
      frontend\node_modules\reusify\package.json
      frontend\node_modules\tailwindcss\src\postcss-plugins\nesting\README.md
      frontend\node_modules\reusify\README.md
      frontend\node_modules\@swc\helpers\_\_class_private_method_init\package.json
      frontend\node_modules\tailwindcss\package.json
      frontend\node_modules\@swc\helpers\_\_class_private_method_get\package.json
      frontend\node_modules\tailwindcss\README.md
      frontend\node_modules\@swc\helpers\_\_class_private_method_set\package.json
      frontend\node_modules\@swc\helpers\_\_class_static_private_field_destructure\package.json
      frontend\node_modules\@swc\helpers\_\_defaults\package.json
      frontend\node_modules\tailwindcss\node_modules\postcss-load-config\README.md
      frontend\node_modules\tailwindcss\node_modules\postcss-load-config\package.json
      frontend\node_modules\@swc\helpers\_\_decorate\package.json
      frontend\node_modules\@swc\helpers\_\_create_for_of_iterator_helper_loose\package.json
      frontend\node_modules\tslib\README.md
      frontend\node_modules\tslib\package.json
      frontend\node_modules\@swc\helpers\_\_construct\package.json
      frontend\node_modules\@swc\helpers\_\_create_super\package.json
      frontend\node_modules\@swc\helpers\_\_create_class\package.json
      frontend\node_modules\@swc\helpers\_\_dispose\package.json
      frontend\node_modules\tailwindcss\node_modules\postcss-load-config\node_modules\lilconfig\package.json
      frontend\node_modules\@swc\helpers\_\_export_star\package.json
      frontend\node_modules\@swc\helpers\_\_extends\package.json
      frontend\node_modules\tslib\modules\package.json
      frontend\node_modules\@swc\helpers\_\_define_property\package.json
      frontend\node_modules\@swc\helpers\_\_get\package.json
      frontend\node_modules\to-regex-range\README.md
      frontend\node_modules\to-regex-range\package.json
      frontend\node_modules\@swc\helpers\_\_define_enumerable_properties\package.json
      frontend\node_modules\@swc\helpers\_\_class_static_private_field_spec_get\package.json
      frontend\node_modules\tailwindcss\lib\value-parser\README.md
      frontend\node_modules\tailwindcss\lib\postcss-plugins\nesting\README.md
      frontend\node_modules\ts-interface-checker\README.md
      frontend\node_modules\ts-interface-checker\package.json
      frontend\node_modules\next\dist\src\compiled\@ampproject\toolbox-optimizer\package.json
      frontend\node_modules\next\dist\compiled\content-type\package.json
      frontend\node_modules\next\dist\compiled\async-sema\package.json
      frontend\node_modules\next\dist\compiled\async-retry\package.json
      frontend\node_modules\next\dist\compiled\assert\package.json
      frontend\node_modules\next\dist\compiled\arg\package.json
      frontend\node_modules\next\dist\compiled\content-disposition\package.json
      frontend\node_modules\next\dist\compiled\anser\package.json
      frontend\node_modules\next\dist\compiled\zod\package.json
      frontend\node_modules\next\dist\compiled\constants-browserify\package.json
      frontend\node_modules\next\dist\compiled\amphtml-validator\package.json
      frontend\node_modules\next\dist\compiled\conf\package.json
      frontend\node_modules\next\dist\compiled\acorn\package.json
      frontend\node_modules\next\dist\compiled\ws\package.json
      frontend\node_modules\next\dist\compiled\compression\package.json
      frontend\node_modules\next\dist\compiled\webpack-sources3\package.json
      frontend\node_modules\next\dist\compiled\comment-json\package.json
      frontend\node_modules\next\dist\compiled\webpack-sources1\package.json
      frontend\node_modules\next\dist\compiled\@vercel\og\package.json
      frontend\node_modules\next\dist\compiled\commander\package.json
      frontend\node_modules\next\dist\compiled\client-only\package.json
      frontend\node_modules\next\dist\compiled\@vercel\nft\package.json
      frontend\node_modules\next\dist\compiled\webpack\package.json
      frontend\node_modules\next\dist\compiled\cli-select\package.json
      frontend\node_modules\next\dist\compiled\@opentelemetry\api\package.json
      frontend\node_modules\next\dist\compiled\web-vitals-attribution\package.json
      frontend\node_modules\next\dist\compiled\ci-info\package.json
      frontend\node_modules\next\dist\compiled\bytes\package.json
      frontend\node_modules\next\dist\compiled\web-vitals\package.json
      frontend\node_modules\next\dist\compiled\watchpack\package.json
      frontend\node_modules\next\dist\compiled\@next\font\package.json
      frontend\node_modules\next\dist\compiled\buffer\package.json
      frontend\node_modules\next\dist\compiled\vm-browserify\package.json
      frontend\node_modules\next\dist\compiled\browserslist\package.json
      frontend\node_modules\next\dist\compiled\util\package.json
      frontend\node_modules\next\dist\compiled\@hapi\accept\package.json
      frontend\node_modules\next\dist\compiled\browserify-zlib\package.json
      frontend\node_modules\next\dist\compiled\unistore\package.json
      frontend\node_modules\next\dist\compiled\babel-packages\package.json
      frontend\node_modules\next\dist\compiled\ua-parser-js\package.json
      frontend\node_modules\next\dist\compiled\tty-browserify\package.json
      frontend\node_modules\next\dist\compiled\babel\package.json
      frontend\node_modules\next\dist\compiled\timers-browserify\package.json
      frontend\node_modules\next\dist\compiled\@edge-runtime\primitives\package.json
      frontend\node_modules\next\dist\compiled\loader-utils2\package.json
      frontend\node_modules\next\dist\compiled\@napi-rs\triples\package.json
      frontend\node_modules\next\dist\compiled\@edge-runtime\ponyfill\package.json
      frontend\node_modules\next\dist\compiled\@mswjs\interceptors\ClientRequest\package.json
      frontend\node_modules\next\dist\compiled\loader-runner\package.json
      frontend\node_modules\next\dist\compiled\@edge-runtime\cookies\package.json
      frontend\node_modules\next\dist\compiled\jsonwebtoken\package.json
      frontend\node_modules\next\dist\compiled\json5\package.json
      frontend\node_modules\next\dist\compiled\jest-worker\package.json
      frontend\node_modules\next\dist\compiled\is-wsl\package.json
      frontend\node_modules\next\dist\compiled\@babel\runtime\README.md
      frontend\node_modules\next\dist\compiled\@babel\runtime\package.json
      frontend\node_modules\next\dist\compiled\is-docker\package.json
      frontend\node_modules\next\dist\compiled\is-animated\package.json
      frontend\node_modules\next\dist\compiled\image-size\package.json
      frontend\node_modules\next\dist\compiled\ignore-loader\package.json
      frontend\node_modules\next\dist\compiled\icss-utils\package.json
      frontend\node_modules\next\dist\compiled\https-proxy-agent\package.json
      frontend\node_modules\next\dist\compiled\edge-runtime\package.json
      frontend\node_modules\next\dist\compiled\https-browserify\package.json
      frontend\node_modules\next\dist\compiled\domain-browser\package.json
      frontend\node_modules\next\dist\compiled\text-table\package.json
      frontend\node_modules\next\dist\compiled\http-proxy-agent\package.json
      frontend\node_modules\next\dist\compiled\devalue\package.json
      frontend\node_modules\next\dist\compiled\http-proxy\package.json
      frontend\node_modules\next\dist\compiled\debug\package.json
      frontend\node_modules\next\dist\compiled\gzip-size\package.json
      frontend\node_modules\next\dist\compiled\terser\package.json
      frontend\node_modules\next\dist\compiled\glob\package.json
      frontend\node_modules\next\dist\compiled\data-uri-to-buffer\package.json
      frontend\node_modules\next\dist\compiled\get-orientation\package.json
      frontend\node_modules\next\dist\compiled\fresh\package.json
      frontend\node_modules\next\dist\compiled\tar\package.json
      frontend\node_modules\next\dist\compiled\css.escape\package.json
      frontend\node_modules\next\dist\compiled\find-up\package.json
      frontend\node_modules\next\dist\compiled\superstruct\package.json
      frontend\node_modules\next\dist\compiled\find-cache-dir\package.json
      frontend\node_modules\next\dist\compiled\crypto-browserify\package.json
      frontend\node_modules\next\dist\compiled\cookie\package.json
      frontend\node_modules\next\dist\compiled\events\package.json
      frontend\node_modules\next\dist\compiled\strip-ansi\package.json
      frontend\node_modules\next\dist\compiled\cross-spawn\package.json
      frontend\node_modules\next\dist\compiled\querystring-es3\package.json
      frontend\node_modules\next\dist\compiled\string_decoder\package.json
      frontend\node_modules\next\dist\compiled\scheduler-experimental\package.json
      frontend\node_modules\next\dist\compiled\punycode\package.json
      frontend\node_modules\next\dist\compiled\string-hash\package.json
      frontend\node_modules\next\dist\compiled\react-refresh\README.md
      frontend\node_modules\next\dist\compiled\react-refresh\package.json
      frontend\node_modules\next\dist\compiled\stream-http\package.json
      frontend\node_modules\next\dist\compiled\scheduler\package.json
      frontend\node_modules\next\dist\compiled\stream-browserify\package.json
      frontend\node_modules\next\dist\compiled\process\package.json
      frontend\node_modules\next\dist\compiled\stacktrace-parser\package.json
      frontend\node_modules\next\dist\compiled\sass-loader\package.json
      frontend\node_modules\next\dist\compiled\postcss-value-parser\package.json
      frontend\node_modules\next\dist\compiled\regenerator-runtime\README.md
      frontend\node_modules\next\dist\compiled\regenerator-runtime\package.json
      frontend\node_modules\next\dist\compiled\postcss-scss\package.json
      frontend\node_modules\next\dist\compiled\@babel\runtime\helpers\esm\package.json
      frontend\node_modules\next\dist\compiled\react-is\README.md
      frontend\node_modules\next\dist\compiled\react-is\package.json
      frontend\node_modules\next\dist\compiled\react-server-dom-webpack-experimental\package.json
      frontend\node_modules\next\dist\compiled\postcss-safe-parser\package.json
      frontend\node_modules\next\dist\compiled\source-map08\package.json
      frontend\node_modules\next\dist\compiled\react-experimental\package.json
      frontend\node_modules\next\dist\compiled\postcss-preset-env\package.json
      frontend\node_modules\next\dist\compiled\source-map\package.json
      frontend\node_modules\next\dist\compiled\shell-quote\package.json
      frontend\node_modules\next\dist\compiled\postcss-modules-values\package.json
      frontend\node_modules\next\dist\compiled\setimmediate\package.json
      frontend\node_modules\next\dist\compiled\postcss-modules-scope\package.json
      frontend\node_modules\next\dist\compiled\react-server-dom-webpack\package.json
      frontend\node_modules\next\dist\compiled\react-dom-experimental\package.json
      frontend\node_modules\next\dist\compiled\server-only\package.json
      frontend\node_modules\next\dist\compiled\postcss-modules-local-by-default\package.json
      frontend\node_modules\next\dist\compiled\node-html-parser\package.json
      frontend\node_modules\next\dist\compiled\postcss-modules-extract-imports\package.json
      frontend\node_modules\next\dist\compiled\send\package.json
      frontend\node_modules\next\dist\compiled\node-fetch\package.json
      frontend\node_modules\next\dist\compiled\postcss-flexbugs-fixes\package.json
      frontend\node_modules\next\dist\compiled\platform\package.json
      frontend\node_modules\next\dist\compiled\react-server-dom-turbopack-experimental\package.json
      frontend\node_modules\next\dist\compiled\picomatch\package.json
      frontend\node_modules\next\dist\compiled\semver\package.json
      frontend\node_modules\next\dist\compiled\schema-utils3\package.json
      frontend\node_modules\next\dist\compiled\path-browserify\package.json
      frontend\node_modules\next\dist\compiled\react-dom\package.json
      frontend\node_modules\next\dist\compiled\schema-utils2\package.json
      frontend\node_modules\next\dist\compiled\p-limit\package.json
      frontend\node_modules\next\dist\compiled\os-browserify\package.json
      frontend\node_modules\next\dist\compiled\ora\package.json
      frontend\node_modules\next\dist\compiled\raw-body\package.json
      frontend\node_modules\next\dist\compiled\react-server-dom-turbopack\package.json
      frontend\node_modules\next\dist\compiled\react\package.json
      frontend\node_modules\next\dist\compiled\neo-async\package.json
      frontend\node_modules\next\dist\compiled\native-url\package.json
      frontend\node_modules\next\dist\compiled\nanoid\package.json
      frontend\node_modules\next\dist\compiled\mini-css-extract-plugin\package.json
      frontend\node_modules\next\dist\compiled\lru-cache\package.json
      frontend\node_modules\next\dist\compiled\lodash.curry\package.json
      frontend\node_modules\next\dist\compiled\loader-utils3\package.json
      Mode   Length LastWriteTime      Name
      ----   ------ -------------      ----
      d-----        2026/9/12 22:53:24 .pytest_cache
      d-----        2026/9/12 20:54:37 .tools
      d-----        2026/9/12 23:24:18 .venv-worker
      d-----        2026/9/12 17:01:18 ai
      d-----        2026/9/15 10:23:34 android-testing-platform
      d-----        2026/9/12 22:05:14 backend
      d-----        2026/9/13 0:04:15  frontend
      d-----        2026/9/12 22:13:44 reports
      d-----        2026/9/12 18:15:05 tester
      d-----        2026/9/12 22:53:11 windows_worker
      -a---- 218    2026/9/12 17:11:19 .gitignore
      -a---- 4182   2026/9/13 0:00:18  README.md
      
      

## Assistant

已确认当前仓库是分层的 Android 自动化测试平台；接着读取各模块说明、源码目录和依赖清单，避免只按 README 推断。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content README.md; Get-Content android-testing-platform\\README.md; Get-ChildItem -Directory | ForEach-Object { Write-Output "'$_.Name; Get-ChildItem $_.FullName -Directory -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Name | ForEach-Object { Write-Output "  $_" } }; Get-ChildItem android-testing-platform -Force | Select-Object Mode,Length,Name; rg --files -g '"'"'!frontend/node_modules/**'"' -g '"'!**/.git/**'"' | Where-Object { "'$_ -notmatch '"'"'^(android-testing-platform|frontend/node_modules)'"' }"
    status: Completed · exit 0
      # AI Web 鑷姩鍖栨祴璇曞钩鍙?
      鍗曠敤鎴枫€佹湰鍦拌繍琛岀殑 MVP 椤圭洰銆傚钩鍙版帴鏀剁綉绔?URL锛屼娇鐢?Playwright 鑷姩鎺㈢储缃戠珯锛屾敹闆嗛敊璇紝骞剁敓鎴愬甫 AI 鍒嗘瀽鐨?HTML 娴嬭瘯鎶ュ憡銆?
      ## 椤圭洰缁撴瀯
      
      ```text
      .
      鈹溾攢鈹€ frontend/   # Next.js + Tailwind 鍓嶇
      鈹溾攢鈹€ backend/    # FastAPI API 鍜屼换鍔＄紪鎺?鈹溾攢鈹€ tester/     # Playwright 鑷姩鍖栨祴璇曟ā鍧?鈹溾攢鈹€ ai/         # LLM 閿欒鍒嗘瀽妯″潡
      鈹斺攢鈹€ reports/    # 鐢熸垚鐨勬祴璇曟姤鍛?```
      
      ## 褰撳墠闃舵
      
      Phase 1 宸插畬鎴愬熀纭€鐩綍銆佸墠鍚庣鍏ュ彛鍜屾湰鍦伴厤缃ā鏉裤€?
      Phase 2 宸插畬鎴?URL 杈撳叆銆丼QLite 浠诲姟鎸佷箙鍖栥€佷换鍔″垪琛ㄣ€佷换鍔¤鎯呭拰鍚姩/閲嶈瘯鐘舵€佹祦杞€?
      Phase 3 宸插畬鎴?Playwright Chromium 闆嗘垚鍜屾湁闄愯寖鍥寸殑椤甸潰鑷姩鎺㈢储銆?
      Phase 4 宸插畬鎴?JavaScript銆佺綉缁溿€丠TTP 5xx 鍜岄〉闈㈡搷浣滃紓甯告敹闆嗐€?
      鍚庣画闃舵鎸変互涓嬮『搴忔帹杩涳細
      
      1. Phase 6锛氬凡瀹炵幇杩滅▼寮€婧愭ā鍨?API 闆嗘垚锛岄渶閰嶇疆鏈夋晥 API Key 鍚庤繘琛岀湡瀹炴ā鍨嬮獙璇併€?
      Phase 5 宸插畬鎴?HTML 鎶ュ憡鐢熸垚鍜屾姤鍛婅闂帴鍙ｃ€?
      ## 鏈湴鍚姩
      
      鍓嶇鍜屽悗绔垎鍒惎鍔細
      
      ```bash
      cd frontend
      npm install
      npm run dev
      ```
      
      ```bash
      python -m venv .venv
      source .venv/bin/activate
      pip install -r backend/requirements.txt
      python -m playwright install chromium
      uvicorn backend.app.main:app --reload
      ```
      
      榛樿鍦板潃锛?
      - 鍓嶇锛歨ttp://localhost:3000
      - 鍚庣锛歨ttp://localhost:8000
      - API 鏂囨。锛歨ttp://localhost:8000/docs
      
      鎺ㄨ崘浣跨敤鐪熷疄浜や簰娴嬭瘯绔欑偣
      `https://the-internet.herokuapp.com/` 楠岃瘉鍚庣画 Playwright 娴佺▼銆傝绔欑偣鎻愪緵鐧诲綍銆佽〃鍗曘€佸閫夋銆佷笅鎷夋銆佸姩鎬佹帶浠跺拰 JavaScript 閿欒绛夋祴璇曢〉闈€?
      ## 鍔熻兘娴嬭瘯
      
      鎵撳紑 http://localhost:3000锛岃緭鍏ヨ幏鎺堟潈鐨勭綉绔?URL锛岀偣鍑汇€屽紑濮嬭嚜鍔ㄦ祴璇曘€嶃€?浠诲姟浼氳嚜鍔ㄦ墽琛岋紝缃戦〉姣?2.5 绉掑埛鏂颁换鍔＄姸鎬併€傚畬鎴愬悗鑷姩灞曠ず缁撴灉锛?鐐瑰嚮浠诲姟鍒楄〃涓殑銆屾煡鐪嬫祴璇曟姤鍛娿€嶆墦寮€ HTML 鎶ュ憡鍜屾埅鍥俱€?鎵ц澶辫触鐨勪换鍔″彲鐐瑰嚮銆岄噸璇曟祴璇曘€嶃€?
      鎺㈢储鏈€澶氬寘鍚?5 涓悓婧愰〉闈紝杈撳叆妗嗐€佷笅鎷夋鍜屾寜閽篃鏈夋暟閲忎笂闄愩€?鑷姩濉啓鍜岀偣鍑诲彲鑳芥彁浜よ〃鍗曘€佷慨鏀圭綉绔欐暟鎹紝璇峰嬁鍦ㄦ湭鑾锋巿鏉冪殑鐢熶骇缃戠珯涓婃祴璇曘€?`completed` 琛ㄧず娴嬭瘯娴佺▼瀹屾垚锛屼笉浠ｈ〃缃戠珯鏃犻敊璇€傛姤鍛婂師鍥犲拰寤鸿鐩墠鍩轰簬鍥哄畾瑙勫垯锛?鍙惎鐢?Phase 6 鐨?LLM 鍒嗘瀽锛岄厤缃柟娉曡 `ai/README.md`銆?榛樿杩滅▼妯″瀷涓?`deepseek-chat`锛涢渶鑷閰嶇疆渚涘簲鍟嗙殑鏈夋晥 API Key锛屽彲鑳戒骇鐢熻皟鐢ㄨ垂鐢ㄣ€?鏈厤缃垨璋冪敤澶辫触鏃惰嚜鍔ㄥ洖閫€瑙勫垯鍒嗘瀽銆傛祴璇曞畬鎴愬悗鐩存帴鍦ㄩ〉闈㈠睍绀虹粨鏋滃拰鎿嶄綔鎴浘銆?
      鑻ュ墠绔彁绀?`next: not found`锛岃鍦?`frontend/` 涓噸鏂版墽琛?`npm install`銆?鑻?Chromium 缂哄皯 Linux 绯荤粺渚濊禆锛屾墽琛?`python -m playwright install --with-deps chromium`銆?鍓嶇榛樿杩炴帴 http://localhost:8000锛涘闇€淇敼锛屽彲澶嶅埗
      `frontend/.env.example` 涓?`frontend/.env.local`锛屼慨鏀瑰悗閲嶅惎鍓嶇銆?鍚庣蹇呴』浠庨」鐩牴鐩綍杩愯銆?
      ## WSL Ubuntu 22.04
      
      鍓嶅悗绔兘鍦?WSL 涓惎鍔紝Windows 娴忚鍣ㄩ€氬父鍙€氳繃涓婅堪 `localhost` 鍦板潃璁块棶銆?Windows 涓婄殑 Clash 绯荤粺浠ｇ悊涓嶄竴瀹氳嚜鍔ㄥ簲鐢ㄥ埌 WSL銆傝嫢 npm 鎴栨祻瑙堝櫒鏃犳硶鑱旂綉锛?鍏堢‘璁?Clash 鐨勫疄闄?HTTP / Mixed 绔彛锛屽苟鍚敤 Allow LAN锛沇SL NAT 妯″紡涓嬩娇鐢?Windows 涓绘満 IP锛岄暅鍍忕綉缁滄ā寮忎笅鍙娇鐢?`127.0.0.1`銆備粎鍦ㄥ綋鍓嶇粓绔缃?`HTTP_PROXY` 鍜?`HTTPS_PROXY` 涓?`http://涓绘満IP:瀹為檯绔彛`锛屽悓鏃惰缃?`NO_PROXY=localhost,127.0.0.1,::1`锛岄伩鍏嶆湰鍦板墠鍚庣璇锋眰杩涘叆浠ｇ悊銆?涓嶈鎶婄ず渚嬬鍙ｅ綋鎴愬疄闄?Clash 绔彛锛屼篃涓嶈涓烘鍏抽棴 Windows 闃茬伀澧欍€?
      Playwright Chromium 涓嶄細浠呴潬涓婅堪 HTTP 鐜鍙橀噺鑷姩浣跨敤浠ｇ悊銆傚鏋滆娴嬬綉绔欓渶瑕?Clash锛岃鍦ㄥ惎鍔ㄥ悗绔殑鍚屼竴缁堢璁剧疆 `TEST_BROWSER_PROXY=http://涓绘満IP:瀹為檯绔彛`锛?鐒跺悗閲嶅惎鍚庣锛涗笉闇€瑕佷唬鐞嗘椂涓嶈缃鍙橀噺銆傛祻瑙堝櫒浠ｇ悊浼氱粫杩囨湰鍦板洖鐜湴鍧€銆?
      `npm install --registry=https://registry.npmjs.org` 鍙娇鐢ㄥ畼鏂逛緷璧栨簮銆?`/mnt/d` 涓嬪畨瑁呭ぇ閲忓皬鏂囦欢鍙兘杈冩參锛屽悗缁彲鑰冭檻灏嗛」鐩鍒跺埌 WSL 鐨?Linux 鏂囦欢绯荤粺涓紑鍙戙€?
      # Android Teaching Test Platform
      
      鏈」鐩槸涓€涓湰鍦版暀瀛﹀钩鍙板師鍨嬶紝鐢?Python + FastAPI + Jinja2 + SQLite + openatx/uiautomator2 瀹炵幇 Android 搴旂敤鑷姩鎺㈢储娴嬭瘯銆?
      瀹屾暣杩愯鏁欑▼瑙?[source_code/RUNNING_GUIDE.md](source_code/RUNNING_GUIDE.md)銆?
      ## 杩愯
      
      鍓嶇疆鏉′欢锛?
      - Windows 宸插畨瑁?Python 3.10+銆?- 宸插畨瑁?Android Platform Tools锛宍adb` 鍦?PATH 涓€?- 鎺ㄨ崘瀹夎 Android Build Tools锛屽苟璁?`aapt` 鍦?PATH 涓紝鐢ㄤ簬瑙ｆ瀽 APK 鍖呭悕銆?- 鎵嬫満宸叉墦寮€ USB 璋冭瘯锛涙ā鎷熷櫒鎴栫湡鏈哄彲閫氳繃 `adb devices` 鐪嬪埌銆?
      ```powershell
      cd source_code
      python -m venv .venv
      .\.venv\Scripts\Activate.ps1
      pip install -r requirements.txt
      uvicorn platform_code.main:app --reload --host 127.0.0.1 --port 8000
      ```
      
      鎵撳紑 `http://127.0.0.1:8000`銆?
      濡傛灉浣犵殑 Windows 鍙敮鎸?`py` 鍚姩鍣細
      
      ```powershell
      cd source_code
      py -3 -m venv .venv
      .\.venv\Scripts\Activate.ps1
      pip install -r requirements.txt
      python -m uvicorn platform_code.main:app --reload --host 127.0.0.1 --port 8000
      ```
      
      杩愯鍓嶆鏌ヨ澶囷細
      
      ```powershell
      adb devices
      ```
      
      鎶婅緭鍑轰腑鐨勮澶囧彿濉埌缃戦〉鐨勨€滆澶囧彿鈥濊緭鍏ユ銆侫PK 璺緞濉啓鏈満缁濆璺緞锛屼緥濡?`C:\apps\demo.apk`銆?
      ## 绗竴鐗堣兘鍔?
      - 鏈湴缃戦〉閰嶇疆娴嬭瘯浠诲姟銆?- 鐢ㄦ埛杈撳叆 `adb devices` 寰楀埌鐨勮澶囧彿锛屽～鍐?APK 璺緞銆?- 骞冲彴瀹夎 APK銆佽В鏋愮洰鏍囧寘鍚嶃€佹竻鐞嗗簲鐢ㄦ暟鎹€佸惎鍔ㄥ簲鐢ㄣ€?- 鏀寔闅忔満銆丏FS銆丅FS 涓夌被鎺㈢储绠楁硶銆?- 鏀寔鐢ㄦ埛鍦?`source_code/plugins/algorithms` 涓柊澧炴帰绱㈢畻娉曘€?- 鏀寔鐢ㄦ埛鍦?`source_code/plugins/properties` 涓柊澧炴€ц川鍑芥暟銆?- 姣忎釜 UI 鍔ㄤ綔鍚庢埅鍥俱€佷繚瀛?UI XML銆佽褰曞彲閲嶆斁浜嬩欢銆?- 閫氳繃鐩爣搴旂敤 `FATAL EXCEPTION` 鎹曡幏宕╂簝銆?- 閫氳繃鎬ц川 final assert 鎹曡幏闈炲穿婧冮敊璇€?- 姣忎釜閿欒鐢熸垚鐙珛 HTML锛屾€绘姤鍛婂睍绀轰换鍔℃鍐点€?- 閿欒鎶ュ憡鏀寔鏍囪璇姤锛屽苟淇濆瓨璇姤瑙勫垯銆?- 鏀寔閲嶆斁鍏ュ彛锛屾寜璁板綍鐨勪簨浠跺簭鍒楀鐜般€?
      ## 浠ｇ爜缁撴瀯
      
      - `source_code/platform_code/main.py`: FastAPI 鍏ュ彛鍜岄〉闈㈣矾鐢便€?- `source_code/platform_code/database.py`: SQLite 鍒濆鍖栦笌绠€鍗曡闂眰銆?- `source_code/platform_code/runner.py`: 娴嬭瘯浠诲姟鎵ц涓诲惊鐜€?- `source_code/platform_code/device.py`: adb/uiautomator2 璁惧閫傞厤灞傘€?- `source_code/platform_code/state.py`: UI 鏍戣鑼冨寲涓庣姸鎬佸搱甯屻€?- `source_code/platform_code/actions.py`: UI 鍔ㄤ綔妯″瀷鍜屽€欓€夊姩浣滅敓鎴愩€?- `source_code/platform_code/algorithms.py`: 绠楁硶鎻掍欢鍔犺浇涓庡唴缃畻娉曘€?- `source_code/platform_code/properties.py`: 鎬ц川鎻掍欢鍔犺浇涓庢墽琛屽崗璁€?- `source_code/platform_code/reports.py`: HTML 鎶ュ憡鐢熸垚銆?- `source_code/plugins/algorithms`: 瀛︾敓鏂板绠楁硶鐨勪綅缃€?- `source_code/plugins/properties`: 瀛︾敓鏂板鎬ц川鐨勪綅缃€?
      ## UI 鐘舵€佽鑼冨寲瑙勫垯
      
      鐘舵€佸搱甯屽彧鐢ㄤ簬鈥滈〉闈㈡槸鍚︾浉浼尖€濈殑鍒ゆ柇锛屼笉褰卞搷鎴浘銆佹帶浠舵暟閲忔柇瑷€鍜岄噸鏀俱€?
      - 淇濈暀锛歚class`銆乣resource-id`銆乣content-desc`銆乣text`銆佸父瑙佷氦浜掑睘鎬с€佺埗瀛愮粨鏋勩€?- 蹇界暐锛歚bounds`銆乣index`銆乣package`銆乣focused`銆佸睘鎬ч『搴忋€?- 浠呯撼鍏ュ彲瑙佽妭鐐广€?- 鏂囨湰浼氬幓闄ら灏剧┖鐧藉苟鍚堝苟杩炵画绌虹櫧銆?- 鏄庢樉鍔ㄦ€佸€间細鏇挎崲涓哄崰浣嶇锛氭椂闂淬€佺函鏁板瓧銆乁UID銆乁RL銆?- 鍚屼竴涓垪琛ㄤ腑閲嶅鍑虹幇鐨勫悓绫诲瀷缁撴瀯锛屽湪鐘舵€佸搱甯屼腑鍙畻涓€娆°€?- 鍘熷 XML 鍜?bounds 浼氬畬鏁翠繚瀛橈紝鐢ㄤ簬鎶ュ憡銆侀珮浜€侀噸鏀惧拰 count 鏂█銆?
      ## 鎬ц川鍑芥暟鍗忚
      
      鎬ц川鏂囦欢鏀惧湪 `source_code/plugins/properties/*.py`锛屽嚱鏁板悕浠?`test_` 寮€澶淬€?
      绾﹀畾锛?
      - 绗竴涓?UI 鍔ㄤ綔鍓嶇殑 `require_*` 鏄墠缃潯浠讹紝澶辫触琛ㄧず褰撳墠椤甸潰涓嶉€傜敤銆?- 涓棿鐨?`require_*` 鎴栧姩浣滃け璐ヨ〃绀烘€ц川鎵ц涓嶅畬鏁达紝涓嶇畻閿欒銆?- 鏈€鍚庡繀椤绘湁涓斿彧鏈変竴涓?`final_assert_*`銆?- 鍙湁鏈€鍚庣殑 `final_assert_*` 澶辫触鎵嶇畻鎬ц川杩濆弽銆?
      绀轰緥瑙?`source_code/plugins/properties/sample_input_box.py`銆?
      .pytest_cache
        v
      .tools
        bin
        capa-rules
        capa-signatures
        die
        die-ubuntu22
      .venv-worker
        Include
        Lib
        Scripts
      ai
        __pycache__
      android-testing-platform
        prompt
        source_code
        video
      backend
        app
        data
        __pycache__
      frontend
        .next
        app
        node_modules
      reports
        runs
        software-tests
        __pycache__
      tester
        fixtures
        software
        __pycache__
      windows_worker
        __pycache__
      
      Mode   Length Name
      ----   ------ ----
      d-----        prompt
      d-----        source_code
      d-----        video
      -a---- 264    .gitignore
      -a---- 3965   README.md
      backend\requirements.txt
      backend\README.md
      backend\SOFTWARE_WORKER_API.md
      backend\__init__.py
      windows_worker\test_worker.py
      windows_worker\requirements.txt
      windows_worker\README.md
      windows_worker\__pycache__\__init__.cpython-312.pyc
      windows_worker\__pycache__\__init__.cpython-311.pyc
      windows_worker\__pycache__\worker.cpython-312.pyc
      windows_worker\__pycache__\worker.cpython-311.pyc
      windows_worker\__pycache__\test_worker.cpython-312.pyc
      windows_worker\__pycache__\test_worker.cpython-312-pytest-7.4.4.pyc
      windows_worker\__pycache__\test_worker.cpython-311.pyc
      windows_worker\__init__.py
      windows_worker\worker.py
      backend\__pycache__\__init__.cpython-312.pyc
      backend\__pycache__\__init__.cpython-311.pyc
      ai\README.md
      backend\data\app.sqlite3
      ai\analyzer.py
      ai\__init__.py
      backend\app\schemas.py
      backend\app\main.py
      backend\app\db.py
      backend\app\software_tests.py
      backend\app\__init__.py
      tester\runner.py
      README.md
      tester\finding.py
      tester\base_engine.py
      tester\__init__.py
      tester\README.md
      tester\__pycache__\__init__.cpython-312.pyc
      tester\__pycache__\runner.cpython-312.pyc
      tester\__pycache__\finding.cpython-312.pyc
      ai\__pycache__\__init__.cpython-312.pyc
      tester\__pycache__\base_engine.cpython-312.pyc
      ai\__pycache__\analyzer.cpython-312.pyc
      backend\app\__pycache__\__init__.cpython-312.pyc
      backend\app\__pycache__\__init__.cpython-311.pyc
      backend\app\__pycache__\software_tests.cpython-312.pyc
      backend\app\__pycache__\software_tests.cpython-311.pyc
      backend\app\__pycache__\schemas.cpython-312.pyc
      backend\app\__pycache__\main.cpython-312.pyc
      backend\app\__pycache__\main.cpython-311.pyc
      backend\app\__pycache__\db.cpython-312.pyc
      tester\fixtures\phase3-second.html
      tester\fixtures\phase4-errors.html
      tester\fixtures\phase3-smoke.html
      reports\generator.py
      reports\__init__.py
      reports\__pycache__\__init__.cpython-312.pyc
      reports\__pycache__\generator.cpython-312.pyc
      reports\README.md
      frontend\tsconfig.tsbuildinfo
      frontend\tsconfig.json
      frontend\tailwind.config.ts
      frontend\README.md
      frontend\postcss.config.mjs
      frontend\package.json
      frontend\package-lock.json
      reports\software-tests\5\artifacts\application-state-0008-before.png
      reports\software-tests\5\artifacts\application-state-0007-before.png
      reports\software-tests\5\artifacts\application-state-0007-after.png
      reports\software-tests\5\artifacts\application-state-0006-before.png
      reports\software-tests\5\artifacts\application-state-0006-after.png
      reports\software-tests\5\artifacts\application-state-0005-before.png
      reports\software-tests\5\artifacts\application-state-0005-after.png
      reports\software-tests\5\artifacts\application-state-0004-before.png
      reports\software-tests\5\artifacts\application-state-0004-after.png
      reports\software-tests\5\artifacts\application-state-0003-before.png
      reports\software-tests\5\artifacts\application-state-0003-after.png
      reports\software-tests\5\artifacts\application-state-0002-before.png
      reports\software-tests\5\artifacts\application-state-0002-after.png
      reports\software-tests\5\artifacts\application-state-0001-before.png
      reports\software-tests\5\artifacts\application-state-0001-after.png
      reports\software-tests\5\analysis\software_results.json
      reports\software-tests\5\analysis\findings.json
      reports\software-tests\5\7z2603-x64.exe
      reports\runs\9\steps.json
      reports\runs\9\report.html
      reports\runs\9\errors.json
      reports\runs\9\analysis.json
      reports\runs\9\09-fill-input.png
      reports\runs\9\08-open-link.png
      reports\runs\9\07-open-link.png
      reports\runs\9\06-fill-input.png
      reports\runs\9\05-open-link.png
      reports\runs\9\02-fill-input.png
      reports\runs\9\01-open-page.png
      tester\software\__pycache__\__init__.cpython-312.pyc
      frontend\next.config.mjs
      tester\software\__pycache__\worker.cpython-312.pyc
      frontend\next-env.d.ts
      tester\software\__pycache__\test_engine_smoke.cpython-312.pyc
      tester\software\__pycache__\static_analyzer.cpython-312.pyc
      tester\software\__pycache__\software_engine.cpython-312.pyc
      tester\software\__pycache__\dependency_scanner.cpython-312.pyc
      tester\software\__pycache__\crash_detector.cpython-312.pyc
      tester\software\__pycache__\behavior_monitor.cpython-312.pyc
      tester\software\__pycache__\adapters.cpython-312.pyc
      tester\software\__init__.py
      tester\software\worker.py
      tester\software\test_engine_smoke.py
      tester\software\static_analyzer.py
      tester\software\software_engine.py
      tester\software\dependency_scanner.py
      tester\software\crash_detector.py
      tester\software\behavior_monitor.py
      tester\software\adapters.py
      reports\software-tests\4\artifacts\installer-state-0002-before.png
      reports\software-tests\4\artifacts\installer-state-0002-after.png
      reports\software-tests\4\artifacts\installer-state-0001-before.png
      reports\software-tests\4\artifacts\installer-state-0001-after.png
      reports\software-tests\4\artifacts\application-state-0007-before.png
      reports\software-tests\4\artifacts\application-state-0006-before.png
      reports\software-tests\4\artifacts\application-state-0006-after.png
      reports\software-tests\4\artifacts\application-state-0005-before.png
      reports\software-tests\4\artifacts\application-state-0005-after.png
      reports\software-tests\4\artifacts\application-state-0004-before.png
      reports\software-tests\4\artifacts\application-state-0004-after.png
      reports\software-tests\4\artifacts\application-state-0003-before.png
      reports\software-tests\4\artifacts\application-state-0003-after.png
      reports\software-tests\4\artifacts\application-state-0002-before.png
      reports\software-tests\4\artifacts\application-state-0002-after.png
      reports\software-tests\4\artifacts\application-state-0001-before.png
      reports\software-tests\4\artifacts\application-state-0001-after.png
      reports\software-tests\4\artifacts\installer-state-0012-before.png
      reports\software-tests\4\artifacts\installer-state-0012-after.png
      reports\software-tests\4\artifacts\installer-state-0011-before.png
      reports\software-tests\4\artifacts\installer-state-0011-after.png
      reports\software-tests\4\artifacts\installer-state-0010-before.png
      reports\software-tests\4\artifacts\installer-state-0010-after.png
      reports\software-tests\4\artifacts\installer-state-0009-before.png
      reports\software-tests\4\artifacts\installer-state-0009-after.png
      reports\software-tests\4\artifacts\installer-state-0008-before.png
      reports\software-tests\4\artifacts\installer-state-0008-after.png
      reports\software-tests\4\artifacts\installer-state-0007-before.png
      reports\software-tests\4\artifacts\installer-state-0007-after.png
      reports\software-tests\4\artifacts\installer-state-0006-before.png
      reports\software-tests\4\artifacts\installer-state-0006-after.png
      reports\software-tests\4\artifacts\installer-state-0005-before.png
      reports\software-tests\4\artifacts\installer-state-0005-after.png
      reports\software-tests\4\artifacts\installer-state-0004-before.png
      reports\software-tests\4\artifacts\installer-state-0004-after.png
      reports\software-tests\4\artifacts\installer-state-0003-before.png
      reports\software-tests\4\artifacts\installer-state-0003-after.png
      frontend\app\page.tsx
      frontend\app\layout.tsx
      frontend\app\globals.css
      reports\runs\8\steps.json
      reports\runs\8\report.html
      reports\runs\8\errors.json
      reports\runs\8\analysis.json
      reports\runs\8\02-click-button.png
      reports\runs\8\01-open-page.png
      reports\runs\2\steps.json
      reports\runs\2\report.html
      reports\runs\2\errors.json
      reports\runs\2\06-open-link.png
      reports\runs\2\05-click-button.png
      reports\runs\2\04-select-option.png
      reports\runs\2\03-check-input.png
      reports\runs\2\02-fill-input.png
      reports\runs\2\01-open-page.png
      reports\software-tests\4\analysis\software_results.json
      reports\software-tests\4\analysis\findings.json
      reports\software-tests\4\7z2603-x64.exe
      reports\runs\6\steps.json
      reports\runs\6\report.html
      reports\runs\6\errors.json
      reports\runs\6\analysis.json
      reports\runs\6\14-fill-input.png
      reports\runs\6\13-open-link.png
      reports\runs\6\12-fill-input.png
      reports\runs\6\11-open-link.png
      reports\runs\6\10-fill-input.png
      reports\runs\6\09-open-link.png
      reports\runs\6\08-fill-input.png
      reports\runs\6\07-open-link.png
      reports\runs\6\06-click-button.png
      reports\runs\6\05-click-button.png
      reports\runs\6\04-click-button.png
      reports\runs\6\03-click-button.png
      reports\runs\6\02-fill-input.png
      reports\runs\6\01-open-page.png
      reports\runs\14\steps.json
      reports\runs\14\software_results.json
      reports\runs\14\report.html
      reports\runs\14\findings.json
      reports\runs\14\errors.json
      reports\runs\14\analysis.json
      reports\runs\14\7z2603-x64.exe
      reports\runs\5\steps.json
      reports\runs\5\report.html
      reports\runs\5\errors.json
      reports\runs\5\02-click-button.png
      reports\runs\5\01-open-page.png
      reports\runs\13\steps.json
      reports\runs\13\software_results.json
      reports\runs\13\report.html
      reports\runs\13\findings.json
      reports\runs\13\errors.json
      reports\runs\13\analysis.json
      reports\runs\13\7z2603-x64.exe
      reports\runs\7\steps.json
      reports\runs\7\report.html
      reports\runs\7\errors.json
      reports\runs\7\analysis.json
      reports\runs\7\11-click-button.png
      reports\runs\7\10-select-option.png
      reports\runs\7\09-check-input.png
      reports\runs\7\08-fill-input.png
      reports\runs\7\07-open-link.png
      reports\runs\7\06-open-link.png
      reports\runs\7\05-click-button.png
      reports\runs\7\04-select-option.png
      reports\runs\7\03-check-input.png
      reports\runs\7\02-fill-input.png
      reports\runs\7\01-open-page.png
      reports\software-tests\3\artifacts\state-0001-before.png
      reports\software-tests\3\artifacts\state-0001-after.png
      reports\software-tests\3\artifacts\state-0004-after.png
      reports\runs\12\steps.json
      reports\runs\4\04-select-option.png
      reports\runs\4\steps.json
      reports\software-tests\3\7z2603-x64.exe
      reports\software-tests\3\artifacts\state-0002-before.png
      reports\software-tests\3\artifacts\state-0003-after.png
      reports\software-tests\3\artifacts\state-0015-before.png
      reports\software-tests\3\artifacts\state-0003-before.png
      reports\software-tests\3\artifacts\state-0011-after.png
      reports\software-tests\3\artifacts\state-0010-before.png
      reports\software-tests\3\artifacts\state-0010-after.png
      reports\software-tests\3\artifacts\state-0009-before.png
      reports\software-tests\3\artifacts\state-0009-after.png
      reports\software-tests\3\artifacts\state-0008-before.png
      reports\software-tests\3\artifacts\state-0008-after.png
      reports\software-tests\3\artifacts\state-0007-before.png
      reports\software-tests\3\artifacts\state-0007-after.png
      reports\software-tests\3\artifacts\state-0006-before.png
      reports\software-tests\3\artifacts\state-0005-after.png
      reports\software-tests\3\artifacts\state-0004-before.png
      reports\software-tests\3\artifacts\state-0005-before.png
      reports\software-tests\3\artifacts\state-0006-after.png
      reports\software-tests\3\artifacts\state-0013-after.png
      reports\software-tests\3\artifacts\state-0012-before.png
      reports\software-tests\3\artifacts\state-0012-after.png
      reports\software-tests\3\artifacts\state-0011-before.png
      reports\runs\12\analysis.json
      reports\software-tests\3\artifacts\state-0013-before.png
      reports\software-tests\3\artifacts\state-0014-after.png
      reports\software-tests\3\artifacts\state-0014-before.png
      reports\software-tests\3\artifacts\state-0015-after.png
      reports\runs\12\7z2603-x64.exe
      reports\runs\4\01-open-page.png
      reports\runs\12\findings.json
      reports\runs\12\errors.json
      reports\runs\12\report.html
      reports\runs\12\software_results.json
      reports\runs\4\02-fill-input.png
      reports\runs\4\03-check-input.png
      reports\runs\4\09-check-input.png
      reports\runs\4\08-fill-input.png
      reports\runs\4\07-open-link.png
      reports\runs\4\06-open-link.png
      reports\runs\4\05-click-button.png
      reports\runs\4\11-click-button.png
      reports\runs\4\10-select-option.png
      reports\runs\4\errors.json
      reports\runs\4\report.html
      reports\software-tests\2\7z2603-x64.exe
      reports\software-tests\3\artifacts\state-0002-after.png
      reports\software-tests\2\analysis\findings.json
      reports\software-tests\2\analysis\software_results.json
      reports\software-tests\3\analysis\findings.json
      reports\software-tests\3\analysis\software_results.json
      reports\runs\3\steps.json
      reports\runs\3\report.html
      reports\runs\3\errors.json
      reports\runs\3\02-click-button.png
      reports\runs\3\01-open-page.png
      reports\runs\10\steps.json
      reports\runs\10\software_results.json
      reports\runs\10\report.html
      reports\runs\10\findings.json
      reports\runs\10\errors.json
      reports\runs\10\analysis.json
      reports\runs\10\7z2603-x64.exe
      reports\runs\11\steps.json
      reports\runs\11\software_results.json
      reports\runs\11\report.html
      reports\runs\11\findings.json
      reports\runs\11\errors.json
      reports\runs\11\analysis.json
      reports\runs\11\7z2603-x64.exe
      
      

## User

结果输出为一个md文件

## Assistant

我会把分析直接沉淀为仓库根目录的 Markdown，内容会明确区分“现有软件安全平台”和“必须纳入的 Android 目标能力”，并给出落地优先级。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg --files android-testing-platform/source_code -g '"'!**/__pycache__/**'"'; rg --files backend tester windows_worker frontend/app ai reports -g '"'!**/__pycache__/**'"' -g '"'!**/*.pyc'"'; Get-Content -Encoding utf8 backend\\README.md; Get-Content -Encoding utf8 tester\\README.md; Get-Content -Encoding utf8 windows_worker\\README.md; Get-Content -Encoding utf8 android-testing-platform\\source_code\\requirements.txt"
    status: Completed · exit 0
      android-testing-platform/source_code\templates\task.html
      android-testing-platform/source_code\templates\index.html
      android-testing-platform/source_code\static\style.css
      android-testing-platform/source_code\SPEC.md
      android-testing-platform/source_code\scripts\check_project.py
      android-testing-platform/source_code\RUNNING_GUIDE.md
      android-testing-platform/source_code\requirements.txt
      android-testing-platform/source_code\plugins\properties\sample_input_box.py
      android-testing-platform/source_code\plugins\properties\activity_rename.py
      android-testing-platform/source_code\plugins\properties\activity_name_roundtrip.py
      android-testing-platform/source_code\plugins\properties\activity_filter_search.py
      android-testing-platform/source_code\plugins\properties\activity_delete.py
      android-testing-platform/source_code\plugins\algorithms\least_visited_example.py
      android-testing-platform/source_code\platform_code\__init__.py
      android-testing-platform/source_code\platform_code\state.py
      android-testing-platform/source_code\platform_code\runner.py
      android-testing-platform/source_code\platform_code\reports.py
      android-testing-platform/source_code\platform_code\replay.py
      android-testing-platform/source_code\platform_code\properties.py
      android-testing-platform/source_code\platform_code\main.py
      android-testing-platform/source_code\platform_code\false_positives.py
      android-testing-platform/source_code\platform_code\device.py
      android-testing-platform/source_code\platform_code\database.py
      android-testing-platform/source_code\platform_code\control.py
      android-testing-platform/source_code\platform_code\config.py
      android-testing-platform/source_code\platform_code\algorithms.py
      android-testing-platform/source_code\platform_code\actions.py
      android-testing-platform/source_code\CODING_PROMPT.md
      ai\README.md
      ai\analyzer.py
      ai\__init__.py
      frontend/app\page.tsx
      frontend/app\layout.tsx
      frontend/app\globals.css
      tester\__init__.py
      windows_worker\__init__.py
      windows_worker\worker.py
      windows_worker\test_worker.py
      windows_worker\requirements.txt
      tester\README.md
      windows_worker\README.md
      tester\base_engine.py
      tester\finding.py
      tester\software\behavior_monitor.py
      tester\software\adapters.py
      tester\runner.py
      tester\software\dependency_scanner.py
      tester\software\crash_detector.py
      reports\README.md
      tester\software\software_engine.py
      backend\README.md
      reports\generator.py
      tester\fixtures\phase4-errors.html
      tester\fixtures\phase3-smoke.html
      tester\fixtures\phase3-second.html
      tester\software\test_engine_smoke.py
      tester\software\static_analyzer.py
      tester\software\worker.py
      tester\software\__init__.py
      backend\SOFTWARE_WORKER_API.md
      backend\requirements.txt
      backend\__init__.py
      reports\__init__.py
      backend\data\app.sqlite3
      backend\app\schemas.py
      backend\app\main.py
      backend\app\db.py
      backend\app\software_tests.py
      backend\app\__init__.py
      reports\runs\9\steps.json
      reports\runs\9\report.html
      reports\runs\9\errors.json
      reports\runs\9\analysis.json
      reports\runs\9\09-fill-input.png
      reports\runs\9\08-open-link.png
      reports\runs\9\07-open-link.png
      reports\runs\9\06-fill-input.png
      reports\runs\9\05-open-link.png
      reports\runs\9\02-fill-input.png
      reports\runs\9\01-open-page.png
      reports\runs\8\steps.json
      reports\runs\8\report.html
      reports\runs\8\errors.json
      reports\runs\8\analysis.json
      reports\runs\8\02-click-button.png
      reports\runs\8\01-open-page.png
      reports\runs\13\steps.json
      reports\runs\13\software_results.json
      reports\runs\13\report.html
      reports\runs\13\findings.json
      reports\runs\13\errors.json
      reports\runs\13\analysis.json
      reports\runs\13\7z2603-x64.exe
      reports\runs\12\7z2603-x64.exe
      reports\runs\10\steps.json
      reports\runs\10\software_results.json
      reports\runs\10\report.html
      reports\runs\2\01-open-page.png
      reports\runs\10\findings.json
      reports\runs\10\errors.json
      reports\runs\10\analysis.json
      reports\runs\10\7z2603-x64.exe
      reports\runs\2\02-fill-input.png
      reports\runs\2\03-check-input.png
      reports\runs\7\01-open-page.png
      reports\runs\7\steps.json
      reports\runs\7\report.html
      reports\runs\7\errors.json
      reports\runs\12\steps.json
      reports\runs\7\analysis.json
      reports\runs\7\11-click-button.png
      reports\runs\12\software_results.json
      reports\runs\7\10-select-option.png
      reports\runs\7\09-check-input.png
      reports\runs\12\report.html
      reports\runs\7\08-fill-input.png
      reports\runs\12\findings.json
      reports\runs\7\07-open-link.png
      reports\runs\12\errors.json
      reports\runs\7\06-open-link.png
      reports\runs\12\analysis.json
      reports\runs\2\06-open-link.png
      reports\runs\2\05-click-button.png
      reports\runs\2\04-select-option.png
      reports\runs\2\report.html
      reports\runs\2\errors.json
      reports\runs\2\steps.json
      reports\runs\7\03-check-input.png
      reports\runs\7\02-fill-input.png
      reports\runs\7\04-select-option.png
      reports\software-tests\5\artifacts\application-state-0002-after.png
      reports\software-tests\5\artifacts\application-state-0001-before.png
      reports\software-tests\5\artifacts\application-state-0001-after.png
      reports\software-tests\5\artifacts\application-state-0004-after.png
      reports\software-tests\5\artifacts\application-state-0003-before.png
      reports\software-tests\5\artifacts\application-state-0003-after.png
      reports\software-tests\5\artifacts\application-state-0002-before.png
      reports\software-tests\5\artifacts\application-state-0005-after.png
      reports\software-tests\5\artifacts\application-state-0004-before.png
      reports\software-tests\5\artifacts\application-state-0005-before.png
      reports\runs\7\05-click-button.png
      reports\runs\11\steps.json
      reports\runs\11\software_results.json
      reports\runs\11\report.html
      reports\runs\11\findings.json
      reports\runs\11\errors.json
      reports\runs\11\analysis.json
      reports\runs\11\7z2603-x64.exe
      reports\software-tests\5\artifacts\application-state-0008-before.png
      reports\software-tests\5\artifacts\application-state-0007-before.png
      reports\software-tests\5\artifacts\application-state-0007-after.png
      reports\software-tests\5\artifacts\application-state-0006-before.png
      reports\software-tests\5\artifacts\application-state-0006-after.png
      reports\software-tests\5\analysis\software_results.json
      reports\software-tests\5\analysis\findings.json
      reports\software-tests\5\7z2603-x64.exe
      reports\runs\6\08-fill-input.png
      reports\runs\6\07-open-link.png
      reports\runs\6\06-click-button.png
      reports\runs\6\05-click-button.png
      reports\runs\6\04-click-button.png
      reports\runs\6\03-click-button.png
      reports\runs\6\02-fill-input.png
      reports\runs\6\01-open-page.png
      reports\runs\6\12-fill-input.png
      reports\runs\6\11-open-link.png
      reports\runs\6\10-fill-input.png
      reports\runs\6\09-open-link.png
      reports\runs\6\analysis.json
      reports\runs\6\14-fill-input.png
      reports\runs\6\13-open-link.png
      reports\runs\6\errors.json
      reports\runs\6\report.html
      reports\runs\6\steps.json
      reports\runs\5\steps.json
      reports\runs\5\report.html
      reports\runs\5\errors.json
      reports\runs\5\02-click-button.png
      reports\runs\5\01-open-page.png
      reports\runs\14\steps.json
      reports\runs\3\steps.json
      reports\runs\14\software_results.json
      reports\runs\3\report.html
      reports\runs\3\errors.json
      reports\runs\3\02-click-button.png
      reports\runs\3\01-open-page.png
      reports\software-tests\3\7z2603-x64.exe
      reports\runs\14\report.html
      reports\runs\4\steps.json
      reports\runs\14\findings.json
      reports\runs\4\report.html
      reports\runs\4\errors.json
      reports\runs\14\errors.json
      reports\runs\4\11-click-button.png
      reports\runs\14\analysis.json
      reports\runs\4\10-select-option.png
      reports\runs\14\7z2603-x64.exe
      reports\runs\4\09-check-input.png
      reports\runs\4\08-fill-input.png
      reports\runs\4\07-open-link.png
      reports\runs\4\06-open-link.png
      reports\runs\4\05-click-button.png
      reports\runs\4\04-select-option.png
      reports\runs\4\03-check-input.png
      reports\software-tests\4\7z2603-x64.exe
      reports\runs\4\02-fill-input.png
      reports\runs\4\01-open-page.png
      reports\software-tests\2\7z2603-x64.exe
      reports\software-tests\3\analysis\software_results.json
      reports\software-tests\3\analysis\findings.json
      reports\software-tests\2\analysis\findings.json
      reports\software-tests\2\analysis\software_results.json
      reports\software-tests\3\artifacts\state-0001-after.png
      reports\software-tests\3\artifacts\state-0001-before.png
      reports\software-tests\3\artifacts\state-0002-after.png
      reports\software-tests\3\artifacts\state-0002-before.png
      reports\software-tests\3\artifacts\state-0005-before.png
      reports\software-tests\3\artifacts\state-0005-after.png
      reports\software-tests\3\artifacts\state-0006-after.png
      reports\software-tests\3\artifacts\state-0006-before.png
      reports\software-tests\3\artifacts\state-0004-before.png
      reports\software-tests\3\artifacts\state-0004-after.png
      reports\software-tests\4\artifacts\application-state-0003-before.png
      reports\software-tests\3\artifacts\state-0003-before.png
      reports\software-tests\4\artifacts\application-state-0003-after.png
      reports\software-tests\3\artifacts\state-0003-after.png
      reports\software-tests\4\artifacts\application-state-0002-before.png
      reports\software-tests\4\artifacts\application-state-0002-after.png
      reports\software-tests\4\artifacts\application-state-0001-before.png
      reports\software-tests\3\artifacts\state-0007-after.png
      reports\software-tests\4\artifacts\application-state-0001-after.png
      reports\software-tests\4\artifacts\application-state-0005-after.png
      reports\software-tests\4\artifacts\application-state-0004-after.png
      reports\software-tests\4\artifacts\application-state-0004-before.png
      reports\software-tests\4\artifacts\application-state-0006-after.png
      reports\software-tests\4\artifacts\application-state-0005-before.png
      reports\software-tests\4\artifacts\application-state-0006-before.png
      reports\software-tests\4\artifacts\application-state-0007-before.png
      reports\software-tests\3\artifacts\state-0007-before.png
      reports\software-tests\4\analysis\software_results.json
      reports\software-tests\4\analysis\findings.json
      reports\software-tests\4\artifacts\installer-state-0003-after.png
      reports\software-tests\4\artifacts\installer-state-0002-before.png
      reports\software-tests\4\artifacts\installer-state-0002-after.png
      reports\software-tests\4\artifacts\installer-state-0001-before.png
      reports\software-tests\4\artifacts\installer-state-0001-after.png
      reports\software-tests\4\artifacts\installer-state-0004-before.png
      reports\software-tests\4\artifacts\installer-state-0004-after.png
      reports\software-tests\4\artifacts\installer-state-0003-before.png
      reports\software-tests\4\artifacts\installer-state-0005-after.png
      reports\software-tests\4\artifacts\installer-state-0005-before.png
      reports\software-tests\3\artifacts\state-0011-before.png
      reports\software-tests\3\artifacts\state-0011-after.png
      reports\software-tests\3\artifacts\state-0010-before.png
      reports\software-tests\3\artifacts\state-0010-after.png
      reports\software-tests\3\artifacts\state-0009-before.png
      reports\software-tests\3\artifacts\state-0009-after.png
      reports\software-tests\3\artifacts\state-0008-before.png
      reports\software-tests\3\artifacts\state-0008-after.png
      reports\software-tests\4\artifacts\installer-state-0006-after.png
      reports\software-tests\3\artifacts\state-0013-before.png
      reports\software-tests\3\artifacts\state-0013-after.png
      reports\software-tests\3\artifacts\state-0012-before.png
      reports\software-tests\3\artifacts\state-0012-after.png
      reports\software-tests\3\artifacts\state-0014-before.png
      reports\software-tests\3\artifacts\state-0014-after.png
      reports\software-tests\3\artifacts\state-0015-after.png
      reports\software-tests\4\artifacts\installer-state-0006-before.png
      reports\software-tests\3\artifacts\state-0015-before.png
      reports\software-tests\4\artifacts\installer-state-0007-before.png
      reports\software-tests\4\artifacts\installer-state-0007-after.png
      reports\software-tests\4\artifacts\installer-state-0008-after.png
      reports\software-tests\4\artifacts\installer-state-0012-before.png
      reports\software-tests\4\artifacts\installer-state-0012-after.png
      reports\software-tests\4\artifacts\installer-state-0011-before.png
      reports\software-tests\4\artifacts\installer-state-0011-after.png
      reports\software-tests\4\artifacts\installer-state-0010-before.png
      reports\software-tests\4\artifacts\installer-state-0010-after.png
      reports\software-tests\4\artifacts\installer-state-0009-before.png
      reports\software-tests\4\artifacts\installer-state-0009-after.png
      reports\software-tests\4\artifacts\installer-state-0008-before.png
      # Backend
      
      FastAPI API 层，使用 SQLite 保存本地测试任务。
      
      请从项目根目录启动：
      
      ```bash
      uvicorn backend.app.main:app --reload
      ```
      
      可选代理配置通过启动终端的 `TEST_BROWSER_PROXY` 环境变量读取。
      若使用 `backend/.env` 文件配置，请显式添加 `--env-file backend/.env`；
      默认启动命令不会自动读取该文件。SQLite 路径目前固定，`DATABASE_PATH` 仅为预留模板。
      
      当前接口：
      
      - `GET /health`
      - `POST /api/tasks`：创建 `pending` 任务，校验 `http`/`https` URL
      - `GET /api/tasks`
      - `GET /api/tasks/{task_id}`
      - `POST /api/tasks/{task_id}/run`：启动或重试任务
      - `GET /api/tasks/{task_id}/report`：查看 HTML 测试报告
      - `GET /api/tasks/{task_id}/results`：获取任务、错误事件和操作步骤
      - `GET /api/tasks/{task_id}/artifacts/{filename}`：访问报告截图和 JSON 产物
      - `POST /api/software-tests`：上传 EXE 并创建 Windows GUI 自动探索任务
      - `GET /api/software-tests/{task_id}`：查询 GUI 探索状态、事件与结果
      
      Windows Worker 通信协议见 `backend/SOFTWARE_WORKER_API.md`。WSL 后端仅管理文件、
      任务、日志和结果，不会在 WSL 内启动或操作 Windows EXE。
      
      任务完成后，运行产物保存在 `reports/runs/<task_id>/`：
      
      - `steps.json`：自动化操作步骤
      - `errors.json`：错误事件详情
      - `*.png`：操作过程截图
      
      任务状态：
      
      - `pending`：已创建，等待启动
      - `running`：后台执行中
      - `completed`：执行完成
      - `failed`：执行失败，可从前端重试
      
      数据库文件默认生成在 `backend/data/app.sqlite3`。
      
      已集成 `tester/`、HTML 报告生成和可选 LLM 分析，配置见 `ai/README.md`。
      # Tester
      
      Playwright 自动化测试模块。
      
      `runner.py` 当前执行有限范围的页面探索：
      
      - 打开目标页面并保存截图
      - 填写可见输入框
      - 勾选可见复选框和单选框
      - 操作可见下拉框
      - 点击有限数量的可见按钮
      - 最多访问 5 个同源页面，并自动发现后续同源链接
      - 为每个操作保存截图和 `steps.json`
      - 监听 JavaScript 异常、控制台错误、网络请求失败和 HTTP 5xx
      - 将错误详情保存为 `errors.json`
      
      错误类型包括：
      
      - `javascript-error`
      - `console-error`
      - `network-error`
      - `http-5xx`
      - 控件操作和页面导航异常
      # Windows Software Test Worker
      
      此目录是独立的 Windows Worker，必须在 Windows 交互式桌面会话运行，不能在 WSL 或 Windows 服务会话运行。
      
      ```powershell
      py -m venv .venv
      .\.venv\Scripts\Activate.ps1
      pip install -r windows_worker\requirements.txt
      $env:SOFTWARE_TEST_SERVER = "http://<WSL_IP>:8000"
      $env:SOFTWARE_WORKER_TOKEN = "replace-with-the-backend-token"
      python -m windows_worker.worker
      ```
      
      后端应从 WSL 使用 `uvicorn backend.app.main:app --host 0.0.0.0 --port 8000` 启动。可通过 WSL 的
      `hostname -I` 查找 `<WSL_IP>`。Worker 每三秒领取任务、每 45 秒续租，在 Windows 临时目录验证并
      运行 EXE，任务结束后自动清理。
      
      Worker 使用 `pywinauto` 的 `uia` backend，只探索可见且启用的 Button、Edit、ComboBox 和
      CheckBox。它不会使用 AI，也不包含软件专属控件名、AutomationId 或测试步骤。
      fastapi==0.115.6
      uvicorn[standard]==0.32.1
      jinja2==3.1.4
      python-multipart==0.0.19
      uiautomator2==3.2.7
      adbutils==2.8.0
      Pillow==11.0.0
      hypothesis==6.122.3

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -Encoding utf8 android-testing-platform\\source_code\\SPEC.md; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\main.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\runner.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\device.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\config.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\control.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\database.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\replay.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\false_positives.py"
    status: Completed · exit 0
      # 需求规格初稿
      
      ## 目标
      
      构建一个只在本地运行的 Android 自动测试教学平台。学生通过浏览器使用平台，通过 USB 真机或模拟器测试目标 APK。平台核心价值是让学生能观察探索算法、扩展探索算法、编写性质、查看错误报告、标记误报并重放错误。
      
      ## 平台边界
      
      - 运行环境：Windows 本地。
      - Web 形态：本地网页，默认监听 `127.0.0.1:8000`。
      - 设备：支持模拟器和 USB 真机。
      - 设备选择：用户通过 `adb devices` 获取设备号，然后输入平台。
      - 并发：不同设备可分别创建独立任务；同一设备同一时间只能有一个任务。
      - APK：用户提供本地 APK 路径，平台负责安装。
      - 权限：第一版自动点击允许。
      - 应用范围：只测试目标包。离开目标应用后自动返回；不能返回则重启目标应用。
      
      ## 任务配置
      
      开始测试前提供配置页：
      
      - 设备号：必填，无默认值。
      - APK 路径：默认上次使用的 APK，首次为空。
      - 测试用例数：默认 `3`。
      - 每个用例最大事件数：默认 `50`。
      - 探索算法：默认 `random`。
      - 随机种子：默认自动生成。
      - 普通探索/性质执行概率：默认性质概率 `0.2`。
      - UI 动作类型概率：click、long_click、swipe、input、back，用户可自定义占比。
      - 动作最小间隔：默认 `1s`，不可低于 `1s`。
      - UI 稳定等待参数：轮询间隔、连续稳定次数、最大等待时间。
      
      ## 测试用例生命周期
      
      每个测试用例开始时：
      
      1. `am force-stop <package>`。
      2. `pm clear <package>`。
      3. 清理目标设备 logcat。
      4. 启动目标应用。
      5. 自动允许权限。
      6. 等待 UI 稳定。
      
      测试用例结束条件：
      
      - 达到最大事件数。
      - 找到未被误报规则抑制的崩溃错误。
      - 找到未被误报规则抑制的性质违反。
      - 环境恢复失败。
      
      第一轮启动失败则任务失败。后续连续三次恢复失败则任务失败。
      
      ## UI 动作
      
      普通探索初始支持：
      
      - click：任意可见叶子控件，忽略控件自身 clickable 标记是否准确。
      - long_click：任意可见叶子控件。
      - input：优先 EditText、editable 或能触发键盘的控件。
      - swipe：按坐标滑动。
      - back：系统返回。
      - restart：环境恢复动作。
      
      每个动作记录：
      
      - 动作类型。
      - selector。
      - bounds。
      - 坐标。
      - 输入文本或滑动方向等参数。
      - 动作前状态哈希。
      - 动作后状态哈希。
      - 动作后截图。
      - 动作后原始 UI XML。
      - 时间戳。
      - 等待和恢复动作。
      
      动作之间最少间隔一秒。每个动作后等待 UI 稳定。稳定判定为连续多次规范化 UI 状态相同。
      
      ## 状态图与规范化
      
      平台维护 UI 状态图，用于 DFS/BFS 等算法。
      
      状态规范化规则：
      
      - 保留 `class`、`resource-id`、`content-desc`、`text`、交互属性、父子结构。
      - 忽略 `bounds`、`index`、`package`、`focused`、属性顺序。
      - 只纳入可见节点。
      - 文本规范化：去首尾空白、合并连续空白。
      - 动态值替换：时间、纯数字、UUID、URL。
      - 列表中重复出现的相同结构只算一次。
      - 原始 XML 不丢弃，截图、bounds 和真实节点数量仍用于报告、重放和 count 断言。
      
      ## 探索算法
      
      内置算法：
      
      - random。
      - DFS。
      - BFS。
      
      算法插件：
      
      - 放在 `plugins/algorithms/*.py`。
      - 插件类继承 `Explorer`。
      - 输入当前状态、候选动作、状态图、随机数对象。
      - 输出一个动作。
      - 不直接访问设备，避免学生绕过平台记录。
      
      ## 性质
      
      性质插件放在 `plugins/properties/*.py`，函数名以 `test_` 开头。
      
      性质函数由三部分组成：
      
      - 前置检查：第一个 UI 动作前的 `require_*`。
      - 事件序列：tap、set_text、press_back 等平台包装动作。
      - 后置检查：最后一个 `final_assert_*`。
      
      判定语义：
      
      - 前置检查失败：当前页面不适用，不算执行失败。
      - 中间动作失败或中间 require 失败：性质执行不完整，不算错误，继续从当前页面探索。
      - 只有最后的 `final_assert_*` 失败：性质违反，记录非崩溃错误。
      
      性质调度：
      
      - 每个稳定页面按用户概率选择普通探索或性质执行。
      - 若选择性质，则从当前页面可执行的性质中选一个。
      - 优先选择历史执行次数最少的性质，平局随机。
      - 性质动作占用测试用例事件数。
      - 性质开始和结束写入事件标记，重放时也保留。
      
      ## 错误
      
      崩溃错误：
      
      - 只识别目标应用 logcat 中的 `FATAL EXCEPTION`。
      - adb、uiautomator2、平台自身异常归为环境错误。
      - 去重依据：异常类型 + 目标应用首个栈帧。
      
      非崩溃错误：
      
      - 来自性质最后 `final_assert_*` 失败。
      - 去重依据：性质 ID + 最后断言类型 + 最后页面规范化状态哈希。
      
      误报：
      
      - 错误报告提供“出现误报”按钮。
      - 用户可选填匹配字段，例如应用版本、错误类型、性质、断言、页面、目标控件、异常、栈帧、动作序列。
      - 命中误报规则的错误仍保留记录并标记 suppressed。
      - suppressed 错误不结束探索。
      
      ## 报告
      
      每个错误一个 HTML。另有任务总 HTML。
      
      总报告包含：
      
      - 执行时长。
      - 进入过多少个页面。
      - 性质数量。
      - 每个性质执行次数。
      - 找到多少错误。
      - 错误列表和跳转链接。
      - 状态图、算法队列/栈或访问顺序。
      
      错误报告包含：
      
      - 执行过的事件序列。
      - 每个动作后的截图。
      - 当前执行目标控件高亮。
      - Back、swipe、restart 等无目标控件动作以标签或方向标注。
      - 崩溃错误输出堆栈。
      - 性质违反在最后截图上高亮整个页面外框，并输出违反的 assert。
      - “出现误报”按钮。
      - “重放复现”按钮。
      
      ## 重放
      
      重放不依赖随机种子。测试时必须忠实记录每个动作。
      
      重放流程：
      
      1. 重新准备环境。
      2. 清理并启动目标应用。
      3. 按原事件序列逐条执行动作。
      4. 每个动作仍等待至少一秒并等待 UI 稳定。
      5. 对控件动作先尝试 selector 重定位，失败时使用记录坐标作为降级。
      6. 环境恢复动作、权限动作、性质开始/结束标记都参与重放记录。
      7. 若无法定位或最终错误不一致，则标记不可复现。
      
      from __future__ import annotations
      
      import json
      import traceback
      from dataclasses import asdict
      from datetime import datetime
      from pathlib import Path
      
      from fastapi import BackgroundTasks, FastAPI, Form, Request
      from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
      from fastapi.staticfiles import StaticFiles
      from jinja2 import Environment, FileSystemLoader, select_autoescape
      
      from .algorithms import load_algorithms
      from .config import PROJECT_ROOT, OUTPUTS_DIR, TestConfig
      from .control import get_control
      from .database import connect, init_db, insert
      from .replay import replay_error
      from .runner import run_task
      
      
      app = FastAPI(title="Android Teaching Test Platform")
      templates = Environment(loader=FileSystemLoader(PROJECT_ROOT / "templates"), autoescape=select_autoescape())
      OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
      app.mount("/static", StaticFiles(directory=PROJECT_ROOT / "static"), name="static")
      app.mount("/outputs", StaticFiles(directory=OUTPUTS_DIR), name="outputs")
      
      
      @app.on_event("startup")
      def startup() -> None:
          init_db()
      
      
      @app.get("/", response_class=HTMLResponse)
      def index(request: Request) -> str:
          with connect() as db:
              tasks = [dict(row) for row in db.execute("select * from tasks order by id desc limit 20")]
          tpl = templates.get_template("index.html")
          return tpl.render(tasks=tasks, algorithms=sorted(load_algorithms()))
      
      
      @app.post("/tasks")
      def create_task(
          background: BackgroundTasks,
          device_id: str = Form(...),
          apk_path: str = Form(""),
          test_cases: int = Form(3),
          events_per_case: int = Form(50),
          algorithm: str = Form("random"),
          seed: str = Form(""),
          property_probability: float = Form(0.2),
          enable_properties: str | None = Form(None),
          min_action_interval_sec: float = Form(1.0),
          click_weight: float = Form(0.7),
          long_click_weight: float = Form(0.0),
          swipe_weight: float = Form(0.0),
          input_weight: float = Form(0.15),
          back_weight: float = Form(0.05),
      ) -> RedirectResponse:
          if algorithm not in load_algorithms():
              return RedirectResponse("/", status_code=303)
          config = TestConfig(
              device_id=device_id.strip(),
              apk_path=apk_path.strip(),
              test_cases=test_cases,
              events_per_case=events_per_case,
              algorithm=algorithm,
              seed=int(seed) if seed.strip() else None,
              property_probability=property_probability,
              enable_properties=enable_properties == "on",
              min_action_interval_sec=min_action_interval_sec,
              action_weights={
                  "click": click_weight,
                  "long_click": long_click_weight,
                  "swipe": swipe_weight,
                  "input": input_weight,
                  "back": back_weight,
              },
          )
          with connect() as db:
              task_id = insert(
                  db,
                  "tasks",
                  {
                      "device_id": config.device_id,
                      "apk_path": config.apk_path,
                      "package_name": None,
                      "status": "queued",
                      "config_json": json.dumps(asdict(config), ensure_ascii=False),
                      "run_dir": str(OUTPUTS_DIR / "pending"),
                      "started_at": datetime.now().isoformat(timespec="seconds"),
                  },
              )
              db.execute("update tasks set run_dir=? where id=?", (str(OUTPUTS_DIR / f"task-{task_id}"), task_id))
              db.commit()
          background.add_task(_safe_run, task_id, config)
          return RedirectResponse(f"/tasks/{task_id}", status_code=303)
      
      
      @app.get("/tasks/{task_id}", response_class=HTMLResponse)
      def task_detail(task_id: int) -> str:
          with connect() as db:
              row = db.execute("select * from tasks where id=?", (task_id,)).fetchone()
              if row is None:
                  return "<!doctype html><title>Not found</title><p>Task not found.</p>"
              task = dict(row)
              events = [dict(row) for row in db.execute("select * from events where task_id=? order by id desc limit 15", (task_id,))]
              errors = [dict(row) for row in db.execute("select * from errors where task_id=? order by id", (task_id,))]
              replays = [dict(row) for row in db.execute("select * from replays where task_id=? order by id desc", (task_id,))]
              diagnostics = [dict(row) for row in db.execute("select * from diagnostics where task_id=? order by id desc limit 12", (task_id,))]
              decision_logs = [
                  _decorate_decision_log(dict(row))
                  for row in db.execute("select * from diagnostics where task_id=? and stage='decision' order by id desc limit 8", (task_id,))
              ]
          events = [_decorate_event(event) for event in events]
          config_view = _config_view(task.get("config_json"))
          summary_exists = (OUTPUTS_DIR / f"task-{task_id}" / "index.html").exists()
          if not summary_exists and task["status"] != "running" and task["status"] != "queued" and task["status"] != "paused":
              _write_summary_after_failure(task_id)
              summary_exists = (OUTPUTS_DIR / f"task-{task_id}" / "index.html").exists()
          tpl = templates.get_template("task.html")
          return tpl.render(task=task, config_view=config_view, events=events, errors=errors, replays=replays, diagnostics=diagnostics, decision_logs=decision_logs, summary_exists=summary_exists)
      
      
      @app.get("/tasks/{task_id}/live")
      def task_live(task_id: int) -> JSONResponse:
          with connect() as db:
              row = db.execute("select * from tasks where id=?", (task_id,)).fetchone()
              if row is None:
                  return JSONResponse({"detail": "Task not found"}, status_code=404)
              task = dict(row)
              events = [
                  _decorate_event(dict(row))
                  for row in db.execute("select * from events where task_id=? order by id desc limit 15", (task_id,))
              ]
              errors = [dict(row) for row in db.execute("select * from errors where task_id=? order by id", (task_id,))]
              diagnostics = [dict(row) for row in db.execute("select * from diagnostics where task_id=? order by id desc limit 12", (task_id,))]
              decision_logs = [
                  _decorate_decision_log(dict(row))
                  for row in db.execute("select * from diagnostics where task_id=? and stage='decision' order by id desc limit 8", (task_id,))
              ]
              event_count = db.execute("select count(*) from events where task_id=?", (task_id,)).fetchone()[0]
              latest = db.execute(
                  "select case_index, event_index from events where task_id=? order by id desc limit 1",
                  (task_id,),
              ).fetchone()
              latest_event_id = f"case-{latest['case_index']:03d}-event-{latest['event_index']:04d}" if latest else ""
          return JSONResponse(
              {
                  "task": {
                      "id": task["id"],
                      "status": task["status"],
                      "device_id": task["device_id"],
                      "package_name": task["package_name"] or "",
                  },
                  "config": _config_view(task.get("config_json")),
                  "summary_exists": (OUTPUTS_DIR / f"task-{task_id}" / "index.html").exists(),
                  "event_count": event_count,
                  "latest_event_id": latest_event_id,
                  "events": events,
                  "errors": errors,
                  "diagnostics": diagnostics,
                  "decision_logs": decision_logs,
              }
          )
      
      
      @app.post("/errors/{error_id}/false-positive")
      async def false_positive(
          error_id: int,
          name: str = Form("璇姤瑙勫垯"),
          match_fingerprint: str | None = Form(None),
          match_error_type: str | None = Form(None),
      ) -> RedirectResponse:
          with connect() as db:
              err = db.execute("select * from errors where id=?", (error_id,)).fetchone()
              if not match_fingerprint and not match_error_type:
                  match_fingerprint = "on"
              rule_id = insert(
                  db,
                  "false_positive_rules",
                  {
                      "name": name,
                      "rule_json": json.dumps(
                          {
                              "fingerprint": err["fingerprint"] if match_fingerprint else None,
                              "error_type": err["error_type"] if match_error_type else None,
                          },
                          ensure_ascii=False,
                      ),
                      "created_at": datetime.now().isoformat(timespec="seconds"),
                  },
              )
              db.execute("update errors set suppressed=1, false_positive_rule_id=? where id=?", (rule_id, error_id))
              db.commit()
          return RedirectResponse("/", status_code=303)
      
      
      @app.post("/errors/{error_id}/replay")
      async def replay(error_id: int, background: BackgroundTasks) -> RedirectResponse:
          background.add_task(replay_error, error_id)
          return RedirectResponse("/", status_code=303)
      
      
      @app.post("/tasks/{task_id}/pause")
      def pause_task(task_id: int) -> RedirectResponse:
          get_control(task_id).pause_event.set()
          with connect() as db:
              db.execute("update tasks set status=? where id=? and status='running'", ("paused", task_id))
              db.commit()
          return RedirectResponse(f"/tasks/{task_id}", status_code=303)
      
      
      @app.post("/tasks/{task_id}/resume")
      def resume_task(task_id: int) -> RedirectResponse:
          get_control(task_id).pause_event.clear()
          with connect() as db:
              db.execute("update tasks set status=? where id=? and status='paused'", ("running", task_id))
              db.commit()
          return RedirectResponse(f"/tasks/{task_id}", status_code=303)
      
      
      @app.post("/tasks/{task_id}/stop")
      def stop_task(task_id: int) -> RedirectResponse:
          get_control(task_id).stop_event.set()
          return RedirectResponse(f"/tasks/{task_id}", status_code=303)
      
      
      def _safe_run(task_id: int, config: TestConfig) -> None:
          try:
              run_task(task_id, config)
          except Exception as exc:
              detail = traceback.format_exc(limit=8)
              with connect() as db:
                  db.execute("update tasks set status=?, finished_at=? where id=?", (f"failed: {exc}\n{detail}", datetime.now().isoformat(timespec="seconds"), task_id))
                  db.commit()
              _write_summary_after_failure(task_id)
      
      
      def _decorate_event(event: dict) -> dict:
          try:
              action = json.loads(event.get("action_json") or "{}")
          except json.JSONDecodeError:
              action = {}
          event["action_kind"] = action.get("kind") or event.get("kind") or ""
          event["action_target"] = _action_target(action)
          event["screenshot_url"] = _event_screenshot_url(event.get("screenshot_path"))
          display_kind, display_detail = _event_display(event, action)
          event["display_kind"] = display_kind
          event["display_detail"] = display_detail
          return event
      
      
      def _event_display(event: dict, action: dict) -> tuple[str, str]:
          kind = event.get("kind") or ""
          marker = event.get("marker") or ""
          if kind == "marker":
              property_name = action.get("property") or ""
              status = action.get("status") or ""
              if marker == "PROPERTY_START":
                  return "性质开始", property_name
              if marker == "PROPERTY_END":
                  return "性质结束", f"{property_name} / {_property_status_label(status)}"
              if marker:
                  return "标记", marker
              return "标记", ""
          if marker:
              return _event_kind_label(kind), marker
          return _event_kind_label(kind), ""
      
      
      def _event_kind_label(kind: str) -> str:
          labels = {
              "property": "性质事件",
              "explore": "探索事件",
              "system": "系统事件",
              "marker": "标记",
          }
          return labels.get(kind, kind)
      
      
      def _property_status_label(status: str) -> str:
          labels = {
              "passed": "成功",
              "failed": "失败",
              "not_applicable": "前置条件不满足",
              "inconclusive": "事件序列未完整执行",
              "exception": "异常",
          }
          return labels.get(status, status or "未知")
      
      
      def _decorate_decision_log(item: dict) -> dict:
          try:
              payload = json.loads(item.get("selected_action") or "{}")
          except json.JSONDecodeError:
              payload = {}
          selected = payload.get("selected") or {}
          item["payload"] = payload
          item["decision_type"] = payload.get("decision_type") or ""
          item["candidate_action_count"] = payload.get("candidate_action_count") or 0
          item["candidate_actions"] = payload.get("candidate_actions") or []
          item["candidate_properties"] = payload.get("candidate_properties") or []
          item["rejected_properties"] = payload.get("rejected_properties") or {}
          item["selected_summary"] = _selected_decision_summary(selected)
          item["reason"] = selected.get("reason") or item.get("message") or ""
          return item
      
      
      def _selected_decision_summary(selected: dict) -> str:
          if selected.get("type") == "property":
              return f"性质：{selected.get('name', '')}"
          if selected.get("type") == "action":
              action = selected.get("action") or {}
              return f"动作：{action.get('kind', '')} / {_action_target(action)}"
          return ""
      
      
      def _event_screenshot_url(path_value: str | None) -> str:
          if not path_value:
              return ""
          path = Path(path_value)
          highlighted = path.with_name(f"{path.stem}-highlight{path.suffix}")
          if highlighted.exists():
              return _output_url(str(highlighted))
          return _output_url(path_value)
      
      
      def _output_url(path_value: str | None) -> str:
          if not path_value:
              return ""
          try:
              path = Path(path_value)
              relative = path.resolve().relative_to(OUTPUTS_DIR.resolve())
          except Exception:
              return ""
          return "/outputs/" + "/".join(relative.parts)
      
      
      def _write_summary_after_failure(task_id: int) -> None:
          from .reports import render_summary_report
      
          run_dir = OUTPUTS_DIR / f"task-{task_id}"
          run_dir.mkdir(parents=True, exist_ok=True)
          with connect() as db:
              row = db.execute("select * from tasks where id=?", (task_id,)).fetchone()
              if row is None:
                  return
              task = dict(row)
              errors = [dict(row) for row in db.execute("select * from errors where task_id=?", (task_id,))]
              events = [dict(row) for row in db.execute("select * from events where task_id=? order by id", (task_id,))]
              diagnostics = [dict(row) for row in db.execute("select * from diagnostics where task_id=? order by id", (task_id,))]
          render_summary_report(task, errors, run_dir / "index.html", events, diagnostics)
      
      
      def _action_target(action: dict) -> str:
          selector = action.get("selector") or {}
          parts = []
          for key in ("resourceId", "description", "text", "textMatches", "className", "packageName"):
              value = selector.get(key)
              if value:
                  parts.append(f"{key}={value}")
          if action.get("coordinates"):
              parts.append(f"xy={action['coordinates']}")
          if action.get("bounds"):
              parts.append(f"bounds={action['bounds']}")
          return ", ".join(parts)
      
      
      def _config_view(config_json: str | None) -> list[dict[str, str]]:
          try:
              config = json.loads(config_json or "{}")
          except json.JSONDecodeError:
              config = {}
          weights = config.get("action_weights") or {}
          rows = [
              ("探索算法", config.get("algorithm")),
              ("测试用例数", config.get("test_cases")),
              ("每个用例事件数", config.get("events_per_case")),
              ("性质执行概率", config.get("property_probability")),
              ("启用性质检查", "是" if config.get("enable_properties") else "否"),
              ("动作最小间隔（秒）", config.get("min_action_interval_sec")),
              ("随机种子", config.get("seed") if config.get("seed") is not None else "未设置"),
              ("自动允许权限", "是" if config.get("auto_allow_permissions") else "否"),
              ("稳定等待采样数", config.get("stable_samples")),
              ("稳定等待超时（秒）", config.get("stable_timeout_sec")),
              ("点击权重", weights.get("click")),
              ("长按权重", weights.get("long_click")),
              ("滑动权重", weights.get("swipe")),
              ("输入权重", weights.get("input")),
              ("返回权重", weights.get("back")),
          ]
          return [{"label": label, "value": "" if value is None else str(value)} for label, value in rows]
      from __future__ import annotations
      
      import json
      import random
      import time
      from collections import Counter
      from datetime import datetime
      from pathlib import Path
      
      from PIL import Image, ImageDraw, ImageFont
      
      from .actions import Action, candidates, weighted_choice
      from .algorithms import AlgorithmContext, StateGraph, load_algorithms
      from .config import OUTPUTS_DIR, TestConfig
      from .control import clear_control, get_control
      from .database import connect, insert
      from .device import DeviceAdapter
      from .false_positives import matching_rule_id
      from .properties import InconclusiveProperty, PreconditionFailed, PropertyContext, load_properties, property_precondition_satisfied, validate_property
      from .reports import render_error_report, render_summary_report
      from .state import contains_package, iter_nodes, parse_ui_xml, state_hash
      
      
      RUNNING_DEVICES: set[str] = set()
      
      
      def now() -> str:
          return datetime.now().isoformat(timespec="seconds")
      
      
      def run_task(task_id: int, config: TestConfig) -> None:
          if config.device_id in RUNNING_DEVICES:
              raise RuntimeError(f"device {config.device_id} already has a running task")
          RUNNING_DEVICES.add(config.device_id)
          try:
              _run_task(task_id, config)
          finally:
              RUNNING_DEVICES.discard(config.device_id)
              clear_control(task_id)
      
      
      def _run_task(task_id: int, config: TestConfig) -> None:
          rng = random.Random(config.seed)
          graph = StateGraph()
          algorithms = load_algorithms()
          explorer = algorithms[config.algorithm]
          properties = load_properties() if config.enable_properties and config.property_probability > 0 else {}
          property_counts = {name: 0 for name in properties}
          property_state: dict = {}
          run_dir = OUTPUTS_DIR / f"task-{task_id}"
          run_dir.mkdir(parents=True, exist_ok=True)
      
          device = DeviceAdapter(config.device_id, config.min_action_interval_sec)
          control = get_control(task_id)
          package = device.install_apk(config.apk_path)
          with connect() as db:
              db.execute("update tasks set package_name=?, status=? where id=?", (package, "running", task_id))
              db.commit()
      
          consecutive_recovery_failures = 0
          for case_index in range(config.test_cases):
              try:
                  system_event_counter = 0
                  for action in device.reset_app_actions():
                      device.perform(action)
                      _record_event(
                          task_id,
                          case_index,
                          system_event_counter,
                          "system",
                          action.to_dict(),
                          run_dir,
                          device,
                          marker="SYSTEM_RECOVERY",
                      )
                      system_event_counter += 1
                  if config.auto_allow_permissions:
                      for _ in range(5):
                          action = device.permission_allow_action()
                          if action is None:
                              break
                          device.perform(action)
                          _record_event(
                              task_id,
                              case_index,
                              system_event_counter,
                              "system",
                              action.to_dict(),
                              run_dir,
                              device,
                              marker="PERMISSION_ALLOW",
                          )
                          system_event_counter += 1
                  consecutive_recovery_failures = 0
              except Exception:
                  consecutive_recovery_failures += 1
                  if consecutive_recovery_failures >= 3 or case_index == 0:
                      _finish(task_id, "failed")
                      _write_summary_report(task_id, run_dir)
                      return
                  continue
      
              event_counter = 0
              while event_counter < config.events_per_case:
                  control.wait_if_paused()
                  if control.stop_event.is_set():
                      _finish(task_id, "stopped")
                      _write_summary_report(task_id, run_dir)
                      return
                  wait_start = time.monotonic()
                  xml = device.wait_stable(config.stable_poll_ms, config.stable_samples, config.stable_timeout_sec)
                  wait_elapsed = time.monotonic() - wait_start
                  root = parse_ui_xml(xml)
                  packages = _hierarchy_packages(root)
                  current_package = package if package in packages else None
                  current_hash = state_hash(xml)
                  _record_diagnostic(
                      task_id,
                      case_index,
                      event_counter,
                      "dump",
                      current_package=current_package,
                      target_package=package,
                      state_hash_value=current_hash,
                      hierarchy_packages=packages,
                      message=f"dumped hierarchy before choosing action in {wait_elapsed:.2f}s",
                  )
                  if not contains_package(root, package):
                      xml, root = _recover_or_redump_target_ui(task_id, case_index, event_counter, package, device, run_dir, config, xml, root)
                      if root is None:
                          event_counter += 1
                          continue
                      packages = _hierarchy_packages(root)
                      current_package = package if package in packages else None
                      current_hash = state_hash(xml)
      
                  before_hash = current_hash
                  graph.mark_visit(before_hash)
                  action_list = candidates(root, target_package=package)
                  _record_diagnostic(
                      task_id,
                      case_index,
                      event_counter,
                      "candidates",
                      current_package=current_package,
                      target_package=package,
                      state_hash_value=before_hash,
                      hierarchy_packages=packages,
                      candidate_counts=Counter(action.kind for action in action_list),
                      message=f"generated {len(action_list)} candidate actions",
                  )
                  if not action_list:
                      break
      
                  applicable_properties, rejected_properties = _applicable_properties(properties, device, property_state)
                  applicable_property_names = sorted(applicable_properties)
                  property_roll = rng.random() if applicable_properties else None
                  if applicable_properties and property_roll is not None and property_roll < config.property_probability:
                      selected_property = _next_property_name(applicable_properties, property_counts, rng)
                      _record_decision_log(
                          task_id,
                          case_index,
                          event_counter,
                          "property",
                          action_list,
                          applicable_property_names,
                          {
                              "type": "property",
                              "name": selected_property,
                              "reason": (
                                  f"性质随机数 {property_roll:.3f} < 概率 {config.property_probability}; "
                                  "先筛选前置条件满足的性质，再选择执行次数最少的性质，若并列则随机"
                              ),
                          },
                          config,
                          before_hash,
                          rejected_properties,
                      )
                      finished_case, used_events = _try_property(
                          task_id,
                          case_index,
                          event_counter,
                          properties,
                          property_counts,
                          device,
                          run_dir,
                          rng,
                          config.auto_allow_permissions,
                          property_state,
                          selected_property,
                      )
                      event_counter += max(1, used_events)
                      if finished_case:
                          break
                      continue
      
                  if config.algorithm == "random":
                      action = weighted_choice(action_list, config.action_weights, rng)
                      reason = f"普通探索；算法=random；按动作权重随机选择，权重={config.action_weights}"
                  else:
                      action = explorer.choose(before_hash, action_list, AlgorithmContext(rng, graph))
                      reason = f"普通探索；算法={config.algorithm}；根据状态图覆盖信息选择"
                  if properties and not applicable_properties:
                      property_reason = "当前没有前置条件满足的候选性质"
                  elif applicable_properties:
                      property_reason = f"性质随机数 {property_roll:.3f} >= 概率 {config.property_probability}"
                  else:
                      property_reason = "未启用性质或没有性质插件"
                  _record_decision_log(
                      task_id,
                      case_index,
                      event_counter,
                      "action",
                      action_list,
                      applicable_property_names,
                      {
                          "type": "action",
                          "action": action.to_dict(),
                          "reason": f"{property_reason}; {reason}",
                      },
                      config,
                      before_hash,
                      rejected_properties,
                  )
                  _record_diagnostic(
                      task_id,
                      case_index,
                      event_counter,
                      "selected_action",
                      current_package=current_package,
                      target_package=package,
                      state_hash_value=before_hash,
                      hierarchy_packages=packages,
                      candidate_counts=Counter(action.kind for action in action_list),
                      selected_action=action.to_dict(),
                      message="selected action before execution",
                  )
      
                  device.perform(action)
                  event_id, after_hash = _record_event(
                      task_id,
                      case_index,
                      event_counter,
                      "explore",
                      action.to_dict(),
                      run_dir,
                      device,
                      pre_state_hash=before_hash,
                  )
                  graph.add_edge(before_hash, action, after_hash)
      
                  crash = device.target_fatal_exception()
                  if crash:
                      suppressed = _record_error(task_id, case_index, event_id, "crash", _crash_fingerprint(crash), "鐩爣搴旂敤宕╂簝", crash, run_dir)
                      if not suppressed:
                          break
                  for recovery_action in device.ensure_in_target_app():
                      _record_event(task_id, case_index, event_counter, "system", recovery_action.to_dict(), run_dir, device, marker="SYSTEM_RECOVERY")
                      _record_diagnostic(
                          task_id,
                          case_index,
                          event_counter,
                          "recovery",
                          current_package=device.current_package(),
                          target_package=package,
                          selected_action=recovery_action.to_dict(),
                          message="performed recovery after action left target app",
                      )
                  event_counter += 1
      
          _finish(task_id, "finished")
          _write_summary_report(task_id, run_dir)
      
      
      def _write_summary_report(task_id: int, run_dir: Path) -> None:
          with connect() as db:
              task = dict(db.execute("select * from tasks where id=?", (task_id,)).fetchone())
              errors = [dict(row) for row in db.execute("select * from errors where task_id=?", (task_id,))]
              events = [dict(row) for row in db.execute("select * from events where task_id=? order by id", (task_id,))]
              diagnostics = [dict(row) for row in db.execute("select * from diagnostics where task_id=? order by id", (task_id,))]
          render_summary_report(task, errors, run_dir / "index.html", events, diagnostics)
      
      
      def _recover_or_redump_target_ui(task_id, case_index, event_counter, package, device, run_dir: Path, config, xml, root):
          current_package = device.current_package()
          if current_package == package:
              recovery_timeout = min(config.stable_timeout_sec, 2.0)
              recovery_samples = min(config.stable_samples, 2)
              for attempt in range(3):
                  xml = device.wait_stable(config.stable_poll_ms, recovery_samples, recovery_timeout)
                  root = parse_ui_xml(xml)
                  packages = _hierarchy_packages(root)
                  _record_diagnostic(
                      task_id,
                      case_index,
                      event_counter,
                      "redump",
                      current_package=current_package,
                      target_package=package,
                      state_hash_value=state_hash(xml),
                      hierarchy_packages=packages,
                      message=f"redump attempt {attempt + 1} after hierarchy missed target package",
                  )
                  if contains_package(root, package):
                      return xml, root
              _record_marker(
                  task_id,
                  case_index,
                  event_counter,
                  "DUMP_IGNORED",
                  {
                      "reason": "this hierarchy snapshot does not contain target package controls",
                      "current_package": current_package,
                      "target_package": package,
                      "hierarchy_packages": sorted({node.package for node in iter_nodes(root) if node.package}),
                  },
              )
              _record_snapshot_event(
                  task_id,
                  case_index,
                  event_counter,
                  "diagnostic",
                  {
                      "kind": "dump_ignored",
                      "reason": "this hierarchy snapshot does not contain target package controls",
                      "current_package": current_package,
                      "target_package": package,
                      "hierarchy_packages": sorted({node.package for node in iter_nodes(root) if node.package}),
                  },
                  run_dir,
                  device,
                  xml,
                  marker="DUMP_IGNORED",
              )
              close_overlay = Action("back", system=True)
              device.perform(close_overlay)
              _record_event(
                  task_id,
                  case_index,
                  event_counter,
                  "system",
                  close_overlay.to_dict(),
                  run_dir,
                  device,
                  marker="CLOSE_SYSTEM_OVERLAY",
              )
              _record_diagnostic(
                  task_id,
                  case_index,
                  event_counter,
                  "close_overlay",
                  current_package=current_package,
                  target_package=package,
                  selected_action=close_overlay.to_dict(),
                  message="pressed back after repeated non-target hierarchy snapshots while current app stayed target",
              )
              xml = device.wait_stable(config.stable_poll_ms, recovery_samples, recovery_timeout)
              root = parse_ui_xml(xml)
              packages = _hierarchy_packages(root)
              _record_diagnostic(
                  task_id,
                  case_index,
                  event_counter,
                  "post_overlay_close_dump",
                  current_package=package if package in packages else current_package,
                  target_package=package,
                  state_hash_value=state_hash(xml),
                  hierarchy_packages=packages,
                  message="dumped hierarchy after closing possible system overlay",
              )
              if contains_package(root, package):
                  return xml, root
              return xml, None
      
          recovery_actions = device.ensure_in_target_app()
          if not recovery_actions:
              forced_restart = Action("restart", selector={"packageName": package}, system=True)
              device.perform(forced_restart)
              recovery_actions = [forced_restart]
          for recovery_action in recovery_actions:
              _record_event(
                  task_id,
                  case_index,
                  event_counter,
                  "system",
                  recovery_action.to_dict(),
                  run_dir,
                  device,
                  marker="SYSTEM_RECOVERY",
              )
              _record_diagnostic(
                  task_id,
                  case_index,
                  event_counter,
                  "recovery",
                  current_package=device.current_package(),
                  target_package=package,
                  selected_action=recovery_action.to_dict(),
                  message="performed recovery before choosing action",
              )
          xml = device.wait_stable(config.stable_poll_ms, min(config.stable_samples, 2), min(config.stable_timeout_sec, 3.0))
          root = parse_ui_xml(xml)
          packages = _hierarchy_packages(root)
          _record_diagnostic(
              task_id,
              case_index,
              event_counter,
              "post_recovery_dump",
              current_package=package if package in packages else None,
              target_package=package,
              state_hash_value=state_hash(xml),
              hierarchy_packages=packages,
              message="dumped hierarchy after recovery",
          )
          if not contains_package(root, package):
              return xml, None
          return xml, root
      
      
      def _next_property_name(properties, property_counts, rng) -> str:
          scoped_counts = {name: property_counts.get(name, 0) for name in properties}
          min_count = min(scoped_counts.values()) if scoped_counts else 0
          choices = [name for name, count in scoped_counts.items() if count == min_count]
          return rng.choice(choices)
      
      
      def _applicable_properties(properties, device, property_state: dict) -> tuple[dict, dict[str, str]]:
          applicable = {}
          rejected = {}
          for name, fn in sorted(properties.items()):
              ok, reason = property_precondition_satisfied(fn, device, name, state=property_state)
              if ok:
                  applicable[name] = fn
              else:
                  rejected[name] = reason
          return applicable, rejected
      
      
      def _try_property(
          task_id,
          case_index,
          event_index,
          properties,
          property_counts,
          device,
          run_dir,
          rng,
          auto_allow_permissions: bool,
          property_state: dict,
          selected_property: str | None = None,
      ) -> tuple[bool, int]:
          name = selected_property or _next_property_name(properties, property_counts, rng)
          fn = properties[name]
          validate_property(fn)
          property_counts[name] += 1
          used_events = 0
      
          def recorder(action, kind="property"):
              nonlocal used_events
              _record_event(task_id, case_index, event_index + used_events, kind, action.to_dict(), run_dir, device)
              used_events += 1
      
          ctx = PropertyContext(device, recorder, name, auto_allow_permissions=auto_allow_permissions, state=property_state)
          _record_marker(task_id, case_index, event_index, "PROPERTY_START", {"property": name})
          try:
              fn(ctx)
              _record_marker(task_id, case_index, event_index, "PROPERTY_END", {"property": name, "status": "passed"})
              _record_property_result(task_id, case_index, event_index, name, "passed", "性质执行完成，最终断言通过")
              return False, used_events
          except PreconditionFailed as exc:
              _record_marker(task_id, case_index, event_index, "PROPERTY_END", {"property": name, "status": "not_applicable"})
              _record_property_result(task_id, case_index, event_index, name, "not_applicable", f"前置条件不满足，性质不适用：{exc}")
              return False, used_events
          except InconclusiveProperty as exc:
              _record_marker(task_id, case_index, event_index, "PROPERTY_END", {"property": name, "status": "inconclusive"})
              _record_property_result(task_id, case_index, event_index, name, "inconclusive", f"事件序列未能完整执行，不计为错误：{exc}")
              return False, used_events
          except AssertionError as exc:
              xml = device.dump_xml()
              assertion_type = str(exc).split(":", 1)[0]
              fingerprint = f"{name}:{assertion_type}:{state_hash(xml)}"
              event_id, _ = _record_event(
                  task_id,
                  case_index,
                  event_index + used_events,
                  "property",
                  {"property": name, "assertion": str(exc)},
                  run_dir,
                  device,
              )
              suppressed = _record_error(
                  task_id,
                  case_index,
                  event_id,
                  "property",
                  fingerprint,
                  f"性质违反：{name}",
                  str(exc),
                  run_dir,
                  property_name=name,
              )
              _record_marker(task_id, case_index, event_index, "PROPERTY_END", {"property": name, "status": "failed"})
              _record_property_result(task_id, case_index, event_index, name, "failed", f"最终断言失败，记录为性质违反：{exc}")
              return not suppressed, used_events + 1
          except Exception as exc:
              _record_marker(task_id, case_index, event_index, "PROPERTY_END", {"property": name, "status": "exception"})
              _record_property_result(task_id, case_index, event_index, name, "exception", f"性质执行抛出异常，不计为性质违反：{exc}")
              return False, used_events
      
      
      def _record_event(task_id, case_index, event_index, kind, action_json, run_dir: Path, device: DeviceAdapter, marker=None, pre_state_hash=None):
          stamp = datetime.now().strftime("%H%M%S%f")
          shot = run_dir / f"case-{case_index:03d}-event-{event_index:04d}-{kind}-{stamp}.png"
          xml_path = run_dir / f"case-{case_index:03d}-event-{event_index:04d}-{kind}-{stamp}.xml"
          capture_start = time.monotonic()
          xml = device.wait_stable(300, 1, 2)
          capture_elapsed = time.monotonic() - capture_start
          xml_path.write_text(xml, encoding="utf-8")
          device.screenshot(shot)
          _write_highlight_image(shot, action_json)
          post_hash = state_hash(xml)
          with connect() as db:
              event_id = insert(
                  db,
                  "events",
                  {
                      "task_id": task_id,
                      "case_index": case_index,
                      "event_index": event_index,
                      "kind": kind,
                      "action_json": json.dumps(action_json, ensure_ascii=False),
                      "pre_state_hash": pre_state_hash,
                      "post_state_hash": post_hash,
                      "screenshot_path": str(shot),
                      "hierarchy_path": str(xml_path),
                      "marker": marker,
                      "created_at": now(),
                  },
              )
              insert(
                  db,
                  "diagnostics",
                  {
                      "task_id": task_id,
                      "case_index": case_index,
                      "event_index": event_index,
                      "stage": "capture",
                      "state_hash": post_hash,
                      "hierarchy_packages": json.dumps(_hierarchy_packages(parse_ui_xml(xml)), ensure_ascii=False),
                      "selected_action": json.dumps(action_json, ensure_ascii=False),
                      "message": f"captured post-action screenshot and hierarchy in {capture_elapsed:.2f}s",
                      "created_at": now(),
                  },
              )
          return event_id, post_hash
      
      
      def _record_snapshot_event(task_id, case_index, event_index, kind, action_json, run_dir: Path, device: DeviceAdapter, xml: str, marker=None, pre_state_hash=None):
          stamp = datetime.now().strftime("%H%M%S%f")
          shot = run_dir / f"case-{case_index:03d}-event-{event_index:04d}-{kind}-{stamp}.png"
          xml_path = run_dir / f"case-{case_index:03d}-event-{event_index:04d}-{kind}-{stamp}.xml"
          xml_path.write_text(xml, encoding="utf-8")
          device.screenshot(shot)
          _write_highlight_image(shot, action_json)
          post_hash = state_hash(xml)
          with connect() as db:
              event_id = insert(
                  db,
                  "events",
                  {
                      "task_id": task_id,
                      "case_index": case_index,
                      "event_index": event_index,
                      "kind": kind,
                      "action_json": json.dumps(action_json, ensure_ascii=False),
                      "pre_state_hash": pre_state_hash,
                      "post_state_hash": post_hash,
                      "screenshot_path": str(shot),
                      "hierarchy_path": str(xml_path),
                      "marker": marker,
                      "created_at": now(),
                  },
              )
          return event_id, post_hash
      
      
      def _record_marker(task_id, case_index, event_index, marker, payload):
          with connect() as db:
              insert(
                  db,
                  "events",
                  {
                      "task_id": task_id,
                      "case_index": case_index,
                      "event_index": event_index,
                      "kind": "marker",
                      "action_json": json.dumps(payload, ensure_ascii=False),
                      "pre_state_hash": None,
                      "post_state_hash": None,
                      "screenshot_path": None,
                      "hierarchy_path": None,
                      "marker": marker,
                      "created_at": now(),
                  },
              )
      
      
      def _record_diagnostic(
          task_id,
          case_index,
          event_index,
          stage,
          current_package=None,
          target_package=None,
          state_hash_value=None,
          hierarchy_packages=None,
          candidate_counts=None,
          selected_action=None,
          message=None,
      ):
          with connect() as db:
              insert(
                  db,
                  "diagnostics",
                  {
                      "task_id": task_id,
                      "case_index": case_index,
                      "event_index": event_index,
                      "stage": stage,
                      "current_package": current_package,
                      "target_package": target_package,
                      "state_hash": state_hash_value,
                      "hierarchy_packages": json.dumps(hierarchy_packages or [], ensure_ascii=False),
                      "candidate_counts": json.dumps(dict(candidate_counts or {}), ensure_ascii=False),
                      "selected_action": json.dumps(selected_action or {}, ensure_ascii=False),
                      "message": message,
                      "created_at": now(),
                  },
              )
      
      
      def _record_decision_log(
          task_id,
          case_index,
          event_index,
          decision_type: str,
          action_list: list[Action],
          property_names: list[str],
          selected: dict,
          config: TestConfig,
          state_hash_value: str,
          rejected_properties: dict[str, str] | None = None,
      ) -> None:
          action_candidates = [_action_summary(action) for action in action_list[:30]]
          payload = {
              "decision_type": decision_type,
              "algorithm": config.algorithm,
              "action_weights": config.action_weights,
              "candidate_action_count": len(action_list),
              "candidate_actions": action_candidates,
              "candidate_action_counts": dict(Counter(action.kind for action in action_list)),
              "candidate_properties": property_names,
              "rejected_properties": rejected_properties or {},
              "property_probability": config.property_probability,
              "selected": selected,
          }
          _record_diagnostic(
              task_id,
              case_index,
              event_index,
              "decision",
              state_hash_value=state_hash_value,
              candidate_counts=Counter(action.kind for action in action_list),
              selected_action=payload,
              message=selected.get("reason", ""),
          )
      
      
      def _record_property_result(task_id, case_index, event_index, name: str, status: str, message: str) -> None:
          _record_diagnostic(
              task_id,
              case_index,
              event_index,
              "property_result",
              selected_action={"property": name, "status": status},
              message=message,
          )
      
      
      def _action_summary(action: Action) -> dict:
          selector = action.selector or {}
          target_parts = []
          for key in ("resourceId", "description", "text", "className"):
              value = selector.get(key)
              if value:
                  target_parts.append(f"{key}={value}")
          if action.bounds:
              target_parts.append(f"bounds={action.bounds}")
          if action.coordinates:
              target_parts.append(f"xy={action.coordinates}")
          return {
              "kind": action.kind,
              "target": ", ".join(target_parts) or "无目标控件",
          }
      
      
      def _highlight_path(source: Path) -> Path:
          return source.with_name(f"{source.stem}-highlight{source.suffix}")
      
      
      def _write_highlight_image(source: Path, action: dict) -> None:
          target = _highlight_path(source)
          try:
              with Image.open(source) as img:
                  draw = ImageDraw.Draw(img)
                  width, height = img.size
                  bounds = _coerce_bounds(action.get("bounds"))
                  if bounds:
                      draw.rectangle(bounds, outline="#d93025", width=max(6, width // 120))
                      cx = (bounds[0] + bounds[2]) // 2
                      cy = (bounds[1] + bounds[3]) // 2
                      radius = max(10, width // 80)
                      draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius), outline="#d93025", width=max(4, width // 180))
                  else:
                      label = _action_label(action)
                      pad = max(12, width // 80)
                      box = (pad, pad, min(width - pad, pad + 520), pad + 96)
                      draw.rectangle(box, outline="#d93025", width=max(6, width // 120))
                      draw.text((box[0] + 18, box[1] + 26), label, fill="#d93025", font=_label_font())
                  img.save(target)
          except Exception:
              return
      
      
      def _coerce_bounds(value) -> tuple[int, int, int, int] | None:
          if isinstance(value, (list, tuple)) and len(value) == 4:
              try:
                  left, top, right, bottom = (int(part) for part in value)
              except Exception:
                  return None
              if right > left and bottom > top:
                  return left, top, right, bottom
          return None
      
      
      def _action_label(action: dict) -> str:
          kind = action.get("kind") or "event"
          if kind == "back":
              return "BACK"
          if kind == "swipe":
              return "SWIPE"
          if kind == "restart":
              return "RESTART APP"
          if kind == "force_stop":
              return "FORCE STOP"
          if kind == "clear_app":
              return "CLEAR APP"
          if kind == "clear_logcat":
              return "CLEAR LOGCAT"
          if kind == "permission_allow":
              return "ALLOW PERMISSION"
          return kind.upper()
      
      
      def _label_font():
          try:
              return ImageFont.truetype("arial.ttf", 32)
          except Exception:
              return ImageFont.load_default()
      
      
      def _hierarchy_packages(root) -> list[str]:
          return sorted({node.package for node in iter_nodes(root) if node.package})
      
      
      def _record_error(task_id, case_index, event_id, error_type, fingerprint, title, detail, run_dir: Path, property_name: str | None = None) -> bool:
          with connect() as db:
              duplicate = db.execute(
                  "select id, suppressed from errors where task_id=? and fingerprint=? and error_type=?",
                  (task_id, fingerprint, error_type),
              ).fetchone()
              if duplicate:
                  return bool(duplicate["suppressed"])
      
              rule_id = matching_rule_id(db, error_type, fingerprint, property_name)
              error_id = insert(
                  db,
                  "errors",
                  {
                      "task_id": task_id,
                      "case_index": case_index,
                      "event_id": event_id,
                      "error_type": error_type,
                      "fingerprint": fingerprint,
                      "title": title,
                      "detail": detail,
                      "suppressed": 1 if rule_id else 0,
                      "false_positive_rule_id": rule_id,
                      "created_at": now(),
                  },
              )
              events = [
                  dict(row)
                  for row in db.execute(
                      "select * from events where task_id=? and case_index=? order by id",
                      (task_id, case_index),
                  )
              ]
              report = render_error_report(error_id, title, detail, events, run_dir / f"error-{error_id}.html")
              db.execute("update errors set report_path=? where id=?", (str(report), error_id))
              db.commit()
              return bool(rule_id)
      
      
      def _crash_fingerprint(logcat: str) -> str:
          lines = [line.strip() for line in logcat.splitlines() if line.strip()]
          exception = next((line for line in lines if "Exception" in line or "Error" in line), "FATAL EXCEPTION")
          frame = next((line for line in lines if line.startswith("at ")), "")
          return f"{exception}|{frame}"
      
      
      def _finish(task_id: int, status: str) -> None:
          with connect() as db:
              db.execute("update tasks set status=?, finished_at=? where id=?", (status, now(), task_id))
              db.commit()
      
      
      def _weighted_order(actions, weights, rng):
          pool = list(actions)
          ordered = []
          while pool:
              action = weighted_choice(pool, weights, rng)
              ordered.append(action)
              pool.remove(action)
          return ordered
      from __future__ import annotations
      
      import shutil
      import subprocess
      import time
      from pathlib import Path
      
      import uiautomator2 as u2
      
      from .actions import Action
      from .state import state_hash
      
      
      ALLOW_BUTTON_PATTERN = r"(?i)(allow|\u5141\u8bb8|\u59cb\u7ec8\u5141\u8bb8|\u4ec5\u5728\u4f7f\u7528\u4e2d\u5141\u8bb8)"
      
      
      class DeviceAdapter:
          def __init__(self, device_id: str, min_interval: float = 1.0) -> None:
              self.device_id = device_id
              self.min_interval = min_interval
              self._ensure_command("adb", "Android Platform Tools is not in PATH. Please make sure adb.exe can run in this terminal.")
              self.d = u2.connect(device_id)
              self.package_name: str | None = None
              self._last_action_at = 0.0
      
          def install_apk(self, apk_path: str) -> str:
              if not apk_path.strip():
                  raise RuntimeError("APK path is required.")
              apk = Path(apk_path).expanduser().resolve()
              if not apk.exists() or not apk.is_file():
                  raise RuntimeError(f"APK file does not exist: {apk}")
              if apk.suffix.lower() != ".apk":
                  raise RuntimeError(f"APK path must point to an .apk file: {apk}")
      
              self._run_adb("install", "-r", str(apk), check=True)
              package = self._apk_package(str(apk))
              if not package:
                  raise RuntimeError(
                      "Cannot parse APK package name. Please install Android SDK Build Tools "
                      "and make sure at least one of aapt, aapt2, or apkanalyzer is in PATH."
                  )
              self.package_name = package
              return package
      
          def reset_app(self) -> list[Action]:
              actions = self.reset_app_actions()
              for action in actions:
                  self.perform(action)
              return actions
      
          def reset_app_actions(self) -> list[Action]:
              if not self.package_name:
                  return []
              return [
                  Action("force_stop", selector={"packageName": self.package_name}, system=True),
                  Action("clear_app", selector={"packageName": self.package_name}, system=True),
                  Action("clear_logcat", system=True),
                  Action("restart", selector={"packageName": self.package_name}, system=True),
              ]
      
          def auto_allow_permissions(self) -> list[Action]:
              actions: list[Action] = []
              for _ in range(5):
                  action = self.permission_allow_action()
                  if action is None:
                      break
                  self.perform(action)
                  actions.append(action)
                  time.sleep(0.5)
              return actions
      
          def permission_allow_action(self) -> Action | None:
              button = self.d(textMatches=ALLOW_BUTTON_PATTERN)
              if not button.exists:
                  return None
              return Action("permission_allow", selector={"textMatches": ALLOW_BUTTON_PATTERN}, system=True)
      
          def dump_xml(self) -> str:
              xml = self.d.dump_hierarchy(compressed=False)
              if not xml:
                  raise RuntimeError("uiautomator2 returned empty UI hierarchy. Please unlock the device and keep the target app visible.")
              return str(xml)
      
          def screenshot(self, path: Path) -> None:
              path.parent.mkdir(parents=True, exist_ok=True)
              self.d.screenshot(str(path))
      
          def current_state_hash(self) -> str:
              return state_hash(self.dump_xml())
      
          def current_package(self) -> str | None:
              return self.d.app_current().get("package")
      
          def wait_stable(self, poll_ms: int, samples: int, timeout_sec: float) -> str:
              deadline = time.time() + timeout_sec
              recent: list[str] = []
              last_xml = self.dump_xml()
              while time.time() < deadline:
                  last_xml = self.dump_xml()
                  recent.append(state_hash(last_xml))
                  recent = recent[-samples:]
                  if len(recent) == samples and len(set(recent)) == 1:
                      return last_xml
                  time.sleep(poll_ms / 1000)
              return last_xml
      
          def perform(self, action: Action) -> None:
              elapsed = time.time() - self._last_action_at
              if elapsed < self.min_interval:
                  time.sleep(self.min_interval - elapsed)
              if action.kind == "click" and action.coordinates:
                  self.d.click(*action.coordinates)
              elif action.kind == "long_click" and action.coordinates:
                  self.d.long_click(*action.coordinates)
              elif action.kind == "input" and action.coordinates:
                  self.d.click(*action.coordinates)
                  self.d.send_keys(action.text or "codex-test", clear=True)
              elif action.kind == "swipe":
                  self.d.swipe(500, 1500, 500, 400)
              elif action.kind == "back":
                  self.d.press("back")
              elif action.kind == "restart":
                  if self.package_name:
                      self.d.app_start(self.package_name)
              elif action.kind == "force_stop":
                  if self.package_name:
                      self._run_adb("shell", "am", "force-stop", self.package_name)
              elif action.kind == "clear_app":
                  if self.package_name:
                      self._run_adb("shell", "pm", "clear", self.package_name)
              elif action.kind == "clear_logcat":
                  self._run_adb("logcat", "-c")
              elif action.kind == "permission_allow":
                  button = self.d(textMatches=ALLOW_BUTTON_PATTERN)
                  if button.exists:
                      button.click()
              self._last_action_at = time.time()
      
          def target_fatal_exception(self) -> str | None:
              if not self.package_name:
                  return None
              output = self._run_adb("logcat", "-d", "-t", "1500", "-v", "brief")
              if "FATAL EXCEPTION" not in output or self.package_name not in output:
                  return None
              lines = output.splitlines()
              start = next((i for i, line in enumerate(lines) if "FATAL EXCEPTION" in line), -1)
              if start < 0:
                  return None
              block = "\n".join(lines[start : start + 60])
              return block if self.package_name in block else None
      
          def ensure_in_target_app(self) -> list[Action]:
              if not self.package_name:
                  return []
              current = self.current_package()
              if current == self.package_name:
                  return []
              self.d.press("back")
              time.sleep(1)
              if self.d.app_current().get("package") == self.package_name:
                  return [Action("back", system=True)]
              self.d.app_start(self.package_name)
              return [Action("restart", system=True)]
      
          def _run_adb(self, *args: str, check: bool = False) -> str:
              adb = self._ensure_command("adb", "adb.exe was not found. Add Android SDK platform-tools to PATH.")
              proc = subprocess.run(
                  [adb, "-s", self.device_id, *args],
                  check=False,
                  capture_output=True,
                  text=True,
                  encoding="utf-8",
                  errors="replace",
              )
              output = _completed_output(proc)
              if check and proc.returncode != 0:
                  raise RuntimeError(output.strip() or f"adb command failed: {' '.join(args)}")
              return output
      
          def _apk_package(self, apk_path: str) -> str | None:
              aapt = shutil.which("aapt")
              if aapt:
                  proc = _run_text_command([aapt, "dump", "badging", apk_path])
                  for line in _completed_stdout(proc).splitlines():
                      if line.startswith("package:"):
                          for part in line.split():
                              if part.startswith("name="):
                                  return part.split("=", 1)[1].strip("'")
      
              aapt2 = shutil.which("aapt2")
              if aapt2:
                  proc = _run_text_command([aapt2, "dump", "packagename", apk_path])
                  package = _completed_stdout(proc).strip().splitlines()
                  if package:
                      return package[0].strip()
      
              apkanalyzer = shutil.which("apkanalyzer")
              if apkanalyzer:
                  proc = _run_text_command([apkanalyzer, "manifest", "application-id", apk_path])
                  package = _completed_stdout(proc).strip().splitlines()
                  if package:
                      return package[0].strip()
      
              return None
      
          @staticmethod
          def _ensure_command(name: str, message: str) -> str:
              path = shutil.which(name)
              if not path:
                  raise RuntimeError(message)
              return path
      
      
      def _completed_stdout(proc: subprocess.CompletedProcess) -> str:
          return proc.stdout if isinstance(proc.stdout, str) else ""
      
      
      def _completed_output(proc: subprocess.CompletedProcess) -> str:
          stdout = proc.stdout if isinstance(proc.stdout, str) else ""
          stderr = proc.stderr if isinstance(proc.stderr, str) else ""
          return stdout + stderr
      
      
      def _run_text_command(args: list[str]) -> subprocess.CompletedProcess:
          return subprocess.run(
              args,
              check=False,
              capture_output=True,
              text=True,
              encoding="utf-8",
              errors="replace",
          )
      from __future__ import annotations
      
      from dataclasses import dataclass, field
      from pathlib import Path
      
      
      PROJECT_ROOT = Path(__file__).resolve().parents[1]
      DATA_DIR = PROJECT_ROOT / "data"
      OUTPUTS_DIR = PROJECT_ROOT / "outputs"
      PLUGIN_ALGORITHM_DIR = PROJECT_ROOT / "plugins" / "algorithms"
      PLUGIN_PROPERTY_DIR = PROJECT_ROOT / "plugins" / "properties"
      
      
      @dataclass(frozen=True)
      class TestConfig:
          device_id: str
          apk_path: str
          test_cases: int = 3
          events_per_case: int = 50
          algorithm: str = "random"
          seed: int | None = None
          min_action_interval_sec: float = 1.0
          stable_poll_ms: int = 400
          stable_samples: int = 2
          stable_timeout_sec: float = 4.0
          property_probability: float = 0.2
          enable_properties: bool = False
          text_min_len: int = 1
          text_max_len: int = 12
          action_weights: dict[str, float] = field(
              default_factory=lambda: {
                  "click": 0.7,
                  "long_click": 0.0,
                  "swipe": 0.0,
                  "input": 0.15,
                  "back": 0.05,
              }
          )
          auto_allow_permissions: bool = True
      from __future__ import annotations
      
      import threading
      import time
      from dataclasses import dataclass, field
      
      
      @dataclass
      class TaskControl:
          pause_event: threading.Event = field(default_factory=threading.Event)
          stop_event: threading.Event = field(default_factory=threading.Event)
      
          def wait_if_paused(self) -> None:
              while self.pause_event.is_set() and not self.stop_event.is_set():
                  time.sleep(0.5)
      
      
      CONTROLS: dict[int, TaskControl] = {}
      
      
      def get_control(task_id: int) -> TaskControl:
          return CONTROLS.setdefault(task_id, TaskControl())
      
      
      def clear_control(task_id: int) -> None:
          CONTROLS.pop(task_id, None)
      from __future__ import annotations
      
      import sqlite3
      from pathlib import Path
      from typing import Any
      
      from .config import DATA_DIR
      
      
      DB_PATH = DATA_DIR / "platform.sqlite3"
      
      
      def connect() -> sqlite3.Connection:
          DATA_DIR.mkdir(parents=True, exist_ok=True)
          conn = sqlite3.connect(DB_PATH, check_same_thread=False)
          conn.row_factory = sqlite3.Row
          conn.execute("pragma busy_timeout=1000")
          return conn
      
      
      def init_db() -> None:
          with connect() as db:
              db.execute("pragma journal_mode=wal")
              db.executescript(
                  """
                  create table if not exists tasks (
                      id integer primary key autoincrement,
                      device_id text not null,
                      apk_path text not null,
                      package_name text,
                      status text not null,
                      config_json text not null,
                      run_dir text not null,
                      started_at text not null,
                      finished_at text
                  );
      
                  create table if not exists events (
                      id integer primary key autoincrement,
                      task_id integer not null,
                      case_index integer not null,
                      event_index integer not null,
                      kind text not null,
                      action_json text not null,
                      pre_state_hash text,
                      post_state_hash text,
                      screenshot_path text,
                      hierarchy_path text,
                      marker text,
                      created_at text not null
                  );
      
                  create table if not exists errors (
                      id integer primary key autoincrement,
                      task_id integer not null,
                      case_index integer not null,
                      event_id integer,
                      error_type text not null,
                      fingerprint text not null,
                      title text not null,
                      detail text not null,
                      report_path text,
                      suppressed integer not null default 0,
                      false_positive_rule_id integer,
                      created_at text not null
                  );
      
                  create table if not exists false_positive_rules (
                      id integer primary key autoincrement,
                      name text not null,
                      rule_json text not null,
                      created_at text not null
                  );
      
                  create table if not exists replays (
                      id integer primary key autoincrement,
                      error_id integer not null,
                      task_id integer not null,
                      status text not null,
                      detail text,
                      started_at text not null,
                      finished_at text
                  );
      
                  create table if not exists diagnostics (
                      id integer primary key autoincrement,
                      task_id integer not null,
                      case_index integer,
                      event_index integer,
                      stage text not null,
                      current_package text,
                      target_package text,
                      state_hash text,
                      hierarchy_packages text,
                      candidate_counts text,
                      selected_action text,
                      message text,
                      created_at text not null
                  );
                  """
              )
              _migrate(db)
      
      
      def _migrate(db: sqlite3.Connection) -> None:
          tables = {
              row["name"] for row in db.execute("select name from sqlite_master where type='table'")
          }
          if "errors" in tables:
              _add_column_if_missing(db, "errors", "suppressed", "integer not null default 0")
              _add_column_if_missing(db, "errors", "false_positive_rule_id", "integer")
          if "tasks" in tables:
              _add_column_if_missing(db, "tasks", "finished_at", "text")
          db.commit()
      
      
      def _add_column_if_missing(db: sqlite3.Connection, table: str, column: str, definition: str) -> None:
          columns = {row["name"] for row in db.execute(f"pragma table_info({table})")}
          if column not in columns:
              db.execute(f"alter table {table} add column {column} {definition}")
      
      
      def insert(db: sqlite3.Connection, table: str, values: dict[str, Any]) -> int:
          columns = ", ".join(values)
          placeholders = ", ".join("?" for _ in values)
          cursor = db.execute(
              f"insert into {table} ({columns}) values ({placeholders})",
              list(values.values()),
          )
          db.commit()
          return int(cursor.lastrowid)
      from __future__ import annotations
      
      import json
      from datetime import datetime
      
      from .actions import Action
      from .config import TestConfig
      from .database import connect, insert
      from .device import DeviceAdapter
      
      
      def now() -> str:
          return datetime.now().isoformat(timespec="seconds")
      
      
      def replay_error(error_id: int) -> None:
          with connect() as db:
              error = db.execute("select * from errors where id=?", (error_id,)).fetchone()
              if error is None:
                  return
              task = db.execute("select * from tasks where id=?", (error["task_id"],)).fetchone()
              config = TestConfig(**json.loads(task["config_json"]))
              replay_id = insert(
                  db,
                  "replays",
                  {
                      "error_id": error_id,
                      "task_id": task["id"],
                      "status": "running",
                      "detail": None,
                      "started_at": now(),
                      "finished_at": None,
                  },
              )
      
          try:
              device = DeviceAdapter(config.device_id, config.min_action_interval_sec)
              package = device.install_apk(config.apk_path)
              device.package_name = package
      
              with connect() as db:
                  events = db.execute(
                      """
                      select events.*
                      from events
                      join errors on errors.task_id = events.task_id and errors.case_index = events.case_index
                      where errors.id=? and events.id <= errors.event_id and events.kind != 'marker'
                      order by events.id
                      """,
                      (error_id,),
                  ).fetchall()
      
              has_recorded_reset = any(_event_action_kind(row) in {"force_stop", "clear_app", "clear_logcat", "restart"} for row in events)
              if not has_recorded_reset:
                  device.reset_app()
                  if config.auto_allow_permissions:
                      device.auto_allow_permissions()
      
              for row in events:
                  payload = json.loads(row["action_json"])
                  action = Action(
                      kind=payload.get("kind", row["kind"]),
                      selector=payload.get("selector"),
                      bounds=tuple(payload["bounds"]) if payload.get("bounds") else None,
                      coordinates=tuple(payload["coordinates"]) if payload.get("coordinates") else None,
                      text=payload.get("text"),
                      system=payload.get("system", False),
                  )
                  device.perform(action)
                  device.wait_stable(config.stable_poll_ms, config.stable_samples, config.stable_timeout_sec)
      
              crash = device.target_fatal_exception()
              detail = "重放完成"
              if error["error_type"] == "crash" and not crash:
                  detail = "重放完成，但没有再次观察到目标应用 FATAL EXCEPTION"
              with connect() as db:
                  db.execute("update replays set status=?, detail=?, finished_at=? where id=?", ("finished", detail, now(), replay_id))
                  db.commit()
          except Exception as exc:
              with connect() as db:
                  db.execute("update replays set status=?, detail=?, finished_at=? where id=?", ("failed", str(exc), now(), replay_id))
                  db.commit()
      
      
      def _event_action_kind(row) -> str:
          try:
              return json.loads(row["action_json"] or "{}").get("kind") or row["kind"]
          except json.JSONDecodeError:
              return row["kind"]
      from __future__ import annotations
      
      import json
      import sqlite3
      
      
      def matching_rule_id(db: sqlite3.Connection, error_type: str, fingerprint: str, property_name: str | None = None) -> int | None:
          rows = db.execute("select * from false_positive_rules order by id").fetchall()
          for row in rows:
              rule = json.loads(row["rule_json"])
              if rule.get("error_type") and rule["error_type"] != error_type:
                  continue
              if rule.get("fingerprint") and rule["fingerprint"] != fingerprint:
                  continue
              if rule.get("property") and rule["property"] != property_name:
                  continue
              return int(row["id"])
          return None

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'rg -n "''^(class|def|async def) |@(app|router)'"\\.|(create table|insert into|update |select )\" android-testing-platform/source_code/platform_code backend/app tester/software tester/base_engine.py tester/runner.py windows_worker/worker.py reports/generator.py ai/analyzer.py; Get-Content -Encoding utf8 tester\\software\\software_engine.py; Get-Content -Encoding utf8 tester\\software\\adapters.py; Get-Content -Encoding utf8 tester\\software\\worker.py; Get-Content -Encoding utf8 backend\\app\\main.py; Get-Content -Encoding utf8 backend\\app\\software_tests.py"
    status: Completed · exit 0
      windows_worker/worker.py:19:def retry_uia(operation: Any, attempts: int = 3, delay: float = 0.5) -> Any:
      windows_worker/worker.py:31:def stable_snapshot(controls: Iterable[dict[str, Any]]) -> tuple[list[dict[str, Any]], str]:
      windows_worker/worker.py:45:def control_identifier(control: dict[str, Any]) -> str:
      windows_worker/worker.py:51:def action_key(state_hash: str, action_type: str, identifier: str) -> str:
      windows_worker/worker.py:57:class Candidate:
      windows_worker/worker.py:64:class ApiClient:
      windows_worker/worker.py:135:class Explorer:
      windows_worker/worker.py:334:class InstallerRunner:
      windows_worker/worker.py:400:def process_task(client: ApiClient, task: dict[str, Any]) -> None:
      windows_worker/worker.py:476:def main() -> None:
      ai/analyzer.py:14:class BugAnalysis(BaseModel):
      ai/analyzer.py:26:class AnalysisResponse(BaseModel):
      ai/analyzer.py:32:def _redact(text: str) -> str:
      ai/analyzer.py:53:def analyze_errors(url: str, errors: list[dict], steps: list[dict]) -> dict:
      ai/analyzer.py:171:def analyze_artifacts(url: str, artifacts_dir: Path) -> dict:
      tester/base_engine.py:6:class TestEngine(ABC):
      tester/runner.py:28:class TestRunResult:
      tester/runner.py:34:def _safe_name(value: str, fallback: str) -> str:
      tester/runner.py:42:def _record_step(
      tester/runner.py:70:def _record_error(
      tester/runner.py:90:def _attach_error_listeners(page: Page, errors: list[dict[str, Any]]) -> None:
      tester/runner.py:156:def _control_label(control: Any, fallback: str) -> str:
      tester/runner.py:165:def _exercise_inputs(
      tester/runner.py:219:def _exercise_selects(
      tester/runner.py:262:def _exercise_buttons(
      tester/runner.py:301:def _exercise_controls(
      tester/runner.py:312:def _same_origin_links(page: Page, origin: str) -> list[dict[str, str]]:
      tester/runner.py:327:def _visit_pages(
      tester/runner.py:388:def run_test(url: str, task_id: int, output_root: Path) -> TestRunResult:
      reports/generator.py:23:def _escape(value: Any) -> str:
      reports/generator.py:27:def _load_json(path: Path, fallback: list[dict[str, Any]]) -> list[dict[str, Any]]:
      reports/generator.py:35:def _severity(error_type: str) -> str:
      reports/generator.py:43:def _cause(error_type: str) -> str:
      reports/generator.py:56:def _recommendation(error_type: str) -> str:
      reports/generator.py:69:def _error_card(error: dict[str, Any], analysis: dict[str, Any] | None = None) -> str:
      reports/generator.py:119:def _step_rows(steps: list[dict[str, Any]]) -> str:
      reports/generator.py:142:def generate_report(
      reports/generator.py:285:def _generate_software_report(task_id: int, target: str, artifacts_dir: Path, result: dict[str, Any], status: str) -> Path:
      backend/app\db.py:11:def utc_now() -> str:
      backend/app\db.py:15:def get_connection() -> sqlite3.Connection:
      backend/app\db.py:22:def init_db() -> None:
      backend/app\db.py:60:def recover_interrupted_tasks() -> None:
      backend/app\db.py:68:def create_task(url: str, test_type: str = "web") -> dict[str, Any]:
      backend/app\db.py:86:def update_task(
      backend/app\db.py:121:def get_task(task_id: int) -> dict[str, Any] | None:
      backend/app\db.py:129:def list_tasks(limit: int = 20) -> list[dict[str, Any]]:
      backend/app\schemas.py:11:class TaskCreate(BaseModel):
      backend/app\schemas.py:16:class TaskResponse(BaseModel):
      backend/app\main.py:18:async def lifespan(_: FastAPI):
      backend/app\main.py:43:@app.get("/health")
      backend/app\main.py:44:def health_check() -> dict[str, str]:
      backend/app\main.py:48:@app.get("/api/ai/status")
      backend/app\main.py:49:def get_ai_status() -> dict:
      backend/app\main.py:54:@app.post(
      backend/app\main.py:59:def create_test_task(payload: TaskCreate) -> TaskResponse:
      backend/app\main.py:66:@app.post("/api/software-tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
      backend/app\main.py:67:async def create_software_task(file: UploadFile = File(...)) -> TaskResponse:
      backend/app\main.py:87:def execute_task(task_id: int, url: str, test_type: str = "web") -> None:
      backend/app\main.py:155:@app.post(
      backend/app\main.py:159:def run_test_task(task_id: int, background_tasks: BackgroundTasks) -> TaskResponse:
      backend/app\main.py:189:@app.get("/api/tasks", response_model=list[TaskResponse])
      backend/app\main.py:190:def get_test_tasks(
      backend/app\main.py:196:@app.get("/api/tasks/{task_id}", response_model=TaskResponse)
      backend/app\main.py:197:def get_test_task(task_id: int) -> TaskResponse:
      backend/app\main.py:207:@app.get("/api/tasks/{task_id}/report")
      backend/app\main.py:208:def get_test_report(task_id: int) -> FileResponse:
      backend/app\main.py:227:@app.get("/api/tasks/{task_id}/results")
      backend/app\main.py:228:def get_test_results(task_id: int) -> dict:
      backend/app\main.py:253:@app.get("/api/tasks/{task_id}/artifacts/{artifact_name:path}")
      backend/app\main.py:254:def get_test_artifact(task_id: int, artifact_name: str) -> FileResponse:
      backend/app\software_tests.py:26:class WorkerIdentity(BaseModel):
      backend/app\software_tests.py:30:class WorkerEvent(BaseModel):
      backend/app\software_tests.py:36:class WorkerCompletion(BaseModel):
      backend/app\software_tests.py:42:def init_software_test_db() -> None:
      backend/app\software_tests.py:91:def require_worker_token(x_worker_token: str | None = Header(default=None)) -> None:
      backend/app\software_tests.py:97:def _task_dir(task_id: int) -> Path:
      backend/app\software_tests.py:101:def _serialize(row: sqlite3.Row | None, include_events: bool = False) -> dict[str, Any] | None:
      backend/app\software_tests.py:126:def _get_job(task_id: int) -> sqlite3.Row | None:
      backend/app\software_tests.py:131:def _run_static_analysis(task_id: int, exe_path: str) -> None:
      backend/app\software_tests.py:161:def _owned_job(task_id: int, worker_id: str) -> sqlite3.Row:
      backend/app\software_tests.py:173:@router.post("/software-tests", status_code=status.HTTP_201_CREATED)
      backend/app\software_tests.py:174:async def create_software_test(
      backend/app\software_tests.py:219:@router.get("/software-tests/{task_id}")
      backend/app\software_tests.py:220:def get_software_test(task_id: int) -> dict[str, Any]:
      backend/app\software_tests.py:227:@router.get("/software-tests")
      backend/app\software_tests.py:228:def list_software_tests(limit: int = 20) -> list[dict[str, Any]]:
      backend/app\software_tests.py:238:@router.get("/software-tests/{task_id}/artifacts/{artifact_name:path}")
      backend/app\software_tests.py:239:def get_software_test_artifact(task_id: int, artifact_name: str) -> FileResponse:
      backend/app\software_tests.py:249:@router.post("/software-worker/tasks/claim", dependencies=[Depends(require_worker_token)])
      backend/app\software_tests.py:250:def claim_software_test(identity: WorkerIdentity) -> dict[str, Any] | None:
      backend/app\software_tests.py:272:@router.get("/software-worker/tasks/{task_id}/exe", dependencies=[Depends(require_worker_token)])
      backend/app\software_tests.py:273:def download_software_test_exe(task_id: int, worker_id: str) -> FileResponse:
      backend/app\software_tests.py:281:@router.post("/software-worker/tasks/{task_id}/heartbeat", dependencies=[Depends(require_worker_token)])
      backend/app\software_tests.py:282:def heartbeat_software_test(task_id: int, identity: WorkerIdentity) -> dict[str, Any]:
      backend/app\software_tests.py:294:@router.post("/software-worker/tasks/{task_id}/events", dependencies=[Depends(require_worker_token)])
      backend/app\software_tests.py:295:def add_software_test_event(task_id: int, worker_id: str, event: WorkerEvent) -> dict[str, int]:
      backend/app\software_tests.py:305:@router.post("/software-worker/tasks/{task_id}/artifacts", dependencies=[Depends(require_worker_token)])
      backend/app\software_tests.py:306:async def upload_software_test_artifact(
      backend/app\software_tests.py:322:@router.post("/software-worker/tasks/{task_id}/complete", dependencies=[Depends(require_worker_token)])
      backend/app\software_tests.py:323:def complete_software_test(task_id: int, worker_id: str, completion: WorkerCompletion) -> dict[str, Any]:
      tester/software\adapters.py:5:def run_json_tool(command: list[str], timeout: int = 120) -> tuple[dict[str, Any] | None, str | None]:
      tester/software\crash_detector.py:3:def normalize_crash(item: dict[str, Any]) -> dict[str, Any]:
      tester/software\crash_detector.py:7:def unavailable_crash_detector(reason: str = "Windows 隔离运行环境未配置，未启动目标软件。") -> dict[str, Any]:
      tester/software\behavior_monitor.py:6:def normalize_event(event: dict[str, Any]) -> dict[str, Any]:
      tester/software\behavior_monitor.py:10:def unavailable_monitor(reason: str = "Windows Worker/VM 未配置，未在 API 服务器执行软件。") -> dict[str, Any]:
      tester/software\software_engine.py:9:class SoftwareSecurityEngine(TestEngine):
      tester/software\dependency_scanner.py:6:def _local_tool(name: str) -> str:
      tester/software\dependency_scanner.py:11:def scan_dependencies(path: Path) -> dict[str, Any]:
      tester/software\static_analyzer.py:11:def _tool_json(command: list[str], cwd: Path) -> tuple[dict[str, Any] | None, str | None]:
      tester/software\static_analyzer.py:32:def analyze_file(path: Path) -> dict[str, Any]:
      tester/software\static_analyzer.py:91:def _capa_command(path: Path) -> list[str]:
      tester/software\static_analyzer.py:124:def _diec_command(path: Path) -> list[str]:
      tester/software\worker.py:5:class SoftwareWorker(ABC):
      tester/software\worker.py:13:class UnconfiguredWindowsWorker(SoftwareWorker):
      tester/software\test_engine_smoke.py:5:def test_engine_smoke():
      android-testing-platform/source_code/platform_code\config.py:15:class TestConfig:
      android-testing-platform/source_code/platform_code\database.py:13:def connect() -> sqlite3.Connection:
      android-testing-platform/source_code/platform_code\database.py:21:def init_db() -> None:
      android-testing-platform/source_code/platform_code\database.py:26:            create table if not exists tasks (
      android-testing-platform/source_code/platform_code\database.py:38:            create table if not exists events (
      android-testing-platform/source_code/platform_code\database.py:53:            create table if not exists errors (
      android-testing-platform/source_code/platform_code\database.py:68:            create table if not exists false_positive_rules (
      android-testing-platform/source_code/platform_code\database.py:75:            create table if not exists replays (
      android-testing-platform/source_code/platform_code\database.py:85:            create table if not exists diagnostics (
      android-testing-platform/source_code/platform_code\database.py:105:def _migrate(db: sqlite3.Connection) -> None:
      android-testing-platform/source_code/platform_code\database.py:107:        row["name"] for row in db.execute("select name from sqlite_master where type='table'")
      android-testing-platform/source_code/platform_code\database.py:117:def _add_column_if_missing(db: sqlite3.Connection, table: str, column: str, definition: str) -> None:
      android-testing-platform/source_code/platform_code\database.py:123:def insert(db: sqlite3.Connection, table: str, values: dict[str, Any]) -> int:
      android-testing-platform/source_code/platform_code\database.py:127:        f"insert into {table} ({columns}) values ({placeholders})",
      android-testing-platform/source_code/platform_code\device.py:17:class DeviceAdapter:
      android-testing-platform/source_code/platform_code\device.py:214:def _completed_stdout(proc: subprocess.CompletedProcess) -> str:
      android-testing-platform/source_code/platform_code\device.py:218:def _completed_output(proc: subprocess.CompletedProcess) -> str:
      android-testing-platform/source_code/platform_code\device.py:224:def _run_text_command(args: list[str]) -> subprocess.CompletedProcess:
      android-testing-platform/source_code/platform_code\control.py:9:class TaskControl:
      android-testing-platform/source_code/platform_code\control.py:21:def get_control(task_id: int) -> TaskControl:
      android-testing-platform/source_code/platform_code\control.py:25:def clear_control(task_id: int) -> None:
      android-testing-platform/source_code/platform_code\actions.py:11:class Action:
      android-testing-platform/source_code/platform_code\actions.py:23:def center(bounds: tuple[int, int, int, int]) -> tuple[int, int]:
      android-testing-platform/source_code/platform_code\actions.py:28:def selector_for(node: UiNode) -> dict[str, Any]:
      android-testing-platform/source_code/platform_code\actions.py:41:def candidates(root: UiNode, target_package: str | None = None) -> list[Action]:
      android-testing-platform/source_code/platform_code\actions.py:63:def _node_actions(node: UiNode, target_package: str | None) -> list[Action]:
      android-testing-platform/source_code/platform_code\actions.py:79:def _is_noise_leaf(node: UiNode) -> bool:
      android-testing-platform/source_code/platform_code\actions.py:83:def _is_noise_node(node: UiNode) -> bool:
      android-testing-platform/source_code/platform_code\actions.py:95:def weighted_choice(actions: list[Action], weights: dict[str, float], rng: random.Random) -> Action:
      android-testing-platform/source_code/platform_code\main.py:29:@app.on_event("startup")
      android-testing-platform/source_code/platform_code\main.py:30:def startup() -> None:
      android-testing-platform/source_code/platform_code\main.py:34:@app.get("/", response_class=HTMLResponse)
      android-testing-platform/source_code/platform_code\main.py:35:def index(request: Request) -> str:
      android-testing-platform/source_code/platform_code\main.py:37:        tasks = [dict(row) for row in db.execute("select * from tasks order by id desc limit 20")]
      android-testing-platform/source_code/platform_code\main.py:42:@app.post("/tasks")
      android-testing-platform/source_code/platform_code\main.py:43:def create_task(
      android-testing-platform/source_code/platform_code\main.py:94:        db.execute("update tasks set run_dir=? where id=?", (str(OUTPUTS_DIR / f"task-{task_id}"), task_id))
      android-testing-platform/source_code/platform_code\main.py:100:@app.get("/tasks/{task_id}", response_class=HTMLResponse)
      android-testing-platform/source_code/platform_code\main.py:101:def task_detail(task_id: int) -> str:
      android-testing-platform/source_code/platform_code\main.py:103:        row = db.execute("select * from tasks where id=?", (task_id,)).fetchone()
      android-testing-platform/source_code/platform_code\main.py:107:        events = [dict(row) for row in db.execute("select * from events where task_id=? order by id desc limit 15", (task_id,))]
      android-testing-platform/source_code/platform_code\main.py:108:        errors = [dict(row) for row in db.execute("select * from errors where task_id=? order by id", (task_id,))]
      android-testing-platform/source_code/platform_code\main.py:109:        replays = [dict(row) for row in db.execute("select * from replays where task_id=? order by id desc", (task_id,))]
      android-testing-platform/source_code/platform_code\main.py:110:        diagnostics = [dict(row) for row in db.execute("select * from diagnostics where task_id=? order by id desc limit 12", (task_id,))]
      android-testing-platform/source_code/platform_code\main.py:113:            for row in db.execute("select * from diagnostics where task_id=? and stage='decision' order by id desc limit 8", (task_id,))
      android-testing-platform/source_code/platform_code\main.py:125:@app.get("/tasks/{task_id}/live")
      android-testing-platform/source_code/platform_code\main.py:126:def task_live(task_id: int) -> JSONResponse:
      android-testing-platform/source_code/platform_code\main.py:128:        row = db.execute("select * from tasks where id=?", (task_id,)).fetchone()
      android-testing-platform/source_code/platform_code\main.py:134:            for row in db.execute("select * from events where task_id=? order by id desc limit 15", (task_id,))
      android-testing-platform/source_code/platform_code\main.py:136:        errors = [dict(row) for row in db.execute("select * from errors where task_id=? order by id", (task_id,))]
      android-testing-platform/source_code/platform_code\main.py:137:        diagnostics = [dict(row) for row in db.execute("select * from diagnostics where task_id=? order by id desc limit 12", (task_id,))]
      android-testing-platform/source_code/platform_code\main.py:140:            for row in db.execute("select * from diagnostics where task_id=? and stage='decision' order by id desc limit 8", (task_id,))
      android-testing-platform/source_code/platform_code\main.py:142:        event_count = db.execute("select count(*) from events where task_id=?", (task_id,)).fetchone()[0]
      android-testing-platform/source_code/platform_code\main.py:144:            "select case_index, event_index from events where task_id=? order by id desc limit 1",
      android-testing-platform/source_code/platform_code\main.py:168:@app.post("/errors/{error_id}/false-positive")
      android-testing-platform/source_code/platform_code\main.py:169:async def false_positive(
      android-testing-platform/source_code/platform_code\main.py:176:        err = db.execute("select * from errors where id=?", (error_id,)).fetchone()
      android-testing-platform/source_code/platform_code\main.py:194:        db.execute("update errors set suppressed=1, false_positive_rule_id=? where id=?", (rule_id, error_id))
      android-testing-platform/source_code/platform_code\main.py:199:@app.post("/errors/{error_id}/replay")
      android-testing-platform/source_code/platform_code\main.py:200:async def replay(error_id: int, background: BackgroundTasks) -> RedirectResponse:
      android-testing-platform/source_code/platform_code\main.py:205:@app.post("/tasks/{task_id}/pause")
      android-testing-platform/source_code/platform_code\main.py:206:def pause_task(task_id: int) -> RedirectResponse:
      android-testing-platform/source_code/platform_code\main.py:209:        db.execute("update tasks set status=? where id=? and status='running'", ("paused", task_id))
      android-testing-platform/source_code/platform_code\main.py:214:@app.post("/tasks/{task_id}/resume")
      android-testing-platform/source_code/platform_code\main.py:215:def resume_task(task_id: int) -> RedirectResponse:
      android-testing-platform/source_code/platform_code\main.py:218:        db.execute("update tasks set status=? where id=? and status='paused'", ("running", task_id))
      android-testing-platform/source_code/platform_code\main.py:223:@app.post("/tasks/{task_id}/stop")
      android-testing-platform/source_code/platform_code\main.py:224:def stop_task(task_id: int) -> RedirectResponse:
      android-testing-platform/source_code/platform_code\main.py:229:def _safe_run(task_id: int, config: TestConfig) -> None:
      android-testing-platform/source_code/platform_code\main.py:235:            db.execute("update tasks set status=?, finished_at=? where id=?", (f"failed: {exc}\n{detail}", datetime.now().isoformat(timespec="seconds"), task_id))
      android-testing-platform/source_code/platform_code\main.py:240:def _decorate_event(event: dict) -> dict:
      android-testing-platform/source_code/platform_code\main.py:254:def _event_display(event: dict, action: dict) -> tuple[str, str]:
      android-testing-platform/source_code/platform_code\main.py:272:def _event_kind_label(kind: str) -> str:
      android-testing-platform/source_code/platform_code\main.py:282:def _property_status_label(status: str) -> str:
      android-testing-platform/source_code/platform_code\main.py:293:def _decorate_decision_log(item: dict) -> dict:
      android-testing-platform/source_code/platform_code\main.py:310:def _selected_decision_summary(selected: dict) -> str:
      android-testing-platform/source_code/platform_code\main.py:319:def _event_screenshot_url(path_value: str | None) -> str:
      android-testing-platform/source_code/platform_code\main.py:329:def _output_url(path_value: str | None) -> str:
      android-testing-platform/source_code/platform_code\main.py:340:def _write_summary_after_failure(task_id: int) -> None:
      android-testing-platform/source_code/platform_code\main.py:346:        row = db.execute("select * from tasks where id=?", (task_id,)).fetchone()
      android-testing-platform/source_code/platform_code\main.py:350:        errors = [dict(row) for row in db.execute("select * from errors where task_id=?", (task_id,))]
      android-testing-platform/source_code/platform_code\main.py:351:        events = [dict(row) for row in db.execute("select * from events where task_id=? order by id", (task_id,))]
      android-testing-platform/source_code/platform_code\main.py:352:        diagnostics = [dict(row) for row in db.execute("select * from diagnostics where task_id=? order by id", (task_id,))]
      android-testing-platform/source_code/platform_code\main.py:356:def _action_target(action: dict) -> str:
      android-testing-platform/source_code/platform_code\main.py:370:def _config_view(config_json: str | None) -> list[dict[str, str]]:
      android-testing-platform/source_code/platform_code\algorithms.py:14:class StateGraph:
      android-testing-platform/source_code/platform_code\algorithms.py:31:class AlgorithmContext:
      android-testing-platform/source_code/platform_code\algorithms.py:37:class Explorer:
      android-testing-platform/source_code/platform_code\algorithms.py:44:class RandomExplorer(Explorer):
      android-testing-platform/source_code/platform_code\algorithms.py:51:class DFSExplorer(Explorer):
      android-testing-platform/source_code/platform_code\algorithms.py:58:class BFSExplorer(Explorer):
      android-testing-platform/source_code/platform_code\algorithms.py:74:def _action_seen(graph: StateGraph, state_hash: str, action: Action) -> int:
      android-testing-platform/source_code/platform_code\algorithms.py:78:def _target_seen(graph: StateGraph, state_hash: str, action: Action) -> int:
      android-testing-platform/source_code/platform_code\algorithms.py:83:def _navigation_penalty(action: Action) -> int:
      android-testing-platform/source_code/platform_code\algorithms.py:93:def _primary_actions(actions: list[Action]) -> list[Action]:
      android-testing-platform/source_code/platform_code\algorithms.py:98:def _coverage_key(graph: StateGraph, state_hash: str, action: Action) -> tuple[int, ...]:
      android-testing-platform/source_code/platform_code\algorithms.py:110:def _action_key(action: Action) -> tuple:
      android-testing-platform/source_code/platform_code\algorithms.py:114:def _target_key(action: Action) -> tuple:
      android-testing-platform/source_code/platform_code\algorithms.py:127:def _kind_penalty(action: Action) -> int:
      android-testing-platform/source_code/platform_code\algorithms.py:137:def _semantic_penalty(action: Action) -> int:
      android-testing-platform/source_code/platform_code\algorithms.py:146:def load_algorithms() -> dict[str, Explorer]:
      android-testing-platform/source_code/platform_code\algorithms.py:162:def _load_module(path: Path):
      android-testing-platform/source_code/platform_code\false_positives.py:7:def matching_rule_id(db: sqlite3.Connection, error_type: str, fingerprint: str, property_name: str | None = None) -> int | None:
      android-testing-platform/source_code/platform_code\false_positives.py:8:    rows = db.execute("select * from false_positive_rules order by id").fetchall()
      android-testing-platform/source_code/platform_code\properties.py:15:class PreconditionFailed(AssertionError):
      android-testing-platform/source_code/platform_code\properties.py:19:class InconclusiveProperty(Exception):
      android-testing-platform/source_code/platform_code\properties.py:23:class PreconditionSatisfied(Exception):
      android-testing-platform/source_code/platform_code\properties.py:28:class PropertyResult:
      android-testing-platform/source_code/platform_code\properties.py:35:class PropertyContext:
      android-testing-platform/source_code/platform_code\properties.py:144:class PreconditionProbeContext(PropertyContext):
      android-testing-platform/source_code/platform_code\properties.py:170:def property_precondition_satisfied(fn: Callable[[PropertyContext], None], device, name: str, state: dict | None = None) -> tuple[bool, str]:
      android-testing-platform/source_code/platform_code\properties.py:188:def load_properties() -> dict[str, Callable[[PropertyContext], None]]:
      android-testing-platform/source_code/platform_code\properties.py:199:def validate_property(fn: Callable) -> None:
      android-testing-platform/source_code/platform_code\properties.py:205:def _load_module(path: Path):
      android-testing-platform/source_code/platform_code\properties.py:214:def _bounds_from_info(info: dict) -> tuple[int, int, int, int] | None:
      android-testing-platform/source_code/platform_code\properties.py:221:def _center(bounds: tuple[int, int, int, int]) -> tuple[int, int]:
      android-testing-platform/source_code/platform_code\properties.py:226:def _object_count(obj) -> int:
      android-testing-platform/source_code/platform_code\properties.py:238:def _selector_count_from_xml(xml: str, selector: dict) -> int:
      android-testing-platform/source_code/platform_code\properties.py:246:def _selector_texts_from_xml(xml: str, selector: dict) -> list[str]:
      android-testing-platform/source_code/platform_code\properties.py:254:def _object_count_fallback(selector: dict) -> int:
      android-testing-platform/source_code/platform_code\properties.py:258:def _node_matches_selector(attrs: dict, selector: dict) -> bool:
      android-testing-platform/source_code/platform_code\properties.py:268:def _node_attr(attrs: dict, key: str) -> str:
      android-testing-platform/source_code/platform_code\replay.py:12:def now() -> str:
      android-testing-platform/source_code/platform_code\replay.py:16:def replay_error(error_id: int) -> None:
      android-testing-platform/source_code/platform_code\replay.py:18:        error = db.execute("select * from errors where id=?", (error_id,)).fetchone()
      android-testing-platform/source_code/platform_code\replay.py:21:        task = db.execute("select * from tasks where id=?", (error["task_id"],)).fetchone()
      android-testing-platform/source_code/platform_code\replay.py:44:                select events.*
      android-testing-platform/source_code/platform_code\replay.py:77:            db.execute("update replays set status=?, detail=?, finished_at=? where id=?", ("finished", detail, now(), replay_id))
      android-testing-platform/source_code/platform_code\replay.py:81:            db.execute("update replays set status=?, detail=?, finished_at=? where id=?", ("failed", str(exc), now(), replay_id))
      android-testing-platform/source_code/platform_code\replay.py:85:def _event_action_kind(row) -> str:
      android-testing-platform/source_code/platform_code\state.py:20:class UiNode:
      android-testing-platform/source_code/platform_code\state.py:38:def parse_bounds(raw: str | None) -> tuple[int, int, int, int] | None:
      android-testing-platform/source_code/platform_code\state.py:47:def clean_text(value: str | None) -> str:
      android-testing-platform/source_code/platform_code\state.py:54:def parse_ui_xml(xml_text: str) -> UiNode:
      android-testing-platform/source_code/platform_code\state.py:75:def _parse_node(elem: ET.Element) -> UiNode:
      android-testing-platform/source_code/platform_code\state.py:92:def _short_resource(resource_id: str) -> str:
      android-testing-platform/source_code/platform_code\state.py:98:def normalized_repr(node: UiNode) -> str:
      android-testing-platform/source_code/platform_code\state.py:102:def state_hash(xml_text: str) -> str:
      android-testing-platform/source_code/platform_code\state.py:106:def _repr_node(node: UiNode) -> str:
      android-testing-platform/source_code/platform_code\state.py:121:def _collapse_repeated_siblings(node: UiNode) -> UiNode:
      android-testing-platform/source_code/platform_code\state.py:145:def iter_leaf_nodes(node: UiNode) -> Iterable[UiNode]:
      android-testing-platform/source_code/platform_code\state.py:152:def iter_nodes(node: UiNode) -> Iterable[UiNode]:
      android-testing-platform/source_code/platform_code\state.py:158:def contains_package(node: UiNode, package_name: str) -> bool:
      android-testing-platform/source_code/platform_code\reports.py:11:def render_error_report(error_id: int, title: str, detail: str, events: list[dict], output: Path) -> Path:
      android-testing-platform/source_code/platform_code\reports.py:79:def render_summary_report(task: dict, errors: list[dict], output: Path, events: list[dict] | None = None, diagnostics: list[dict] | None = None) -> Path:
      android-testing-platform/source_code/platform_code\reports.py:145:def _case_sections(events: list[dict], diagnostics: list[dict], errors: list[dict], out_dir: Path) -> str:
      android-testing-platform/source_code/platform_code\reports.py:192:def _case_nav(indices: list[int], events: list[dict], diagnostics: list[dict], errors: list[dict]) -> str:
      android-testing-platform/source_code/platform_code\reports.py:207:def _case_indices(events: list[dict], diagnostics: list[dict], errors: list[dict]) -> list[int]:
      android-testing-platform/source_code/platform_code\reports.py:216:def _case_error_link(err: dict) -> str:
      android-testing-platform/source_code/platform_code\reports.py:224:def _summary_event_row(event: dict, out_dir: Path) -> str:
      android-testing-platform/source_code/platform_code\reports.py:246:def _diagnostic_row(item: dict) -> str:
      android-testing-platform/source_code/platform_code\reports.py:261:def _event_prefix(item: dict) -> str:
      android-testing-platform/source_code/platform_code\reports.py:269:def _relative_or_copy_image(source: Path, out_dir: Path) -> str:
      android-testing-platform/source_code/platform_code\reports.py:279:def _highlighted_or_original(source: Path) -> Path:
      android-testing-platform/source_code/platform_code\reports.py:284:def _annotated_image(source: Path, action: dict, out_dir: Path, final_error: bool) -> str:
      android-testing-platform/source_code/platform_code\reports.py:310:def _load_action(event: dict) -> dict:
      android-testing-platform/source_code/platform_code\reports.py:317:def _action_label(action: dict) -> str:
      android-testing-platform/source_code/platform_code\runner.py:27:def now() -> str:
      android-testing-platform/source_code/platform_code\runner.py:31:def run_task(task_id: int, config: TestConfig) -> None:
      android-testing-platform/source_code/platform_code\runner.py:42:def _run_task(task_id: int, config: TestConfig) -> None:
      android-testing-platform/source_code/platform_code\runner.py:57:        db.execute("update tasks set package_name=?, status=? where id=?", (package, "running", task_id))
      android-testing-platform/source_code/platform_code\runner.py:275:def _write_summary_report(task_id: int, run_dir: Path) -> None:
      android-testing-platform/source_code/platform_code\runner.py:277:        task = dict(db.execute("select * from tasks where id=?", (task_id,)).fetchone())
      android-testing-platform/source_code/platform_code\runner.py:278:        errors = [dict(row) for row in db.execute("select * from errors where task_id=?", (task_id,))]
      android-testing-platform/source_code/platform_code\runner.py:279:        events = [dict(row) for row in db.execute("select * from events where task_id=? order by id", (task_id,))]
      android-testing-platform/source_code/platform_code\runner.py:280:        diagnostics = [dict(row) for row in db.execute("select * from diagnostics where task_id=? order by id", (task_id,))]
      android-testing-platform/source_code/platform_code\runner.py:284:def _recover_or_redump_target_ui(task_id, case_index, event_counter, package, device, run_dir: Path, config, xml, root):
      android-testing-platform/source_code/platform_code\runner.py:420:def _next_property_name(properties, property_counts, rng) -> str:
      android-testing-platform/source_code/platform_code\runner.py:427:def _applicable_properties(properties, device, property_state: dict) -> tuple[dict, dict[str, str]]:
      android-testing-platform/source_code/platform_code\runner.py:439:def _try_property(
      android-testing-platform/source_code/platform_code\runner.py:511:def _record_event(task_id, case_index, event_index, kind, action_json, run_dir: Path, device: DeviceAdapter, marker=None, pre_state_hash=None):
      android-testing-platform/source_code/platform_code\runner.py:558:def _record_snapshot_event(task_id, case_index, event_index, kind, action_json, run_dir: Path, device: DeviceAdapter, xml: str, marker=None, pre_state_hash=None):
      android-testing-platform/source_code/platform_code\runner.py:587:def _record_marker(task_id, case_index, event_index, marker, payload):
      android-testing-platform/source_code/platform_code\runner.py:608:def _record_diagnostic(
      android-testing-platform/source_code/platform_code\runner.py:642:def _record_decision_log(
      android-testing-platform/source_code/platform_code\runner.py:679:def _record_property_result(task_id, case_index, event_index, name: str, status: str, message: str) -> None:
      android-testing-platform/source_code/platform_code\runner.py:690:def _action_summary(action: Action) -> dict:
      android-testing-platform/source_code/platform_code\runner.py:707:def _highlight_path(source: Path) -> Path:
      android-testing-platform/source_code/platform_code\runner.py:711:def _write_highlight_image(source: Path, action: dict) -> None:
      android-testing-platform/source_code/platform_code\runner.py:735:def _coerce_bounds(value) -> tuple[int, int, int, int] | None:
      android-testing-platform/source_code/platform_code\runner.py:746:def _action_label(action: dict) -> str:
      android-testing-platform/source_code/platform_code\runner.py:765:def _label_font():
      android-testing-platform/source_code/platform_code\runner.py:772:def _hierarchy_packages(root) -> list[str]:
      android-testing-platform/source_code/platform_code\runner.py:776:def _record_error(task_id, case_index, event_id, error_type, fingerprint, title, detail, run_dir: Path, property_name: str | None = None) -> bool:
      android-testing-platform/source_code/platform_code\runner.py:779:            "select id, suppressed from errors where task_id=? and fingerprint=? and error_type=?",
      android-testing-platform/source_code/platform_code\runner.py:805:                "select * from events where task_id=? and case_index=? order by id",
      android-testing-platform/source_code/platform_code\runner.py:810:        db.execute("update errors set report_path=? where id=?", (str(report), error_id))
      android-testing-platform/source_code/platform_code\runner.py:815:def _crash_fingerprint(logcat: str) -> str:
      android-testing-platform/source_code/platform_code\runner.py:822:def _finish(task_id: int, status: str) -> None:
      android-testing-platform/source_code/platform_code\runner.py:824:        db.execute("update tasks set status=?, finished_at=? where id=?", (status, now(), task_id))
      android-testing-platform/source_code/platform_code\runner.py:828:def _weighted_order(actions, weights, rng):
      import json
      from pathlib import Path
      from typing import Any
      from tester.base_engine import TestEngine
      from .static_analyzer import analyze_file
      from .dependency_scanner import scan_dependencies
      
      
      class SoftwareSecurityEngine(TestEngine):
          """Safe MVP: analyze only; execution is delegated to a future Windows Worker."""
      
          def create_task(self) -> None:
              self.artifacts_dir.mkdir(parents=True, exist_ok=True)
      
          def run(self) -> dict[str, Any]:
              self.create_task()
              path = Path(self.target)
              if path.suffix.lower() not in {".exe", ".msi"}:
                  raise ValueError("仅支持 .exe 或 .msi 文件")
              static = analyze_file(path)
              dependency = scan_dependencies(path)
              dynamic = {"type": "dynamic_analysis", "events": [], "tool_errors": []}
              crash = {"type": "crash_detection", "crashes": [], "tool_errors": []}
              findings = []
              for error in static["tool_errors"] + dependency["tool_errors"] + dynamic["tool_errors"] + crash["tool_errors"]:
                  findings.append({"id": f"FIND-{len(findings)+1:03d}", "type": "security", "category": "tool_unavailable", "severity": "info", "title": "安全测试能力未配置", "description": error, "evidence": [error], "steps": [], "source": "software-engine", "status": "potential"})
              result = {"static_analysis": static, "dependency_scan": dependency, "dynamic_analysis": dynamic, "crash_detection": crash, "findings": findings}
              (self.artifacts_dir / "software_results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
              (self.artifacts_dir / "findings.json").write_text(json.dumps(findings, ensure_ascii=False, indent=2), encoding="utf-8")
              return result
      
          def collect_results(self) -> dict[str, Any]:
              return json.loads((self.artifacts_dir / "software_results.json").read_text(encoding="utf-8"))
      
          def stop(self) -> None:
              return None
      """Optional command adapters. Missing tools are reported, never fabricated."""
      import shutil, subprocess
      from typing import Any
      
      def run_json_tool(command: list[str], timeout: int = 120) -> tuple[dict[str, Any] | None, str | None]:
          if not shutil.which(command[0]):
              return None, f"工具不可用：{command[0]}"
          try:
              p = subprocess.run(command, capture_output=True, text=True, timeout=timeout, check=False)
              if p.returncode != 0:
                  return None, f"工具执行失败：{command[0]}（退出码 {p.returncode}）"
              import json
              return json.loads(p.stdout), None
          except Exception as exc:
              return None, f"工具输出无效：{command[0]}（{exc}）"
      """Pluggable Windows isolation worker contract; never executes on API host."""
      from abc import ABC, abstractmethod
      from typing import Any
      
      class SoftwareWorker(ABC):
          @abstractmethod
          def start(self, target: str, timeout_seconds: int = 120) -> dict[str, Any]: ...
          @abstractmethod
          def stop(self) -> None: ...
          @abstractmethod
          def collect(self) -> dict[str, Any]: ...
      
      class UnconfiguredWindowsWorker(SoftwareWorker):
          def start(self, target: str, timeout_seconds: int = 120) -> dict[str, Any]:
              return {"status": "unavailable", "error": "Windows VM/Sandbox Worker 未配置"}
          def stop(self) -> None: return None
          def collect(self) -> dict[str, Any]: return {"events": [], "status": "unavailable"}
      from contextlib import asynccontextmanager
      import json
      import os
      from pathlib import Path
      
      from fastapi import BackgroundTasks, FastAPI, HTTPException, Query, UploadFile, File, status
      from fastapi.middleware.cors import CORSMiddleware
      from fastapi.responses import FileResponse
      
      from reports.generator import generate_report
      from ai.analyzer import analyze_artifacts
      from .db import create_task, get_task, init_db, list_tasks, recover_interrupted_tasks, update_task
      from .schemas import TaskCreate, TaskResponse
      from .software_tests import init_software_test_db, router as software_tests_router
      
      
      @asynccontextmanager
      async def lifespan(_: FastAPI):
          init_db()
          init_software_test_db()
          recover_interrupted_tasks()
          yield
      
      
      app = FastAPI(
          title="AI Web Test Lab API",
          version="0.1.0",
          description="Local MVP API for AI-assisted web automation testing.",
          lifespan=lifespan,
      )
      
      app.add_middleware(
          CORSMiddleware,
          allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
          allow_credentials=True,
          allow_methods=["*"],
          allow_headers=["*"],
      )
      
      app.include_router(software_tests_router)
      
      
      @app.get("/health")
      def health_check() -> dict[str, str]:
          return {"status": "ok", "service": "backend"}
      
      
      @app.get("/api/ai/status")
      def get_ai_status() -> dict:
          enabled = os.getenv("AI_ENABLED", "true").lower() in {"true", "1", "yes"}
          return {"enabled": enabled, "configured": enabled and bool(os.getenv("AI_API_KEY")), "model": os.getenv("AI_MODEL", "deepseek-chat")}
      
      
      @app.post(
          "/api/tasks",
          response_model=TaskResponse,
          status_code=status.HTTP_201_CREATED,
      )
      def create_test_task(payload: TaskCreate) -> TaskResponse:
          if payload.test_type != "web":
              raise HTTPException(status_code=400, detail="software 任务请使用文件上传接口")
          task = create_task(str(payload.url), "web")
          return task
      
      
      @app.post("/api/software-tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
      async def create_software_task(file: UploadFile = File(...)) -> TaskResponse:
          filename = Path(file.filename or "").name
          if Path(filename).suffix.lower() not in {".exe", ".msi"}:
              raise HTTPException(status_code=400, detail="仅支持 .exe 或 .msi 文件")
          task = create_task(filename, "software")
          artifacts_dir = Path(__file__).resolve().parents[2] / "reports" / "runs" / str(task["id"])
          artifacts_dir.mkdir(parents=True, exist_ok=True)
          target = artifacts_dir / filename
          size = 0
          with target.open("wb") as output:
              while chunk := await file.read(1024 * 1024):
                  size += len(chunk)
                  if size > 200 * 1024 * 1024:
                      target.unlink(missing_ok=True)
                      raise HTTPException(status_code=413, detail="文件不能超过 200 MB")
                  output.write(chunk)
          updated = update_task(task["id"], status="pending", artifacts_path=str(artifacts_dir))
          return updated or task
      
      
      def execute_task(task_id: int, url: str, test_type: str = "web") -> None:
          try:
              if test_type == "software":
                  from tester.software.software_engine import SoftwareSecurityEngine
                  artifacts_dir = Path(__file__).resolve().parents[2] / "reports" / "runs" / str(task_id)
                  target = artifacts_dir / Path(url).name
                  result = SoftwareSecurityEngine(str(target), artifacts_dir).run()
                  errors = [{"index": i + 1, "type": finding["category"], "message": finding["description"], "url": url} for i, finding in enumerate(result["findings"])]
                  (artifacts_dir / "errors.json").write_text(json.dumps(errors, ensure_ascii=False, indent=2), encoding="utf-8")
                  (artifacts_dir / "steps.json").write_text("[]", encoding="utf-8")
                  analyze_artifacts(url, artifacts_dir)
                  artifact_dir = artifacts_dir
                  error_count = len(errors)
              else:
                  from tester.runner import run_test
                  result = run_test(url=url, task_id=task_id, output_root=Path(__file__).resolve().parents[2] / "reports" / "runs")
                  analyze_artifacts(url, result.artifacts_dir)
                  artifact_dir = result.artifacts_dir
                  error_count = len(result.errors)
              report_path = generate_report(
                  task_id=task_id,
                  url=url,
                  artifacts_dir=artifact_dir,
              )
              update_task(
                  task_id,
                  status="completed",
                  artifacts_path=str(artifact_dir),
                  errors_path=str(artifact_dir / "errors.json"),
                  error_count=error_count,
                  report_path=str(report_path),
              )
          except Exception as exc:
              artifacts_dir = Path(__file__).resolve().parents[2] / "reports" / "runs" / str(
                  task_id
              )
              errors_path = artifacts_dir / "errors.json"
              error_count = 0
              if errors_path.exists():
                  try:
                      error_count = len(
                          json.loads(errors_path.read_text(encoding="utf-8"))
                      )
                  except (OSError, json.JSONDecodeError):
                      pass
              report_path = None
              if artifacts_dir.exists():
                  try:
                      analyze_artifacts(url, artifacts_dir)
                      report_path = generate_report(
                          task_id=task_id,
                          url=url,
                          artifacts_dir=artifacts_dir,
                          status="failed",
                      )
                  except Exception:
                      pass
              update_task(
                  task_id,
                  status="failed",
                  error_message=str(exc),
                  artifacts_path=str(artifacts_dir) if artifacts_dir.exists() else None,
                  errors_path=str(errors_path) if errors_path.exists() else None,
                  error_count=error_count,
                  report_path=str(report_path) if report_path else None,
              )
      
      
      @app.post(
          "/api/tasks/{task_id}/run",
          response_model=TaskResponse,
      )
      def run_test_task(task_id: int, background_tasks: BackgroundTasks) -> TaskResponse:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          if task["status"] == "running":
              raise HTTPException(
                  status_code=status.HTTP_409_CONFLICT,
                  detail="Test task is already running",
              )
          updated_task = update_task(
              task_id,
              status="running",
              error_message=None,
              artifacts_path=None,
              report_path=None,
              errors_path=None,
              error_count=0,
          )
          if updated_task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          background_tasks.add_task(execute_task, task_id, task["url"], task.get("test_type", "web"))
          return updated_task
      
      
      @app.get("/api/tasks", response_model=list[TaskResponse])
      def get_test_tasks(
          limit: int = Query(default=20, ge=1, le=100),
      ) -> list[TaskResponse]:
          return list_tasks(limit)
      
      
      @app.get("/api/tasks/{task_id}", response_model=TaskResponse)
      def get_test_task(task_id: int) -> TaskResponse:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          return task
      
      
      @app.get("/api/tasks/{task_id}/report")
      def get_test_report(task_id: int) -> FileResponse:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          report_path = task.get("report_path")
          if not report_path or not Path(report_path).is_file():
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test report is not available",
              )
          return FileResponse(
              report_path,
              media_type="text/html",
          )
      
      
      @app.get("/api/tasks/{task_id}/results")
      def get_test_results(task_id: int) -> dict:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(status_code=404, detail="Test task not found")
          result = {"task": task, "steps": [], "errors": [], "analysis": None}
          if task.get("artifacts_path"):
              for name in ("steps", "errors", "analysis"):
                  try:
                      value = json.loads(
                          (Path(task["artifacts_path"]) / f"{name}.json").read_text(encoding="utf-8")
                      )
                      if name == "analysis":
                          result[name] = value if isinstance(value, dict) else None
                      else:
                          result[name] = value if isinstance(value, list) else []
                  except (OSError, json.JSONDecodeError):
                      pass
              if task.get("test_type") == "software":
                  try:
                      result["software"] = json.loads((Path(task["artifacts_path"]) / "software_results.json").read_text(encoding="utf-8"))
                  except (OSError, json.JSONDecodeError):
                      result["software"] = None
          return result
      
      
      @app.get("/api/tasks/{task_id}/artifacts/{artifact_name:path}")
      def get_test_artifact(task_id: int, artifact_name: str) -> FileResponse:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          artifacts_path = task.get("artifacts_path")
          if not artifacts_path:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test artifacts are not available",
              )
      
          artifacts_dir = Path(artifacts_path).resolve()
          requested_path = (artifacts_dir / artifact_name).resolve()
          if artifacts_dir not in requested_path.parents or not requested_path.is_file():
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test artifact not found",
              )
          return FileResponse(requested_path)
      from __future__ import annotations
      
      import hashlib
      import json
      import os
      import sqlite3
      from datetime import datetime, timedelta, timezone
      from pathlib import Path
      from typing import Any, Literal
      
      from fastapi import APIRouter, BackgroundTasks, Depends, File, Form, Header, HTTPException, UploadFile, status
      from fastapi.responses import FileResponse
      from pydantic import BaseModel, Field
      
      from .db import get_connection, utc_now
      
      
      PROJECT_ROOT = Path(__file__).resolve().parents[2]
      SOFTWARE_TEST_ROOT = PROJECT_ROOT / "reports" / "software-tests"
      MAX_EXE_SIZE = 200 * 1024 * 1024
      LEASE_SECONDS = 120
      
      router = APIRouter(prefix="/api", tags=["software-tests"])
      
      
      class WorkerIdentity(BaseModel):
          worker_id: str = Field(min_length=1, max_length=128)
      
      
      class WorkerEvent(BaseModel):
          event_type: Literal["log", "state", "action"]
          message: str | None = Field(default=None, max_length=4000)
          payload: dict[str, Any] = Field(default_factory=dict)
      
      
      class WorkerCompletion(BaseModel):
          status: Literal["completed", "failed"]
          result: dict[str, Any] = Field(default_factory=dict)
          error_message: str | None = Field(default=None, max_length=4000)
      
      
      def init_software_test_db() -> None:
          with get_connection() as connection:
              connection.executescript(
                  """
                  CREATE TABLE IF NOT EXISTS software_test_jobs (
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      filename TEXT NOT NULL,
                      exe_path TEXT NOT NULL,
                      sha256 TEXT NOT NULL,
                      file_size INTEGER NOT NULL,
                      max_actions INTEGER NOT NULL,
                      timeout_seconds INTEGER NOT NULL,
                      status TEXT NOT NULL DEFAULT 'queued',
                      worker_id TEXT,
                      lease_expires_at TEXT,
                      result_json TEXT,
                      analysis_json TEXT,
                      analysis_status TEXT NOT NULL DEFAULT 'pending',
                      analysis_error TEXT,
                      error_message TEXT,
                      created_at TEXT NOT NULL,
                      updated_at TEXT NOT NULL,
                      started_at TEXT,
                      completed_at TEXT
                  );
                  CREATE TABLE IF NOT EXISTS software_test_events (
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      task_id INTEGER NOT NULL,
                      event_type TEXT NOT NULL,
                      message TEXT,
                      payload_json TEXT NOT NULL DEFAULT '{}',
                      created_at TEXT NOT NULL,
                      FOREIGN KEY(task_id) REFERENCES software_test_jobs(id)
                  );
                  CREATE INDEX IF NOT EXISTS idx_software_test_jobs_status
                  ON software_test_jobs(status, created_at);
                  CREATE INDEX IF NOT EXISTS idx_software_test_events_task
                  ON software_test_events(task_id, id);
                  """
              )
              columns = {row["name"] for row in connection.execute("PRAGMA table_info(software_test_jobs)").fetchall()}
              if "analysis_json" not in columns:
                  connection.execute("ALTER TABLE software_test_jobs ADD COLUMN analysis_json TEXT")
              if "analysis_status" not in columns:
                  connection.execute("ALTER TABLE software_test_jobs ADD COLUMN analysis_status TEXT NOT NULL DEFAULT 'pending'")
              if "analysis_error" not in columns:
                  connection.execute("ALTER TABLE software_test_jobs ADD COLUMN analysis_error TEXT")
      
      
      def require_worker_token(x_worker_token: str | None = Header(default=None)) -> None:
          expected = os.getenv("SOFTWARE_WORKER_TOKEN")
          if expected and x_worker_token != expected:
              raise HTTPException(status_code=401, detail="Invalid worker token")
      
      
      def _task_dir(task_id: int) -> Path:
          return SOFTWARE_TEST_ROOT / str(task_id)
      
      
      def _serialize(row: sqlite3.Row | None, include_events: bool = False) -> dict[str, Any] | None:
          if row is None:
              return None
          task = dict(row)
          task.pop("exe_path", None)
          task["task_id"] = task["id"]
          task["result"] = json.loads(task.pop("result_json") or "null")
          task["analysis"] = json.loads(task.pop("analysis_json") or "null")
          task["download_url"] = f"/api/software-worker/tasks/{task['id']}/exe"
          task["artifact_base_url"] = f"/api/software-tests/{task['id']}/artifacts/"
          if include_events:
              with get_connection() as connection:
                  events = connection.execute(
                      "SELECT id, event_type, message, payload_json, created_at FROM software_test_events WHERE task_id = ? ORDER BY id",
                      (task["id"],),
                  ).fetchall()
              task["events"] = [
                  {**dict(event), "payload": json.loads(event["payload_json"] or "{}")}
                  for event in events
              ]
              for event in task["events"]:
                  event.pop("payload_json", None)
          return task
      
      
      def _get_job(task_id: int) -> sqlite3.Row | None:
          with get_connection() as connection:
              return connection.execute("SELECT * FROM software_test_jobs WHERE id = ?", (task_id,)).fetchone()
      
      
      def _run_static_analysis(task_id: int, exe_path: str) -> None:
          from tester.software.software_engine import SoftwareSecurityEngine
      
          with get_connection() as connection:
              connection.execute(
                  "UPDATE software_test_jobs SET analysis_status = 'running', updated_at = ? WHERE id = ?",
                  (utc_now(), task_id),
              )
          try:
              analysis_dir = _task_dir(task_id) / "analysis"
              result = SoftwareSecurityEngine(exe_path, analysis_dir).run()
              with get_connection() as connection:
                  connection.execute(
                      "UPDATE software_test_jobs SET analysis_status = 'completed', analysis_json = ?, analysis_error = NULL, updated_at = ? WHERE id = ?",
                      (json.dumps(result, ensure_ascii=False), utc_now(), task_id),
                  )
          except Exception as error:
              with get_connection() as connection:
                  connection.execute(
                      "UPDATE software_test_jobs SET analysis_status = 'failed', analysis_error = ?, updated_at = ? WHERE id = ?",
                      (str(error)[:4000], utc_now(), task_id),
                  )
          except Exception as exc:
              with get_connection() as connection:
                  connection.execute(
                      "UPDATE software_test_jobs SET analysis_status = 'failed', analysis_error = ?, updated_at = ? WHERE id = ?",
                      (str(exc)[:4000], utc_now(), task_id),
                  )
      
      
      def _owned_job(task_id: int, worker_id: str) -> sqlite3.Row:
          row = _get_job(task_id)
          if row is None:
              raise HTTPException(status_code=404, detail="Software test not found")
          if row["worker_id"] != worker_id or row["status"] not in {"claimed", "running"}:
              raise HTTPException(status_code=409, detail="Task is not owned by this worker")
          lease_expires_at = row["lease_expires_at"]
          if lease_expires_at and datetime.fromisoformat(lease_expires_at) < datetime.now(timezone.utc):
              raise HTTPException(status_code=409, detail="Task lease has expired")
          return row
      
      
      @router.post("/software-tests", status_code=status.HTTP_201_CREATED)
      async def create_software_test(
          background_tasks: BackgroundTasks,
          exe: UploadFile = File(...),
          max_actions: int = Form(default=50, ge=1, le=1000),
          timeout_seconds: int = Form(default=300, ge=10, le=7200),
      ) -> dict[str, Any]:
          filename = Path(exe.filename or "").name
          if Path(filename).suffix.lower() != ".exe":
              raise HTTPException(status_code=400, detail="Only Windows .exe files are supported")
          timestamp = utc_now()
          with get_connection() as connection:
              cursor = connection.execute(
                  """INSERT INTO software_test_jobs
                  (filename, exe_path, sha256, file_size, max_actions, timeout_seconds, status, created_at, updated_at)
                  VALUES (?, '', '', 0, ?, ?, 'queued', ?, ?)""",
                  (filename, max_actions, timeout_seconds, timestamp, timestamp),
              )
              task_id = int(cursor.lastrowid)
          task_dir = _task_dir(task_id)
          task_dir.mkdir(parents=True, exist_ok=True)
          target = task_dir / filename
          digest = hashlib.sha256()
          file_size = 0
          try:
              with target.open("wb") as output:
                  while chunk := await exe.read(1024 * 1024):
                      file_size += len(chunk)
                      if file_size > MAX_EXE_SIZE:
                          raise HTTPException(status_code=413, detail="EXE cannot exceed 200 MB")
                      digest.update(chunk)
                      output.write(chunk)
          except Exception:
              target.unlink(missing_ok=True)
              with get_connection() as connection:
                  connection.execute("DELETE FROM software_test_jobs WHERE id = ?", (task_id,))
              raise
          with get_connection() as connection:
              connection.execute(
                  "UPDATE software_test_jobs SET exe_path = ?, sha256 = ?, file_size = ?, updated_at = ? WHERE id = ?",
                  (str(target), digest.hexdigest(), file_size, utc_now(), task_id),
              )
          background_tasks.add_task(_run_static_analysis, task_id, str(target))
          return _serialize(_get_job(task_id)) or {}
      
      
      @router.get("/software-tests/{task_id}")
      def get_software_test(task_id: int) -> dict[str, Any]:
          task = _serialize(_get_job(task_id), include_events=True)
          if task is None:
              raise HTTPException(status_code=404, detail="Software test not found")
          return task
      
      
      @router.get("/software-tests")
      def list_software_tests(limit: int = 20) -> list[dict[str, Any]]:
          limit = max(1, min(limit, 100))
          with get_connection() as connection:
              rows = connection.execute(
                  "SELECT * FROM software_test_jobs ORDER BY created_at DESC LIMIT ?",
                  (limit,),
              ).fetchall()
          return [_serialize(row) or {} for row in rows]
      
      
      @router.get("/software-tests/{task_id}/artifacts/{artifact_name:path}")
      def get_software_test_artifact(task_id: int, artifact_name: str) -> FileResponse:
          if _get_job(task_id) is None:
              raise HTTPException(status_code=404, detail="Software test not found")
          artifact_root = (_task_dir(task_id) / "artifacts").resolve()
          requested = (artifact_root / artifact_name).resolve()
          if artifact_root not in requested.parents or not requested.is_file():
              raise HTTPException(status_code=404, detail="Artifact not found")
          return FileResponse(requested)
      
      
      @router.post("/software-worker/tasks/claim", dependencies=[Depends(require_worker_token)])
      def claim_software_test(identity: WorkerIdentity) -> dict[str, Any] | None:
          now = datetime.now(timezone.utc)
          lease = (now + timedelta(seconds=LEASE_SECONDS)).isoformat()
          with get_connection() as connection:
              connection.execute("BEGIN IMMEDIATE")
              row = connection.execute(
                  """SELECT * FROM software_test_jobs
                  WHERE status = 'queued' OR (status IN ('claimed', 'running') AND lease_expires_at < ?)
                  ORDER BY created_at LIMIT 1""",
                  (now.isoformat(),),
              ).fetchone()
              if row is None:
                  return None
              connection.execute(
                  """UPDATE software_test_jobs SET status = 'claimed', worker_id = ?, lease_expires_at = ?,
                  started_at = COALESCE(started_at, ?), updated_at = ? WHERE id = ?""",
                  (identity.worker_id, lease, now.isoformat(), now.isoformat(), row["id"]),
              )
              claimed = connection.execute("SELECT * FROM software_test_jobs WHERE id = ?", (row["id"],)).fetchone()
          return _serialize(claimed)
      
      
      @router.get("/software-worker/tasks/{task_id}/exe", dependencies=[Depends(require_worker_token)])
      def download_software_test_exe(task_id: int, worker_id: str) -> FileResponse:
          row = _owned_job(task_id, worker_id)
          path = Path(row["exe_path"])
          if not path.is_file():
              raise HTTPException(status_code=404, detail="EXE not found")
          return FileResponse(path, filename=row["filename"], media_type="application/vnd.microsoft.portable-executable")
      
      
      @router.post("/software-worker/tasks/{task_id}/heartbeat", dependencies=[Depends(require_worker_token)])
      def heartbeat_software_test(task_id: int, identity: WorkerIdentity) -> dict[str, Any]:
          _owned_job(task_id, identity.worker_id)
          now = datetime.now(timezone.utc)
          lease = (now + timedelta(seconds=LEASE_SECONDS)).isoformat()
          with get_connection() as connection:
              connection.execute(
                  "UPDATE software_test_jobs SET status = 'running', lease_expires_at = ?, updated_at = ? WHERE id = ?",
                  (lease, now.isoformat(), task_id),
              )
          return {"task_id": task_id, "status": "running", "lease_expires_at": lease}
      
      
      @router.post("/software-worker/tasks/{task_id}/events", dependencies=[Depends(require_worker_token)])
      def add_software_test_event(task_id: int, worker_id: str, event: WorkerEvent) -> dict[str, int]:
          _owned_job(task_id, worker_id)
          with get_connection() as connection:
              cursor = connection.execute(
                  "INSERT INTO software_test_events (task_id, event_type, message, payload_json, created_at) VALUES (?, ?, ?, ?, ?)",
                  (task_id, event.event_type, event.message, json.dumps(event.payload, ensure_ascii=False), utc_now()),
              )
          return {"event_id": int(cursor.lastrowid)}
      
      
      @router.post("/software-worker/tasks/{task_id}/artifacts", dependencies=[Depends(require_worker_token)])
      async def upload_software_test_artifact(
          task_id: int,
          worker_id: str = Form(...),
          artifact: UploadFile = File(...),
      ) -> dict[str, str]:
          _owned_job(task_id, worker_id)
          filename = Path(artifact.filename or "artifact.bin").name
          artifact_dir = _task_dir(task_id) / "artifacts"
          artifact_dir.mkdir(parents=True, exist_ok=True)
          target = artifact_dir / filename
          with target.open("wb") as output:
              while chunk := await artifact.read(1024 * 1024):
                  output.write(chunk)
          return {"name": filename, "url": f"/api/software-tests/{task_id}/artifacts/{filename}"}
      
      
      @router.post("/software-worker/tasks/{task_id}/complete", dependencies=[Depends(require_worker_token)])
      def complete_software_test(task_id: int, worker_id: str, completion: WorkerCompletion) -> dict[str, Any]:
          _owned_job(task_id, worker_id)
          now = utc_now()
          with get_connection() as connection:
              connection.execute(
                  """UPDATE software_test_jobs SET status = ?, result_json = ?, error_message = ?,
                  lease_expires_at = NULL, completed_at = ?, updated_at = ? WHERE id = ?""",
                  (completion.status, json.dumps(completion.result, ensure_ascii=False), completion.error_message, now, now, task_id),
              )
          return _serialize(_get_job(task_id)) or {}

## Assistant

关键差异已显现：当前项目以 Web/Windows EXE 安全检测为中心，而参照项目是直接驱动 Android 设备的状态化测试平台。最后我会核对其探索、性质、报告与当前任务/Worker 机制的接口细节。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\actions.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\state.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\algorithms.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\properties.py; Get-Content -Encoding utf8 android-testing-platform\\source_code\\platform_code\\reports.py; Get-Content -Encoding utf8 backend\\app\\db.py; Get-Content -Encoding utf8 frontend\\app\\page.tsx; Get-Content -Encoding utf8 windows_worker\\worker.py"
    status: Completed · exit 0
      from __future__ import annotations
      
      from dataclasses import asdict, dataclass
      import random
      from typing import Any
      
      from .state import UiNode, iter_leaf_nodes, iter_nodes
      
      
      @dataclass(frozen=True)
      class Action:
          kind: str
          selector: dict[str, Any] | None = None
          bounds: tuple[int, int, int, int] | None = None
          coordinates: tuple[int, int] | None = None
          text: str | None = None
          system: bool = False
      
          def to_dict(self) -> dict[str, Any]:
              return asdict(self)
      
      
      def center(bounds: tuple[int, int, int, int]) -> tuple[int, int]:
          left, top, right, bottom = bounds
          return (left + right) // 2, (top + bottom) // 2
      
      
      def selector_for(node: UiNode) -> dict[str, Any]:
          selector: dict[str, Any] = {"className": node.class_name}
          if node.package:
              selector["packageName"] = node.package
          if node.resource_id:
              selector["resourceId"] = node.resource_id
          if node.description:
              selector["description"] = node.description
          if node.text:
              selector["text"] = node.text
          return selector
      
      
      def candidates(root: UiNode, target_package: str | None = None) -> list[Action]:
          actions: list[Action] = []
          seen: set[tuple[str, tuple[int, int, int, int] | None, tuple[tuple[str, Any], ...]]] = set()
          ordered_nodes = list(iter_leaf_nodes(root)) + [node for node in iter_nodes(root) if not node.is_leaf]
          for node in ordered_nodes:
              for action in _node_actions(node, target_package):
                  key = (action.kind, action.bounds, tuple(sorted((action.selector or {}).items())))
                  if key not in seen:
                      seen.add(key)
                      actions.append(action)
          if target_package and not actions:
              return []
          actions.extend(
              [
                  Action("swipe", coordinates=(500, 1500)),
                  Action("swipe", coordinates=(500, 400)),
                  Action("back"),
              ]
          )
          return actions
      
      
      def _node_actions(node: UiNode, target_package: str | None) -> list[Action]:
          if not node.bounds:
              return []
          if target_package and node.package != target_package:
              return []
          if _is_noise_node(node):
              return []
      
          node_actions = [Action("click", selector_for(node), node.bounds, center(node.bounds))]
          if node.is_leaf or node.long_clickable:
              node_actions.append(Action("long_click", selector_for(node), node.bounds, center(node.bounds)))
          if node.editable:
              node_actions.append(Action("input", selector_for(node), node.bounds, center(node.bounds), "codex-test"))
          return node_actions
      
      
      def _is_noise_leaf(node: UiNode) -> bool:
          return _is_noise_node(node)
      
      
      def _is_noise_node(node: UiNode) -> bool:
          class_name = node.class_name.lower()
          resource_id = node.resource_id.lower()
          if "statusbar" in class_name or "navigationbar" in class_name:
              return True
          if "status_bar" in resource_id or "navigation_bar" in resource_id:
              return True
          if not node.text and not node.description and not node.resource_id and not node.editable:
              return True
          return False
      
      
      def weighted_choice(actions: list[Action], weights: dict[str, float], rng: random.Random) -> Action:
          if not actions:
              raise ValueError("no actions")
          values = [max(0.0, float(weights.get(action.kind, 1.0))) for action in actions]
          if sum(values) <= 0:
              return rng.choice(actions)
          return rng.choices(actions, weights=values, k=1)[0]
      from __future__ import annotations
      
      import hashlib
      import re
      import xml.etree.ElementTree as ET
      from dataclasses import dataclass
      from pathlib import Path
      from typing import Iterable
      
      
      DYNAMIC_PATTERNS = [
          (re.compile(r"https?://\S+"), "<url>"),
          (re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F-]{27,}\b"), "<uuid>"),
          (re.compile(r"\b\d{1,2}:\d{2}(:\d{2})?\b"), "<time>"),
          (re.compile(r"\b\d+\b"), "<num>"),
      ]
      
      
      @dataclass(frozen=True)
      class UiNode:
          package: str
          class_name: str
          resource_id: str
          description: str
          text: str
          bounds: tuple[int, int, int, int] | None
          clickable: bool
          long_clickable: bool
          scrollable: bool
          editable: bool
          children: tuple["UiNode", ...]
      
          @property
          def is_leaf(self) -> bool:
              return not self.children
      
      
      def parse_bounds(raw: str | None) -> tuple[int, int, int, int] | None:
          if not raw:
              return None
          nums = [int(x) for x in re.findall(r"\d+", raw)]
          if len(nums) != 4:
              return None
          return nums[0], nums[1], nums[2], nums[3]
      
      
      def clean_text(value: str | None) -> str:
          text = re.sub(r"\s+", " ", value or "").strip()
          for pattern, replacement in DYNAMIC_PATTERNS:
              text = pattern.sub(replacement, text)
          return text
      
      
      def parse_ui_xml(xml_text: str) -> UiNode:
          if not xml_text:
              raise ValueError("UI hierarchy XML is empty")
          root = ET.fromstring(xml_text)
          if root.tag == "hierarchy":
              return UiNode(
                  package="",
                  class_name="hierarchy",
                  resource_id="",
                  description="",
                  text="",
                  bounds=None,
                  clickable=False,
                  long_clickable=False,
                  scrollable=False,
                  editable=False,
                  children=tuple(_parse_node(child) for child in root if child.attrib.get("visible-to-user", "true") != "false"),
              )
          return _parse_node(root)
      
      
      def _parse_node(elem: ET.Element) -> UiNode:
          children = tuple(_parse_node(child) for child in elem if child.attrib.get("visible-to-user", "true") != "false")
          return UiNode(
              package=elem.attrib.get("package", ""),
              class_name=elem.attrib.get("class", ""),
              resource_id=_short_resource(elem.attrib.get("resource-id", "")),
              description=clean_text(elem.attrib.get("content-desc")),
              text=clean_text(elem.attrib.get("text")),
              bounds=parse_bounds(elem.attrib.get("bounds")),
              clickable=elem.attrib.get("clickable") == "true",
              long_clickable=elem.attrib.get("long-clickable") == "true",
              scrollable=elem.attrib.get("scrollable") == "true",
              editable=elem.attrib.get("class", "").endswith("EditText") or elem.attrib.get("password") == "true",
              children=children,
          )
      
      
      def _short_resource(resource_id: str) -> str:
          if not resource_id:
              return ""
          return resource_id.split("/", 1)[-1]
      
      
      def normalized_repr(node: UiNode) -> str:
          return _repr_node(_collapse_repeated_siblings(node))
      
      
      def state_hash(xml_text: str) -> str:
          return hashlib.sha256(normalized_repr(parse_ui_xml(xml_text)).encode("utf-8")).hexdigest()[:16]
      
      
      def _repr_node(node: UiNode) -> str:
          attrs = [
              node.class_name,
              node.resource_id,
              node.description,
              node.text,
              f"c={int(node.clickable)}",
              f"l={int(node.long_clickable)}",
              f"s={int(node.scrollable)}",
              f"e={int(node.editable)}",
          ]
          children = ",".join(_repr_node(child) for child in node.children)
          return f"({ '|'.join(attrs) }[{children}])"
      
      
      def _collapse_repeated_siblings(node: UiNode) -> UiNode:
          seen: set[str] = set()
          children: list[UiNode] = []
          for child in node.children:
              collapsed = _collapse_repeated_siblings(child)
              signature = _repr_node(collapsed)
              if signature not in seen:
                  seen.add(signature)
                  children.append(collapsed)
          return UiNode(
              node.package,
              node.class_name,
              node.resource_id,
              node.description,
              node.text,
              node.bounds,
              node.clickable,
              node.long_clickable,
              node.scrollable,
              node.editable,
              tuple(children),
          )
      
      
      def iter_leaf_nodes(node: UiNode) -> Iterable[UiNode]:
          if node.is_leaf:
              yield node
          for child in node.children:
              yield from iter_leaf_nodes(child)
      
      
      def iter_nodes(node: UiNode) -> Iterable[UiNode]:
          yield node
          for child in node.children:
              yield from iter_nodes(child)
      
      
      def contains_package(node: UiNode, package_name: str) -> bool:
          return any(child.package == package_name for child in iter_nodes(node))
      from __future__ import annotations
      
      import importlib.util
      import random
      from collections import deque
      from dataclasses import dataclass, field
      from pathlib import Path
      
      from .actions import Action
      from .config import PLUGIN_ALGORITHM_DIR
      
      
      @dataclass
      class StateGraph:
          edges: dict[str, list[tuple[Action, str]]] = field(default_factory=dict)
          visits: dict[str, int] = field(default_factory=dict)
          global_action_counts: dict[tuple, int] = field(default_factory=dict)
          global_target_counts: dict[tuple, int] = field(default_factory=dict)
      
          def mark_visit(self, state: str) -> None:
              self.visits[state] = self.visits.get(state, 0) + 1
      
          def add_edge(self, source: str, action: Action, target: str) -> None:
              self.edges.setdefault(source, []).append((action, target))
              action_key = _action_key(action)
              target_key = _target_key(action)
              self.global_action_counts[action_key] = self.global_action_counts.get(action_key, 0) + 1
              self.global_target_counts[target_key] = self.global_target_counts.get(target_key, 0) + 1
      
      
      class AlgorithmContext:
          def __init__(self, rng: random.Random, graph: StateGraph) -> None:
              self.rng = rng
              self.graph = graph
      
      
      class Explorer:
          name = "base"
      
          def choose(self, state_hash: str, actions: list[Action], ctx: AlgorithmContext) -> Action:
              raise NotImplementedError
      
      
      class RandomExplorer(Explorer):
          name = "random"
      
          def choose(self, state_hash: str, actions: list[Action], ctx: AlgorithmContext) -> Action:
              return ctx.rng.choice(actions)
      
      
      class DFSExplorer(Explorer):
          name = "dfs"
      
          def choose(self, state_hash: str, actions: list[Action], ctx: AlgorithmContext) -> Action:
              return min(_primary_actions(actions), key=lambda action: _coverage_key(ctx.graph, state_hash, action))
      
      
      class BFSExplorer(Explorer):
          name = "bfs"
      
          def __init__(self) -> None:
              self.queue: deque[tuple[str, Action]] = deque()
      
          def choose(self, state_hash: str, actions: list[Action], ctx: AlgorithmContext) -> Action:
              primary_actions = _primary_actions(actions)
              while self.queue:
                  queued_state, action = self.queue.popleft()
                  if queued_state == state_hash and action in primary_actions:
                      return action
              self.queue.extend((state_hash, action) for action in sorted(primary_actions, key=lambda action: _coverage_key(ctx.graph, state_hash, action)))
              return self.queue.popleft()[1]
      
      
      def _action_seen(graph: StateGraph, state_hash: str, action: Action) -> int:
          return sum(1 for known, _ in graph.edges.get(state_hash, []) if known == action)
      
      
      def _target_seen(graph: StateGraph, state_hash: str, action: Action) -> int:
          target = _target_key(action)
          return sum(1 for known, _ in graph.edges.get(state_hash, []) if _target_key(known) == target)
      
      
      def _navigation_penalty(action: Action) -> int:
          if action.kind in {"click", "long_click", "input"}:
              return 0
          if action.kind == "swipe":
              return 1
          if action.kind == "back":
              return 2
          return 3
      
      
      def _primary_actions(actions: list[Action]) -> list[Action]:
          ui_actions = [action for action in actions if action.kind in {"click", "long_click", "input"}]
          return ui_actions or actions
      
      
      def _coverage_key(graph: StateGraph, state_hash: str, action: Action) -> tuple[int, ...]:
          return (
              graph.global_target_counts.get(_target_key(action), 0),
              graph.global_action_counts.get(_action_key(action), 0),
              _target_seen(graph, state_hash, action),
              _action_seen(graph, state_hash, action),
              _navigation_penalty(action),
              _kind_penalty(action),
              _semantic_penalty(action),
          )
      
      
      def _action_key(action: Action) -> tuple:
          return (action.kind, _target_key(action))
      
      
      def _target_key(action: Action) -> tuple:
          selector = action.selector or {}
          return (
              selector.get("packageName"),
              selector.get("resourceId"),
              selector.get("description"),
              selector.get("text"),
              selector.get("className"),
              tuple(action.bounds or ()),
              tuple(action.coordinates or ()),
          )
      
      
      def _kind_penalty(action: Action) -> int:
          if action.kind == "click":
              return 0
          if action.kind == "input":
              return 1
          if action.kind == "long_click":
              return 2
          return 3
      
      
      def _semantic_penalty(action: Action) -> int:
          selector = action.selector or {}
          if selector.get("description") or selector.get("text"):
              return 0
          if selector.get("resourceId"):
              return 1
          return 2
      
      
      def load_algorithms() -> dict[str, Explorer]:
          algorithms: dict[str, Explorer] = {
              "random": RandomExplorer(),
              "dfs": DFSExplorer(),
              "bfs": BFSExplorer(),
          }
          PLUGIN_ALGORITHM_DIR.mkdir(parents=True, exist_ok=True)
          for path in PLUGIN_ALGORITHM_DIR.glob("*.py"):
              module = _load_module(path)
              for value in vars(module).values():
                  if isinstance(value, type) and issubclass(value, Explorer) and value is not Explorer:
                      instance = value()
                      algorithms[instance.name] = instance
          return algorithms
      
      
      def _load_module(path: Path):
          spec = importlib.util.spec_from_file_location(path.stem, path)
          if spec is None or spec.loader is None:
              raise RuntimeError(f"Cannot load algorithm plugin: {path}")
          module = importlib.util.module_from_spec(spec)
          spec.loader.exec_module(module)
          return module
      from __future__ import annotations
      
      import importlib.util
      import inspect
      from dataclasses import dataclass
      from pathlib import Path
      from typing import Callable
      from xml.etree import ElementTree as ET
      
      from .actions import Action
      
      from .config import PLUGIN_PROPERTY_DIR
      
      
      class PreconditionFailed(AssertionError):
          pass
      
      
      class InconclusiveProperty(Exception):
          pass
      
      
      class PreconditionSatisfied(Exception):
          pass
      
      
      @dataclass
      class PropertyResult:
          name: str
          status: str
          assertion: str | None = None
          detail: str | None = None
      
      
      class PropertyContext:
          def __init__(
              self,
              device,
              recorder,
              property_name: str,
              auto_allow_permissions: bool = False,
              state: dict | None = None,
          ) -> None:
              self.d = device.d
              self.device = device
              self.recorder = recorder
              self.property_name = property_name
              self.auto_allow_permissions = auto_allow_permissions
              self.state = state if state is not None else {}
              self._action_seen = False
              self._final_seen = False
      
          def require_exists(self, **selector) -> None:
              if not self.d(**selector).exists:
                  if self._action_seen:
                      raise InconclusiveProperty(f"require_exists failed: {selector}")
                  raise PreconditionFailed(f"precondition failed: {selector}")
      
          def require_count(self, expected: int, **selector) -> None:
              count = self.count(**selector)
              if count != expected:
                  if self._action_seen:
                      raise InconclusiveProperty(f"require_count failed: {selector}, expected {expected}, got {count}")
                  raise PreconditionFailed(f"precondition failed: {selector}, expected {expected}, got {count}")
      
          def require_not_exists(self, **selector) -> None:
              if self.count(**selector) > 0:
                  if self._action_seen:
                      raise InconclusiveProperty(f"require_not_exists failed: {selector}")
                  raise PreconditionFailed(f"precondition failed, object exists: {selector}")
      
          def count(self, **selector) -> int:
              return _selector_count_from_xml(self.device.dump_xml(), selector)
      
          def texts(self, **selector) -> list[str]:
              return _selector_texts_from_xml(self.device.dump_xml(), selector)
      
          def tap(self, **selector) -> None:
              self._action_seen = True
              obj = self.d(**selector)
              if not obj.exists:
                  raise InconclusiveProperty(f"action target missing before tap: {selector}")
              info = obj.info
              bounds = _bounds_from_info(info)
              coordinates = _center(bounds) if bounds else None
              action = Action("click", selector, bounds, coordinates)
              self.device.perform(action)
              self.recorder(action, "property")
              self._auto_allow_permission_popups()
      
          def long_click(self, **selector) -> None:
              self._action_seen = True
              obj = self.d(**selector)
              if not obj.exists:
                  raise InconclusiveProperty(f"action target missing before long_click: {selector}")
              info = obj.info
              bounds = _bounds_from_info(info)
              coordinates = _center(bounds) if bounds else None
              action = Action("long_click", selector, bounds, coordinates)
              self.device.perform(action)
              self.recorder(action, "property")
              self._auto_allow_permission_popups()
      
          def set_text(self, text: str, **selector) -> None:
              self._action_seen = True
              obj = self.d(**selector)
              if not obj.exists:
                  raise InconclusiveProperty(f"action target missing before set_text: {selector}")
              info = obj.info
              bounds = _bounds_from_info(info)
              coordinates = _center(bounds) if bounds else None
              action = Action("input", selector, bounds, coordinates, text)
              self.device.perform(action)
              self.recorder(action, "property")
              self._auto_allow_permission_popups()
      
          def press_back(self) -> None:
              self._action_seen = True
              action = Action("back")
              self.device.perform(action)
              self.recorder(action, "property")
              self._auto_allow_permission_popups()
      
          def _auto_allow_permission_popups(self) -> None:
              if not self.auto_allow_permissions:
                  return
              for action in self.device.auto_allow_permissions():
                  self.recorder(action, "system")
      
          def final_assert_exists(self, **selector) -> None:
              self._final_seen = True
              assert self.d(**selector).exists, f"final_assert_exists failed: {selector}"
      
          def final_assert_not_exists(self, **selector) -> None:
              self._final_seen = True
              assert not self.d(**selector).exists, f"final_assert_not_exists failed: {selector}"
      
          def final_assert_count(self, expected: int, **selector) -> None:
              self._final_seen = True
              count = self.count(**selector)
              assert count == expected, f"final_assert_count failed: {selector}, expected {expected}, got {count}"
      
      
      class PreconditionProbeContext(PropertyContext):
          def __init__(self, device, property_name: str, state: dict | None = None) -> None:
              super().__init__(device, lambda action, kind="property": None, property_name, state=state)
      
          def tap(self, **selector) -> None:
              raise PreconditionSatisfied()
      
          def long_click(self, **selector) -> None:
              raise PreconditionSatisfied()
      
          def set_text(self, text: str, **selector) -> None:
              raise PreconditionSatisfied()
      
          def press_back(self) -> None:
              raise PreconditionSatisfied()
      
          def final_assert_exists(self, **selector) -> None:
              raise PreconditionSatisfied()
      
          def final_assert_not_exists(self, **selector) -> None:
              raise PreconditionSatisfied()
      
          def final_assert_count(self, expected: int, **selector) -> None:
              raise PreconditionSatisfied()
      
      
      def property_precondition_satisfied(fn: Callable[[PropertyContext], None], device, name: str, state: dict | None = None) -> tuple[bool, str]:
          validate_property(fn)
          ctx = PreconditionProbeContext(device, name, state=state)
          try:
              fn(ctx)
              return True, "前置条件满足：性质函数在探测模式下未执行任何动作"
          except PreconditionSatisfied:
              return True, "前置条件满足：探测到性质即将执行事件序列"
          except PreconditionFailed as exc:
              return False, f"前置条件不满足：{exc}"
          except InconclusiveProperty as exc:
              return False, f"前置探测不确定：{exc}"
          except AssertionError as exc:
              return False, f"前置探测断言失败：{exc}"
          except Exception as exc:
              return False, f"前置探测异常：{exc}"
      
      
      def load_properties() -> dict[str, Callable[[PropertyContext], None]]:
          properties: dict[str, Callable[[PropertyContext], None]] = {}
          PLUGIN_PROPERTY_DIR.mkdir(parents=True, exist_ok=True)
          for path in PLUGIN_PROPERTY_DIR.glob("*.py"):
              module = _load_module(path)
              for name, value in vars(module).items():
                  if name.startswith("test_") and callable(value):
                      properties[f"{path.stem}.{name}"] = value
          return properties
      
      
      def validate_property(fn: Callable) -> None:
          sig = inspect.signature(fn)
          if len(sig.parameters) != 1:
              raise ValueError(f"{fn.__name__} must accept exactly one PropertyContext argument")
      
      
      def _load_module(path: Path):
          spec = importlib.util.spec_from_file_location(path.stem, path)
          if spec is None or spec.loader is None:
              raise RuntimeError(f"Cannot load property plugin: {path}")
          module = importlib.util.module_from_spec(spec)
          spec.loader.exec_module(module)
          return module
      
      
      def _bounds_from_info(info: dict) -> tuple[int, int, int, int] | None:
          bounds = info.get("bounds") if isinstance(info, dict) else None
          if not isinstance(bounds, dict):
              return None
          return int(bounds["left"]), int(bounds["top"]), int(bounds["right"]), int(bounds["bottom"])
      
      
      def _center(bounds: tuple[int, int, int, int]) -> tuple[int, int]:
          left, top, right, bottom = bounds
          return (left + right) // 2, (top + bottom) // 2
      
      
      def _object_count(obj) -> int:
          count = getattr(obj, "count", None)
          if isinstance(count, int):
              return count
          if callable(count):
              return int(count())
          try:
              return len(obj)
          except TypeError:
              return 1 if obj.exists else 0
      
      
      def _selector_count_from_xml(xml: str, selector: dict) -> int:
          try:
              root = ET.fromstring(xml)
          except ET.ParseError:
              return _object_count_fallback(selector)
          return sum(1 for node in root.iter("node") if _node_matches_selector(node.attrib, selector))
      
      
      def _selector_texts_from_xml(xml: str, selector: dict) -> list[str]:
          try:
              root = ET.fromstring(xml)
          except ET.ParseError:
              return []
          return [node.attrib.get("text", "") for node in root.iter("node") if _node_matches_selector(node.attrib, selector)]
      
      
      def _object_count_fallback(selector: dict) -> int:
          return 0
      
      
      def _node_matches_selector(attrs: dict, selector: dict) -> bool:
          for key, expected in selector.items():
              if expected is None:
                  continue
              actual = _node_attr(attrs, key)
              if str(actual) != str(expected):
                  return False
          return True
      
      
      def _node_attr(attrs: dict, key: str) -> str:
          if key == "resourceId":
              return attrs.get("resource-id", "")
          if key == "description":
              return attrs.get("content-desc", "")
          if key == "className":
              return attrs.get("class", "")
          if key == "packageName":
              return attrs.get("package", "")
          return attrs.get(key, "")
      from __future__ import annotations
      
      import html
      import json
      import shutil
      from pathlib import Path
      
      from PIL import Image, ImageDraw
      
      
      def render_error_report(error_id: int, title: str, detail: str, events: list[dict], output: Path) -> Path:
          output.parent.mkdir(parents=True, exist_ok=True)
          rows = []
          for index, event in enumerate(events):
              action = _load_action(event)
              screenshot = event.get("screenshot_path") or ""
              image_name = ""
              if screenshot:
                  image_name = _annotated_image(
                      Path(screenshot),
                      action,
                      output.parent,
                      final_error=index == len(events) - 1 and event.get("kind") == "property",
                  )
              label = _action_label(action)
              image_html = f'<img src="{html.escape(image_name)}" alt="事件截图">' if image_name else ""
              rows.append(
                  f"""
                  <section class="event">
                    <h3>事件 {html.escape(str(event.get('event_index', '?')))}：{html.escape(label)}</h3>
                    <pre>{html.escape(json.dumps(action, ensure_ascii=False, indent=2))}</pre>
                    {image_html}
                  </section>
                  """
              )
      
          output.write_text(
              f"""
              <!doctype html>
              <html lang="zh-CN">
              <head>
                <meta charset="utf-8">
                <title>{html.escape(title)}</title>
                <style>
                  body {{ font-family: system-ui, sans-serif; margin: 24px; background: #f7f7f5; color: #202124; }}
                  main {{ max-width: 1080px; margin: auto; }}
                  .error {{ border: 4px solid #d93025; padding: 16px; background: white; border-radius: 8px; }}
                  .event {{ margin: 18px 0; padding: 12px; background: white; border: 1px solid #ddd; border-radius: 8px; }}
                  img {{ max-width: 360px; border: 1px solid #c9cdd2; }}
                  pre {{ white-space: pre-wrap; }}
                  button, input {{ padding: 8px 12px; }}
                </style>
              </head>
              <body>
                <main>
                  <div class="error">
                    <h1>{html.escape(title)}</h1>
                    <pre>{html.escape(detail)}</pre>
                    <form method="post" action="/errors/{error_id}/false-positive">
                      <input name="name" placeholder="误报规则名称">
                      <label><input type="checkbox" name="match_fingerprint" checked> 匹配错误指纹</label>
                      <label><input type="checkbox" name="match_error_type" checked> 匹配错误类型</label>
                      <button type="submit">标记为误报</button>
                    </form>
                    <form method="post" action="/errors/{error_id}/replay">
                      <button type="submit">重放复现</button>
                    </form>
                  </div>
                  {''.join(rows)}
                </main>
              </body>
              </html>
              """,
              encoding="utf-8",
          )
          return output
      
      
      def render_summary_report(task: dict, errors: list[dict], output: Path, events: list[dict] | None = None, diagnostics: list[dict] | None = None) -> Path:
          output.parent.mkdir(parents=True, exist_ok=True)
          events = events or []
          diagnostics = diagnostics or []
          links = "\n".join(
              f"<li><a href='{html.escape(Path(err['report_path']).name)}'>{html.escape(err['title'])}</a></li>"
              for err in errors
              if err.get("report_path")
          )
          if not links:
              links = "<li>未发现错误。</li>"
          case_indices = _case_indices(events, diagnostics, errors)
          case_nav = _case_nav(case_indices, events, diagnostics, errors)
          case_sections = _case_sections(events, diagnostics, errors, output.parent)
          output.write_text(
              f"""
              <!doctype html>
              <html lang="zh-CN">
              <head>
                <meta charset="utf-8">
                <title>任务 #{task['id']} 总报告</title>
                <style>
                  body {{ font-family: system-ui, sans-serif; margin: 24px; background: #f7f7f5; color: #202124; }}
                  main {{ max-width: 1240px; margin: auto; background: white; padding: 20px; border-radius: 8px; }}
                  .meta {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 8px; }}
                  .case {{ margin-top: 24px; padding: 18px; border: 1px solid #dfe3e8; border-radius: 10px; background: #fbfcfe; }}
                  .case h2 {{ margin-top: 0; }}
                  .case-summary {{ display: flex; flex-wrap: wrap; gap: 10px; margin: 8px 0 16px; }}
                  .case-nav {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 10px 0 18px; }}
                  .case-nav a {{ display: inline-block; padding: 8px 10px; border: 1px solid #c9cdd2; border-radius: 8px; background: #f8fafd; color: #174ea6; text-decoration: none; }}
                  .case-nav a:hover {{ background: #eef3fe; }}
                  .pill {{ display: inline-block; padding: 4px 9px; border-radius: 999px; background: #eef3fe; color: #174ea6; font-size: 13px; }}
                  .event {{ display: grid; grid-template-columns: 220px 1fr; gap: 16px; padding: 14px 0; border-top: 1px solid #e5e7eb; }}
                  .event img {{ width: 220px; border: 1px solid #c9cdd2; border-radius: 6px; }}
                  .event pre {{ white-space: pre-wrap; margin: 6px 0 0; font-size: 12px; }}
                  .muted {{ color: #687078; }}
                  table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
                  th, td {{ text-align: left; padding: 7px; border-bottom: 1px solid #e5e7eb; font-size: 13px; vertical-align: top; }}
                  details {{ margin-top: 12px; }}
                  summary {{ cursor: pointer; font-weight: 600; }}
                </style>
              </head>
              <body>
                <main>
                  <h1>任务 #{task['id']}</h1>
                  <section class="meta">
                    <p>状态：{html.escape(task['status'])}</p>
                    <p>设备：{html.escape(task['device_id'])}</p>
                    <p>包名：{html.escape(task.get('package_name') or '')}</p>
                    <p>事件数：{len(events)}</p>
                    <p>测试用例数：{len(case_indices)}</p>
                  </section>
                  <h2>错误</h2>
                  <ul>{links}</ul>
                  <h2>选择测试用例</h2>
                  {case_nav}
                  {case_sections}
                </main>
              </body>
              </html>
              """,
              encoding="utf-8",
          )
          return output
      
      
      def _case_sections(events: list[dict], diagnostics: list[dict], errors: list[dict], out_dir: Path) -> str:
          indices = _case_indices(events, diagnostics, errors)
          if not indices:
              return "<p>尚未记录测试用例结果。</p>"
          sections = []
          for position, case_index in enumerate(indices):
              case_events = [event for event in events if event.get("case_index") == case_index]
              case_diagnostics = [item for item in diagnostics if item.get("case_index") == case_index]
              case_errors = [err for err in errors if err.get("case_index") == case_index]
              event_rows = "\n".join(_summary_event_row(event, out_dir) for event in case_events)
              if not event_rows:
                  event_rows = "<p>该用例尚未记录事件。</p>"
              diagnostic_rows = "\n".join(_diagnostic_row(item) for item in case_diagnostics[-100:])
              if not diagnostic_rows:
                  diagnostic_rows = "<tr><td colspan='8'>该用例暂无诊断记录。</td></tr>"
              error_links = "\n".join(_case_error_link(err) for err in case_errors) or "<li>该用例未发现错误。</li>"
              sections.append(
                  f"""
                  <section class="case" id="case-{html.escape(str(case_index))}">
                    <h2>测试用例 {html.escape(str(case_index))}</h2>
                    <div class="case-summary">
                      <span class="pill">事件 {len(case_events)}</span>
                      <span class="pill">诊断 {len(case_diagnostics)}</span>
                      <span class="pill">错误 {len(case_errors)}</span>
                    </div>
                    <p><a href="#top">返回测试用例目录</a></p>
                    <details {'open' if position == 0 else ''}>
                      <summary>错误</summary>
                      <ul>{error_links}</ul>
                    </details>
                    <details {'open' if position == 0 else ''}>
                      <summary>执行事件</summary>
                      {event_rows}
                    </details>
                    <details>
                      <summary>运行诊断</summary>
                      <table>
                        <thead><tr><th>事件编号</th><th>文件名前缀</th><th>阶段</th><th>当前包</th><th>目标包</th><th>控件树包名</th><th>候选数量</th><th>说明</th></tr></thead>
                        <tbody>{diagnostic_rows}</tbody>
                      </table>
                    </details>
                  </section>
                  """
              )
          return "\n".join(sections)
      
      
      def _case_nav(indices: list[int], events: list[dict], diagnostics: list[dict], errors: list[dict]) -> str:
          if not indices:
              return "<p>尚未记录测试用例。</p>"
          items = []
          for case_index in indices:
              event_count = sum(1 for event in events if event.get("case_index") == case_index)
              diagnostic_count = sum(1 for item in diagnostics if item.get("case_index") == case_index)
              error_count = sum(1 for err in errors if err.get("case_index") == case_index)
              items.append(
                  f"<a href='#case-{html.escape(str(case_index))}'>用例 {html.escape(str(case_index))}："
                  f"{event_count} 事件 / {diagnostic_count} 诊断 / {error_count} 错误</a>"
              )
          return f"<nav id='top' class='case-nav'>{''.join(items)}</nav>"
      
      
      def _case_indices(events: list[dict], diagnostics: list[dict], errors: list[dict]) -> list[int]:
          indices = {
              item.get("case_index")
              for item in [*events, *diagnostics, *errors]
              if item.get("case_index") is not None
          }
          return sorted(int(index) for index in indices)
      
      
      def _case_error_link(err: dict) -> str:
          title = html.escape(str(err.get("title") or f"错误 {err.get('id', '')}"))
          report_path = err.get("report_path")
          if report_path:
              return f"<li><a href='{html.escape(Path(report_path).name)}'>{title}</a></li>"
          return f"<li>{title}</li>"
      
      
      def _summary_event_row(event: dict, out_dir: Path) -> str:
          action = _load_action(event)
          screenshot = event.get("screenshot_path") or ""
          image_html = ""
          if screenshot:
              image_name = _relative_or_copy_image(_highlighted_or_original(Path(screenshot)), out_dir)
              image_html = f'<img src="{html.escape(image_name)}" alt="event screenshot">'
          marker = event.get("marker") or ""
          state_hash_value = event.get("post_state_hash") or ""
          action_text = html.escape(json.dumps(action, ensure_ascii=False, indent=2))
          return f"""
          <section class="event">
            <div>{image_html}</div>
            <div>
              <h3>事件 {html.escape(str(event.get('event_index', '?')))} / {html.escape(str(event.get('kind', 'event')))}</h3>
              <p class="muted">标记：{html.escape(marker)} | 状态：{html.escape(state_hash_value)}</p>
              <pre>{action_text}</pre>
            </div>
          </section>
          """
      
      
      def _diagnostic_row(item: dict) -> str:
          return f"""
          <tr>
            <td>{html.escape(str(item.get('event_index', '') or ''))}</td>
            <td>{html.escape(_event_prefix(item))}</td>
            <td>{html.escape(str(item.get('stage', '') or ''))}</td>
            <td>{html.escape(str(item.get('current_package', '') or ''))}</td>
            <td>{html.escape(str(item.get('target_package', '') or ''))}</td>
            <td>{html.escape(str(item.get('hierarchy_packages', '') or ''))}</td>
            <td>{html.escape(str(item.get('candidate_counts', '') or ''))}</td>
            <td>{html.escape(str(item.get('message', '') or ''))}</td>
          </tr>
          """
      
      
      def _event_prefix(item: dict) -> str:
          case_index = item.get("case_index")
          event_index = item.get("event_index")
          if case_index is None or event_index is None:
              return ""
          return f"case-{int(case_index):03d}-event-{int(event_index):04d}"
      
      
      def _relative_or_copy_image(source: Path, out_dir: Path) -> str:
          try:
              return source.relative_to(out_dir).as_posix()
          except ValueError:
              target = out_dir / source.name
              if source.exists() and source.resolve() != target.resolve():
                  shutil.copyfile(source, target)
              return target.name
      
      
      def _highlighted_or_original(source: Path) -> Path:
          highlighted = source.with_name(f"{source.stem}-highlight{source.suffix}")
          return highlighted if highlighted.exists() else source
      
      
      def _annotated_image(source: Path, action: dict, out_dir: Path, final_error: bool) -> str:
          highlighted = source.with_name(f"{source.stem}-highlight{source.suffix}")
          target = out_dir / highlighted.name
          if highlighted.exists():
              if highlighted.resolve() != target.resolve():
                  shutil.copyfile(highlighted, target)
              return target.name
          target = out_dir / f"{source.stem}-highlight.png"
          try:
              with Image.open(source) as img:
                  draw = ImageDraw.Draw(img)
                  width, height = img.size
                  if final_error:
                      pad = 8
                      draw.rectangle((pad, pad, width - pad, height - pad), outline="#d93025", width=12)
                  bounds = action.get("bounds")
                  if isinstance(bounds, list) and len(bounds) == 4:
                      draw.rectangle(tuple(bounds), outline="#1a73e8", width=8)
                  elif action.get("kind") in {"back", "swipe", "restart", "permission_allow"}:
                      draw.rectangle((16, 16, min(width - 16, 420), 110), outline="#1a73e8", width=8)
                  img.save(target)
          except Exception:
              shutil.copyfile(source, target)
          return target.name
      
      
      def _load_action(event: dict) -> dict:
          try:
              return json.loads(event.get("action_json") or "{}")
          except Exception:
              return {"raw": event.get("action_json", "")}
      
      
      def _action_label(action: dict) -> str:
          kind = action.get("kind", "event")
          if kind == "back":
              return "Back"
          if kind == "swipe":
              return "Swipe"
          if kind == "restart":
              return "Restart app"
          if kind == "permission_allow":
              return "Auto allow permission"
          return kind
      from datetime import datetime, timezone
      from pathlib import Path
      import sqlite3
      from typing import Any
      
      
      BACKEND_ROOT = Path(__file__).resolve().parents[1]
      DATABASE_PATH = BACKEND_ROOT / "data" / "app.sqlite3"
      
      
      def utc_now() -> str:
          return datetime.now(timezone.utc).isoformat()
      
      
      def get_connection() -> sqlite3.Connection:
          DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
          connection = sqlite3.connect(DATABASE_PATH)
          connection.row_factory = sqlite3.Row
          return connection
      
      
      def init_db() -> None:
          with get_connection() as connection:
              connection.execute(
                  """
                  CREATE TABLE IF NOT EXISTS test_tasks (
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      url TEXT NOT NULL,
                      test_type TEXT NOT NULL DEFAULT 'web',
                      status TEXT NOT NULL DEFAULT 'pending',
                      error_message TEXT,
                      report_path TEXT,
                      errors_path TEXT,
                      error_count INTEGER NOT NULL DEFAULT 0,
                      created_at TEXT NOT NULL,
                      updated_at TEXT NOT NULL
                  )
                  """
              )
              columns = {
                  row["name"]
                  for row in connection.execute("PRAGMA table_info(test_tasks)").fetchall()
              }
              if "artifacts_path" not in columns:
                  connection.execute(
                      "ALTER TABLE test_tasks ADD COLUMN artifacts_path TEXT"
                  )
              if "errors_path" not in columns:
                  connection.execute(
                      "ALTER TABLE test_tasks ADD COLUMN errors_path TEXT"
                  )
              if "error_count" not in columns:
                  connection.execute(
                      "ALTER TABLE test_tasks ADD COLUMN error_count INTEGER NOT NULL DEFAULT 0"
                  )
              if "test_type" not in columns:
                  connection.execute("ALTER TABLE test_tasks ADD COLUMN test_type TEXT NOT NULL DEFAULT 'web'")
      
      
      def recover_interrupted_tasks() -> None:
          with get_connection() as connection:
              connection.execute(
                  "UPDATE test_tasks SET status = 'failed', error_message = ?, updated_at = ? WHERE status = 'running'",
                  ("后端已重启，请重试测试。", utc_now()),
              )
      
      
      def create_task(url: str, test_type: str = "web") -> dict[str, Any]:
          timestamp = utc_now()
          with get_connection() as connection:
              cursor = connection.execute(
                  """
                  INSERT INTO test_tasks (url, test_type, status, created_at, updated_at)
                  VALUES (?, ?, 'pending', ?, ?)
                  """,
                  (url, test_type, timestamp, timestamp),
              )
              task_id = cursor.lastrowid
      
          task = get_task(task_id)
          if task is None:
              raise RuntimeError("Created task could not be loaded")
          return task
      
      
      def update_task(
          task_id: int,
          *,
          status: str,
          error_message: str | None = None,
          artifacts_path: str | None = None,
          report_path: str | None = None,
          errors_path: str | None = None,
          error_count: int | None = None,
      ) -> dict[str, Any] | None:
          fields = ["status = ?", "updated_at = ?"]
          values: list[Any] = [status, utc_now()]
      
          fields.extend(
              [
                  "error_message = ?",
                  "artifacts_path = ?",
                  "report_path = ?",
                  "errors_path = ?",
                  "error_count = COALESCE(?, error_count)",
              ]
          )
          values.extend(
              [error_message, artifacts_path, report_path, errors_path, error_count]
          )
      
          values.append(task_id)
          with get_connection() as connection:
              connection.execute(
                  f"UPDATE test_tasks SET {', '.join(fields)} WHERE id = ?",
                  values,
              )
          return get_task(task_id)
      
      
      def get_task(task_id: int) -> dict[str, Any] | None:
          with get_connection() as connection:
              row = connection.execute(
                  "SELECT * FROM test_tasks WHERE id = ?", (task_id,)
              ).fetchone()
          return dict(row) if row else None
      
      
      def list_tasks(limit: int = 20) -> list[dict[str, Any]]:
          with get_connection() as connection:
              rows = connection.execute(
                  """
                  SELECT * FROM test_tasks
                  ORDER BY created_at DESC
                  LIMIT ?
                  """,
                  (limit,),
              ).fetchall()
          return [dict(row) for row in rows]
      "use client";
      
      import { FormEvent, useCallback, useEffect, useState } from "react";
      
      type TaskStatus = "pending" | "running" | "completed" | "failed";
      
      type SoftwareTest = {
        task_id: number; filename: string; sha256: string; file_size: number;
        max_actions: number; timeout_seconds: number;
        status: "queued" | "claimed" | "running" | "completed" | "failed";
        worker_id: string | null; error_message: string | null;
        analysis_status: "pending" | "running" | "completed" | "failed";
        analysis_error: string | null;
        analysis: { static_analysis?: Record<string, unknown>; dependency_scan?: Record<string, unknown>; findings?: Record<string, unknown>[] } | null;
        result: { actions_executed?: number; states_discovered?: number; stop_reason?: string; duration_seconds?: number } | null;
        events?: { id: number; event_type: string; message: string | null; payload: Record<string, unknown>; created_at: string }[];
      };
      
      type Task = {
        id: number;
        url: string;
        status: TaskStatus;
        error_message: string | null;
        report_path: string | null;
        artifacts_path: string | null;
        errors_path: string | null;
        error_count: number;
        created_at: string;
        updated_at: string;
        test_type: "web" | "software";
      };
      
      const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
      
      type TestResults = {
        task: Task;
        steps: { index: number; action: string; target: string; url: string; screenshot: string }[];
        errors: { index: number; type: string; message: string; url?: string }[];
        analysis: {
          status: string; model: string; summary: string; analyzed_error_count: number;
          bugs: { error_index: number; error_indices: number[]; title: string; severity: string; confidence: string; cause: string; evidence: string; reproduction_steps: string[]; recommendation: string }[];
        } | null;
        software?: {
          static_analysis?: Record<string, unknown>;
          dependency_scan?: Record<string, unknown>;
          dynamic_analysis?: Record<string, unknown>;
          crash_detection?: Record<string, unknown>;
          findings?: { id: string; category: string; severity: string; title: string; description: string; status: string }[];
        } | null;
      };
      
      const statusLabels: Record<TaskStatus, string> = {
        pending: "等待执行",
        running: "测试中",
        completed: "已完成",
        failed: "失败"
      };
      
      function formatDate(value: string) {
        return new Intl.DateTimeFormat("zh-CN", {
          dateStyle: "short",
          timeStyle: "short"
        }).format(new Date(value));
      }
      
      export default function HomePage() {
        const [url, setUrl] = useState("");
        const [testType, setTestType] = useState<"web" | "software">("web");
        const [softwareFile, setSoftwareFile] = useState<File | null>(null);
        const [maxActions, setMaxActions] = useState(50);
        const [timeoutSeconds, setTimeoutSeconds] = useState(300);
        const [softwareTest, setSoftwareTest] = useState<SoftwareTest | null>(null);
        const [softwareTasks, setSoftwareTasks] = useState<SoftwareTest[]>([]);
        const [tasks, setTasks] = useState<Task[]>([]);
        const [isLoading, setIsLoading] = useState(true);
        const [isSubmitting, setIsSubmitting] = useState(false);
        const [runningTaskId, setRunningTaskId] = useState<number | null>(null);
        const [isRefreshing, setIsRefreshing] = useState(false);
        const [message, setMessage] = useState("");
        const [results, setResults] = useState<TestResults | null>(null);
        const [activeTaskId, setActiveTaskId] = useState<number | null>(null);
        const [aiStatus, setAiStatus] = useState<{ configured: boolean; model: string } | null>(null);
      
        const showResults = useCallback(async (taskId: number) => {
          try {
            const response = await fetch(`${API_URL}/api/tasks/${taskId}/results`, { cache: "no-store" });
            if (!response.ok) throw new Error("无法加载测试结果");
            setResults(await response.json());
          } catch (error) {
            setMessage(error instanceof Error ? error.message : "无法加载测试结果");
          }
        }, []);
      
        const loadTasks = useCallback(async () => {
          setIsRefreshing(true);
          try {
            const [webResponse, softwareResponse] = await Promise.all([
              fetch(`${API_URL}/api/tasks`, { cache: "no-store" }),
              fetch(`${API_URL}/api/software-tests`, { cache: "no-store" })
            ]);
            if (!webResponse.ok || !softwareResponse.ok) {
              throw new Error("无法加载任务列表");
            }
            setTasks(await webResponse.json());
            setSoftwareTasks(await softwareResponse.json());
          } catch (error) {
            setMessage(error instanceof Error ? error.message : "无法连接后端服务");
          } finally {
            setIsLoading(false);
            setIsRefreshing(false);
          }
        }, []);
      
        useEffect(() => {
          void loadTasks();
          void fetch(`${API_URL}/api/ai/status`)
            .then((response) => response.ok ? response.json() : null)
            .then(setAiStatus)
            .catch(() => setAiStatus(null));
        }, [loadTasks]);
      
        useEffect(() => {
          const task = tasks.find((item) => item.id === activeTaskId);
          if (task && (task.status === "completed" || task.status === "failed")) {
            setActiveTaskId(null);
            setMessage(`任务 #${task.id} ${statusLabels[task.status]}，结果已展示在下方。`);
            void showResults(task.id);
          }
        }, [tasks, activeTaskId, showResults]);
      
        useEffect(() => {
          const intervalId = window.setInterval(() => {
            void loadTasks();
          }, 2500);
      
          return () => window.clearInterval(intervalId);
        }, [loadTasks]);
      
        useEffect(() => {
          if (!softwareTest || (softwareTest.status === "completed" && ["completed", "failed"].includes(softwareTest.analysis_status))) return;
          const intervalId = window.setInterval(async () => {
            try {
              const response = await fetch(`${API_URL}/api/software-tests/${softwareTest.task_id}`, { cache: "no-store" });
              if (!response.ok) throw new Error("无法加载软件测试结果");
              setSoftwareTest(await response.json());
            } catch (error) {
              setMessage(error instanceof Error ? error.message : "无法加载软件测试结果");
            }
          }, 2500);
          return () => window.clearInterval(intervalId);
        }, [softwareTest?.task_id, softwareTest?.status, softwareTest?.analysis_status]);
      
        async function handleSubmit(event: FormEvent<HTMLFormElement>) {
          event.preventDefault();
          setMessage("");
          setIsSubmitting(true);
      
          try {
            const request = testType === "software"
              ? (() => { const body = new FormData(); if (softwareFile) body.append("exe", softwareFile); body.append("max_actions", String(maxActions)); body.append("timeout_seconds", String(timeoutSeconds)); return fetch(`${API_URL}/api/software-tests`, { method: "POST", body }); })()
              : fetch(`${API_URL}/api/tasks`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ url }) });
            const response = await request;
            const result = await response.json();
            if (!response.ok) {
              const detail = Array.isArray(result.detail)
                ? "请输入有效的 http 或 https URL"
                : result.detail;
              throw new Error(detail || "创建任务失败");
            }
            setUrl("");
            setSoftwareFile(null);
            if (testType === "software") {
              setSoftwareTest(result);
              setSoftwareTasks((current) => [result, ...current]);
              setMessage(`软件测试任务 #${result.task_id} 已创建，静态分析已启动，正在等待 Windows Worker。`);
            } else {
              setTasks((current) => [result, ...current]);
              setMessage(`任务 #${result.id} 已创建。`);
              await startTask(result.id);
            }
          } catch (error) {
            setMessage(error instanceof Error ? error.message : "创建任务失败");
          } finally {
            setIsSubmitting(false);
          }
        }
      
        async function startTask(taskId: number) {
          setRunningTaskId(taskId);
          try {
            const response = await fetch(`${API_URL}/api/tasks/${taskId}/run`, {
              method: "POST"
            });
            const result = await response.json();
            if (!response.ok) {
              throw new Error(result.detail || "无法启动测试");
            }
            const task = result as Task;
            setResults(null);
            setActiveTaskId(task.id);
            setTasks((current) =>
              current.map((item) => (item.id === task.id ? task : item))
            );
            setMessage(`任务 #${taskId} 已开始执行。`);
          } catch (error) {
            setMessage(error instanceof Error ? error.message : "无法启动测试");
          } finally {
            setRunningTaskId(null);
          }
        }
      
        return (
          <main className="min-h-screen bg-mist text-ink">
            <div className="mx-auto flex min-h-screen w-full max-w-6xl flex-col px-6 py-8 lg:px-10">
              <header className="flex items-center justify-between border-b border-slate-200 pb-6">
                <div>
                  <p className="text-sm font-semibold uppercase tracking-[0.18em] text-signal">
                    Web Test Lab
                  </p>
                  <h1 className="mt-2 text-2xl font-semibold tracking-tight">
                    AI Web 自动化测试
                  </h1>
                </div>
                <span className="rounded-full border border-slate-300 bg-white px-3 py-1 text-xs text-slate-600">
                  MVP · 本地模式
                </span>
              </header>
      
              <section className="grid flex-1 items-start gap-12 py-16 lg:grid-cols-[1.1fr_0.9fr]">
                <div>
                  <p className="mb-4 text-sm font-medium text-slate-500">新建测试任务</p>
                  <h2 className="max-w-xl text-4xl font-semibold leading-tight tracking-tight">
                    让网站自己跑一遍，
                    <br />
                    自动记录测试结果。
                  </h2>
                  <p className="mt-6 max-w-lg text-base leading-7 text-slate-600">
                    输入一个网站地址，平台将探索页面交互、捕获运行时错误，并生成可以复现和修复的测试报告。
                  </p>
                  <p className="mt-3 text-sm text-slate-500">
                    最多探索 5 个同源页面。使用远程开源模型 API 分析，未配置或失败时使用规则；请仅测试获授权的网站，自动填写和点击可能改变网站数据。
                  </p>
                  {aiStatus && <p className="mt-3 text-sm text-slate-600">{aiStatus.configured ? `远程 AI 模型：${aiStatus.model} · 日志将发送至模型服务` : "远程 AI 尚未配置：请在后端设置 API Key，目前仍可测试并查看截图和错误。"}</p>}
      
                  <form className="mt-10 max-w-xl" onSubmit={handleSubmit}>
                    <div className="mb-5 flex gap-2"><button type="button" onClick={() => setTestType("web")} className={`border px-3 py-2 text-sm ${testType === "web" ? "border-signal bg-teal-50" : "border-slate-300"}`}>Web 网站测试</button><button type="button" onClick={() => setTestType("software")} className={`border px-3 py-2 text-sm ${testType === "software" ? "border-signal bg-teal-50" : "border-slate-300"}`}>Windows EXE 综合测试</button></div>
                    <label
                      className="mb-2 block text-sm font-medium text-slate-700"
                      htmlFor="target-url"
                    >
                      {testType === "web" ? "网站 URL" : "上传 EXE（自动完成静态分析与 GUI 探索）"}
                    </label>
                    <div className="flex flex-col gap-3 sm:flex-row">
                      {testType === "web" ? <input
                        id="target-url"
                        name="url"
                        type="url"
                        required
                        value={url}
                        onChange={(event) => setUrl(event.target.value)}
                        placeholder="https://the-internet.herokuapp.com/"
                        className="min-w-0 flex-1 border border-slate-300 bg-white px-4 py-3 text-sm outline-none transition focus:border-signal focus:ring-2 focus:ring-teal-100"
                      /> : <input type="file" accept=".exe" required={!softwareFile} onChange={(event) => setSoftwareFile(event.target.files?.[0] ?? null)} className="min-w-0 flex-1 border border-slate-300 bg-white px-4 py-3 text-sm" />}
                      <button
                        type="submit"
                        disabled={isSubmitting}
                        className="bg-signal px-5 py-3 text-sm font-semibold text-white transition hover:bg-teal-800 disabled:cursor-wait disabled:opacity-60"
                      >
                        {isSubmitting ? "启动中..." : "开始自动测试"}
                      </button>
                    </div>
                    {testType === "software" && <div className="mt-3 grid grid-cols-2 gap-3"><label className="text-sm text-slate-600">最大 GUI 操作数<input type="number" min={1} max={1000} value={maxActions} onChange={(event) => setMaxActions(Number(event.target.value))} className="mt-1 w-full border border-slate-300 px-3 py-2" /></label><label className="text-sm text-slate-600">GUI 超时秒数<input type="number" min={10} max={7200} value={timeoutSeconds} onChange={(event) => setTimeoutSeconds(Number(event.target.value))} className="mt-1 w-full border border-slate-300 px-3 py-2" /></label></div>}
                    {message && (
                      <p className="mt-3 text-sm text-slate-600" role="status">
                        {message}
                      </p>
                    )}
                  </form>
                </div>
      
                <div className="border border-slate-200 bg-white p-6 shadow-sm">
                  <div className="flex items-center justify-between border-b border-slate-100 pb-4">
                    <span className="text-sm font-semibold">最近测试任务</span>
                    <button
                      type="button"
                      onClick={() => void loadTasks()}
                      disabled={isRefreshing}
                      className="text-xs text-signal hover:text-teal-800 disabled:cursor-wait disabled:opacity-50"
                    >
                      {isRefreshing ? "刷新中..." : "刷新"}
                    </button>
                  </div>
                  {isLoading ? (
                    <p className="py-8 text-sm text-slate-400">正在加载...</p>
                  ) : tasks.length === 0 && softwareTasks.length === 0 ? (
                    <p className="py-8 text-sm text-slate-400">还没有测试任务。</p>
                  ) : (
                    <ol className="divide-y divide-slate-100">
                      {softwareTasks.map((task) => (
                        <li key={`software-${task.task_id}`} className="py-5">
                          <div className="flex items-start gap-3"><span className="text-xs font-semibold text-signal">S#{task.task_id}</span><div className="min-w-0 flex-1"><p className="truncate text-sm text-slate-700">{task.filename}</p><p className="mt-1 text-xs text-slate-400">静态分析 {task.analysis_status} · GUI {task.status}</p></div><button type="button" onClick={async () => { const response = await fetch(`${API_URL}/api/software-tests/${task.task_id}`, { cache: "no-store" }); if (response.ok) setSoftwareTest(await response.json()); }} className="shrink-0 text-xs font-medium text-signal">查看结果</button></div>
                          {task.error_message && <p className="mt-2 text-xs text-red-600">{task.error_message}</p>}
                        </li>
                      ))}
                      {tasks.map((task) => (
                        <li key={task.id} className="py-5">
                          <div className="flex items-start gap-3">
                            <span className="text-xs font-semibold text-signal">
                              #{task.id}
                            </span>
                            <div className="min-w-0 flex-1">
                              <p className="truncate text-sm text-slate-700">
                                {task.url}
                              </p>
                              <p className="mt-1 text-xs text-slate-400">
                                {formatDate(task.created_at)}
                              </p>
                            </div>
                            <span className="shrink-0 text-xs text-slate-500">
                              {statusLabels[task.status]}
                            </span>
                          </div>
                          {task.status === "completed" && (
                            <p className="mt-2 text-xs text-slate-500">
                              发现 {task.error_count} 个错误
                            </p>
                          )}
                          {task.report_path && (
                            <a
                              href={`${API_URL}/api/tasks/${task.id}/report`}
                              target="_blank"
                              rel="noreferrer"
                              className="mt-3 inline-block text-xs font-medium text-signal hover:text-teal-800"
                            >
                              查看测试报告
                            </a>
                          )}
                          {(task.status === "pending" || task.status === "failed") && (
                            <button
                              type="button"
                              disabled={runningTaskId === task.id}
                              onClick={() => void startTask(task.id)}
                              className="mt-3 text-xs font-medium text-signal hover:text-teal-800 disabled:opacity-50"
                            >
                              {runningTaskId === task.id
                                ? "启动中..."
                                : task.status === "failed"
                                  ? "重试测试"
                                  : "开始测试"}
                            </button>
                          )}
                          {task.status === "failed" && task.error_message && (
                            <p className="mt-2 text-xs text-red-600">
                              {task.error_message}
                            </p>
                          )}
                        </li>
                      ))}
                    </ol>
                  )}
                </div>
              </section>
              {softwareTest && <section className="mb-12 border border-slate-200 bg-white p-6">
                <div className="flex justify-between gap-4"><div><h2 className="text-xl font-semibold">EXE 综合测试 #{softwareTest.task_id}</h2><p className="mt-2 break-all text-sm text-slate-600">{softwareTest.filename}</p></div><button type="button" onClick={() => setSoftwareTest(null)} className="text-sm text-slate-500">关闭</button></div>
                <div className="mt-4 grid gap-3 text-sm sm:grid-cols-3"><div className="border p-3"><span className="text-slate-500">静态分析</span><p className="mt-1 font-medium">{softwareTest.analysis_status}</p></div><div className="border p-3"><span className="text-slate-500">GUI 探索</span><p className="mt-1 font-medium">{softwareTest.status}</p></div><div className="border p-3"><span className="text-slate-500">Windows Worker</span><p className="mt-1">{softwareTest.worker_id ?? "等待领取"}</p></div></div>
                {softwareTest.analysis_error && <p className="mt-3 text-sm text-red-600">静态分析失败：{softwareTest.analysis_error}</p>}
                {softwareTest.error_message && <p className="mt-3 text-sm text-red-600">GUI 探索失败：{softwareTest.error_message}</p>}
                {softwareTest.analysis && <div className="mt-6 space-y-3"><h3 className="font-semibold">静态分析与依赖结果</h3><details open className="border p-3"><summary className="cursor-pointer">PE / 静态分析</summary><pre className="mt-2 max-h-80 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(softwareTest.analysis.static_analysis ?? {}, null, 2)}</pre></details><details className="border p-3"><summary className="cursor-pointer">依赖与漏洞</summary><pre className="mt-2 max-h-80 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(softwareTest.analysis.dependency_scan ?? {}, null, 2)}</pre></details><details className="border p-3"><summary className="cursor-pointer">发现项</summary><pre className="mt-2 max-h-80 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(softwareTest.analysis.findings ?? [], null, 2)}</pre></details></div>}
                {softwareTest.result && <div className="mt-6 border border-teal-100 bg-teal-50 p-4 text-sm"><h3 className="font-semibold">GUI 探索汇总</h3><p className="mt-2">动作 {softwareTest.result.actions_executed ?? 0} · 状态 {softwareTest.result.states_discovered ?? 0} · 停止原因 {softwareTest.result.stop_reason ?? "-"} · {softwareTest.result.duration_seconds ?? 0} 秒</p></div>}
                <h3 className="mt-6 font-semibold">GUI 状态、动作与截图</h3><ol className="mt-2 divide-y divide-slate-100">{(softwareTest.events ?? []).map((event) => { const screenshotUrl = typeof event.payload.screenshot_url === "string" ? event.payload.screenshot_url : null; return <li key={event.id} className="py-3 text-sm"><p>{event.event_type} · {event.message ?? "-"}</p>{event.event_type === "action" && <p className="mt-1 text-xs text-slate-500">{String(event.payload.action_type ?? "")} · changed={String(event.payload.changed ?? false)} · success={String(event.payload.success ?? false)}</p>}{screenshotUrl && <a href={`${API_URL}${screenshotUrl}`} target="_blank" rel="noreferrer" className="mt-2 block"><img src={`${API_URL}${screenshotUrl}`} alt="Windows UI snapshot" className="max-h-96 w-full border object-contain" /></a>}</li>; })}</ol>{(softwareTest.events ?? []).length === 0 && <p className="mt-2 text-sm text-slate-500">等待 Windows Worker 上报。</p>}
              </section>}
              {results && (
                <section className="mb-12 border border-slate-200 bg-white p-6" aria-label="测试结果">
                  <div className="flex justify-between gap-4">
                    <h2 className="text-xl font-semibold">任务 #{results.task.id} 测试结果</h2>
                    <button type="button" onClick={() => setResults(null)} className="text-sm text-slate-500">关闭</button>
                  </div>
                  <p className="mt-3 break-all text-sm text-slate-600">{results.task.url}</p>
                  <p className="mt-2 text-sm">{statusLabels[results.task.status]} · {results.steps.length} 个步骤 · {results.errors.length} 个错误事件</p>
                  {results.task.error_message && <p className="mt-3 text-sm text-red-600">{results.task.error_message}</p>}
                  {results.task.test_type === "software" && results.software && (
                    <div className="mt-6 space-y-4">
                      <h3 className="font-semibold">Windows 软件安全分析</h3>
                      <div className="grid gap-3 sm:grid-cols-2 text-sm">
                        <div className="border p-3"><span className="text-slate-500">文件</span><p className="break-all">{String(results.software.static_analysis?.file ?? results.task.url)}</p></div>
                        <div className="border p-3"><span className="text-slate-500">SHA256</span><p className="break-all">{String(results.software.static_analysis?.sha256 ?? "-")}</p></div>
                      </div>
                      <details open className="border p-3"><summary className="cursor-pointer font-medium">静态分析</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.static_analysis ?? {}, null, 2)}</pre></details>
                      <details className="border p-3"><summary className="cursor-pointer font-medium">依赖与漏洞</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.dependency_scan ?? {}, null, 2)}</pre></details>
                      <details className="border p-3"><summary className="cursor-pointer font-medium">动态行为</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.dynamic_analysis ?? {}, null, 2)}</pre></details>
                      <details className="border p-3"><summary className="cursor-pointer font-medium">Crash / 异常</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.crash_detection ?? {}, null, 2)}</pre></details>
                      <div><h4 className="font-medium">Security Findings</h4>{(results.software.findings ?? []).map((finding) => <article key={finding.id} className="mt-2 border-l-2 border-amber-400 bg-amber-50 p-3 text-sm"><p className="font-medium">{finding.id} · {finding.category} · {finding.severity}</p><p className="mt-1">{finding.title}</p><p className="mt-1 text-slate-600">{finding.description}</p><p className="mt-1 text-xs text-slate-500">状态：{finding.status}</p></article>)}</div>
                    </div>
                  )}
                  {results.analysis && (
                    <div className="mt-6 border border-teal-100 bg-teal-50 p-4">
                      <h3 className="font-semibold">AI 分析 · {results.analysis.status === "completed" ? results.analysis.model : "未使用 AI 结果"}</h3>
                      <p className="mt-2 whitespace-pre-wrap text-sm">{results.analysis.summary}</p>
                      {results.analysis.status === "completed" && <p className="mt-2 text-sm">AI 覆盖 {results.analysis.analyzed_error_count}/{results.errors.length} 个错误事件；其余事件使用规则分析。</p>}
                      <p className="mt-2 text-xs text-slate-500">AI 判断需要人工核实，不能据此直接确认网站缺陷。</p>
                      {results.analysis.bugs.map((bug) => (
                        <article key={bug.error_index} className="mt-4 border-t border-teal-200 pt-4 text-sm">
                          <h4 className="font-semibold">{bug.title} · 严重度 {bug.severity} · 置信度 {bug.confidence}</h4>
                          <p className="mt-2">关联错误：{bug.error_indices.join("、")}</p>
                          <p className="mt-2 whitespace-pre-wrap">可能原因：{bug.cause}</p>
                          <p className="mt-2 whitespace-pre-wrap">证据：{bug.evidence}</p>
                          <ol className="mt-2 list-inside list-decimal">{bug.reproduction_steps.map((step, index) => <li key={index}>{step}</li>)}</ol>
                          <p className="mt-2 whitespace-pre-wrap">建议：{bug.recommendation}</p>
                        </article>
                      ))}
                    </div>
                  )}
                  <h3 className="mt-6 font-semibold">错误记录</h3>
                  {results.errors.length === 0 && <p className="mt-2 text-sm text-slate-500">未记录到错误，不代表网站没有缺陷。</p>}
                  {results.errors.map((error) => (
                    <article key={error.index} className="mt-3 border-l-2 border-red-400 bg-red-50 p-3">
                      <p className="text-sm font-medium">#{error.index} · {error.type}</p>
                      <p className="mt-2 whitespace-pre-wrap break-all text-sm">{error.message}</p>
                      <p className="mt-2 break-all text-xs text-slate-500">{error.url}</p>
                    </article>
                  ))}
                  <h3 className="mt-6 font-semibold">操作步骤</h3>
                  <ol className="mt-3 divide-y divide-slate-100">
                    {results.steps.map((step) => (
                      <li key={step.index} className="py-3 text-sm">
                        <span className="break-all">{step.index}. {step.action} · {step.target}</span>
                        {step.screenshot && (
                          <a href={`${API_URL}/api/tasks/${results.task.id}/artifacts/${encodeURIComponent(step.screenshot)}`} target="_blank" rel="noreferrer" className="mt-3 block text-signal">
                            <img src={`${API_URL}/api/tasks/${results.task.id}/artifacts/${encodeURIComponent(step.screenshot)}`} alt={`步骤 ${step.index}：${step.action} 的网页截图`} loading="lazy" className="max-h-96 w-full rounded border border-slate-200 bg-slate-50 object-contain" />
                            <span className="mt-1 block text-xs">点击查看完整截图</span>
                          </a>
                        )}
                      </li>
                    ))}
                  </ol>
                </section>
              )}
            </div>
          </main>
        );
      }
      from __future__ import annotations
      
      import argparse
      import hashlib
      import json
      import os
      import tempfile
      import threading
      import time
      from dataclasses import dataclass
      from pathlib import Path
      from typing import Any, Iterable
      
      
      EDIT_VALUES = ("", "test", "123", "test@example.com", "中文测试")
      SUPPORTED_CONTROLS = {"Button", "Edit", "ComboBox", "CheckBox"}
      
      
      def retry_uia(operation: Any, attempts: int = 3, delay: float = 0.5) -> Any:
          last_error: Exception | None = None
          for _ in range(attempts):
              try:
                  return operation()
              except Exception as error:
                  last_error = error
                  time.sleep(delay)
          if last_error is not None:
              raise last_error
      
      
      def stable_snapshot(controls: Iterable[dict[str, Any]]) -> tuple[list[dict[str, Any]], str]:
          normalized = sorted(
              controls,
              key=lambda item: (
                  item["control_type"],
                  item["automation_id"],
                  item["name"],
                  tuple(item["bounding_rectangle"].values()),
              ),
          )
          encoded = json.dumps(normalized, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
          return normalized, f"sha256:{hashlib.sha256(encoded).hexdigest()}"
      
      
      def control_identifier(control: dict[str, Any]) -> str:
          rectangle = control["bounding_rectangle"]
          bounds = ",".join(str(rectangle[key]) for key in ("left", "top", "right", "bottom"))
          return "|".join((control["control_type"], control["automation_id"], control["name"], bounds))
      
      
      def action_key(state_hash: str, action_type: str, identifier: str) -> str:
          raw = f"{state_hash}|{action_type}|{identifier}".encode("utf-8")
          return f"sha256:{hashlib.sha256(raw).hexdigest()}"
      
      
      @dataclass(frozen=True)
      class Candidate:
          action_type: str
          identifier: str
          wrapper: Any
          value: str | None = None
      
      
      class ApiClient:
          def __init__(self, server: str, worker_id: str, token: str | None) -> None:
              import requests
      
              self.server = server.rstrip("/")
              self.worker_id = worker_id
              self.session = requests.Session()
              if token:
                  self.session.headers["X-Worker-Token"] = token
      
          def claim(self) -> dict[str, Any] | None:
              response = self.session.post(
                  f"{self.server}/api/software-worker/tasks/claim",
                  json={"worker_id": self.worker_id},
                  timeout=30,
              )
              response.raise_for_status()
              return response.json()
      
          def download(self, task: dict[str, Any], destination: Path) -> None:
              url = f"{self.server}{task['download_url']}"
              with self.session.get(url, params={"worker_id": self.worker_id}, stream=True, timeout=120) as response:
                  response.raise_for_status()
                  digest = hashlib.sha256()
                  with destination.open("wb") as output:
                      for chunk in response.iter_content(1024 * 1024):
                          if chunk:
                              digest.update(chunk)
                              output.write(chunk)
              if digest.hexdigest() != task["sha256"]:
                  destination.unlink(missing_ok=True)
                  raise RuntimeError("Downloaded EXE SHA-256 does not match task metadata")
      
          def heartbeat(self, task_id: int) -> None:
              response = self.session.post(
                  f"{self.server}/api/software-worker/tasks/{task_id}/heartbeat",
                  json={"worker_id": self.worker_id},
                  timeout=15,
              )
              response.raise_for_status()
      
          def event(self, task_id: int, event_type: str, message: str, payload: dict[str, Any]) -> None:
              response = self.session.post(
                  f"{self.server}/api/software-worker/tasks/{task_id}/events",
                  params={"worker_id": self.worker_id},
                  json={"event_type": event_type, "message": message, "payload": payload},
                  timeout=30,
              )
              response.raise_for_status()
      
          def artifact(self, task_id: int, path: Path) -> str:
              with path.open("rb") as artifact:
                  response = self.session.post(
                      f"{self.server}/api/software-worker/tasks/{task_id}/artifacts",
                      data={"worker_id": self.worker_id},
                      files={"artifact": (path.name, artifact, "image/png")},
                      timeout=60,
                  )
              response.raise_for_status()
              return response.json()["url"]
      
          def complete(self, task_id: int, status: str, result: dict[str, Any], error: str | None = None) -> None:
              response = self.session.post(
                  f"{self.server}/api/software-worker/tasks/{task_id}/complete",
                  params={"worker_id": self.worker_id},
                  json={"status": status, "result": result, "error_message": error},
                  timeout=30,
              )
              response.raise_for_status()
      
      
      class Explorer:
          def __init__(
              self,
              client: ApiClient,
              task: dict[str, Any],
              exe_path: Path,
              work_dir: Path,
              *,
              phase: str = "application",
              input_values: tuple[str, ...] = EDIT_VALUES,
              executed: set[str] | None = None,
          ) -> None:
              self.client = client
              self.task = task
              self.exe_path = exe_path
              self.work_dir = work_dir
              self.phase = phase
              self.input_values = input_values
              self.executed = executed if executed is not None else set()
              self.states: set[str] = set()
              self.actions_executed = 0
              self.started = time.monotonic()
              self.application: Any = None
              self.window: Any = None
      
          def expired(self) -> bool:
              return time.monotonic() - self.started >= self.task["timeout_seconds"]
      
          def connect(self) -> None:
              from pywinauto import Application
      
              self.application = Application(backend="uia").start(str(self.exe_path))
              deadline = time.monotonic() + min(60, self.task["timeout_seconds"])
              last_error: Exception | None = None
              while time.monotonic() < deadline:
                  try:
                      self.window = self.application.top_window()
                      self.window.wait("visible enabled ready", timeout=2)
                      return
                  except Exception as error:
                      last_error = error
                      time.sleep(0.5)
              raise RuntimeError("Main window did not appear before timeout") from last_error
      
          def controls(self) -> list[tuple[dict[str, Any], Any]]:
              result: list[tuple[dict[str, Any], Any]] = []
              for wrapper in self.window.descendants():
                  try:
                      control_type = wrapper.element_info.control_type or ""
                      visible = bool(wrapper.is_visible())
                      enabled = bool(wrapper.is_enabled())
                      if control_type not in SUPPORTED_CONTROLS or not visible or not enabled:
                          continue
                      rectangle = wrapper.rectangle()
                      item = {
                          "control_type": control_type,
                          "name": wrapper.element_info.name or "",
                          "automation_id": wrapper.element_info.automation_id or "",
                          "enabled": enabled,
                          "visible": visible,
                          "bounding_rectangle": {
                              "left": rectangle.left,
                              "top": rectangle.top,
                              "right": rectangle.right,
                              "bottom": rectangle.bottom,
                          },
                      }
                      result.append((item, wrapper))
                  except Exception:
                      continue
              return result
      
          def snapshot(self, sequence: int, phase: str) -> tuple[str, list[tuple[dict[str, Any], Any]]]:
              wrapped = retry_uia(self.controls)
              controls, state_hash = stable_snapshot(item for item, _ in wrapped)
              screenshot_name = f"{self.phase}-state-{sequence:04d}-{phase}.png"
              screenshot_path = self.work_dir / screenshot_name
              retry_uia(lambda: self.window.capture_as_image()).save(screenshot_path)
              screenshot_url = self.client.artifact(self.task["task_id"], screenshot_path)
              self.client.event(
                  self.task["task_id"],
                  "state",
                  f"{self.phase}: snapshot {phase} action {sequence}",
                  {"phase": self.phase, "state_hash": state_hash, "screenshot": screenshot_name, "screenshot_url": screenshot_url, "controls": controls},
              )
              self.states.add(state_hash)
              return state_hash, wrapped
      
          def candidates(self, state_hash: str, wrapped: list[tuple[dict[str, Any], Any]]) -> list[Candidate]:
              candidates: list[Candidate] = []
              for control, wrapper in wrapped:
                  identifier = control_identifier(control)
                  control_type = control["control_type"]
                  if control_type == "Button":
                      candidates.append(Candidate("click", identifier, wrapper))
                  elif control_type == "CheckBox":
                      candidates.append(Candidate("toggle", identifier, wrapper))
                  elif control_type == "Edit":
                      candidates.extend(Candidate("input", identifier, wrapper, value) for value in self.input_values)
                  elif control_type == "ComboBox":
                      candidates.append(Candidate("select", identifier, wrapper))
              return [candidate for candidate in candidates if action_key(state_hash, candidate.action_type, candidate.identifier + (f"|{candidate.value}" if candidate.value is not None else "")) not in self.executed]
      
          @staticmethod
          def perform(candidate: Candidate) -> None:
              if candidate.action_type == "click":
                  candidate.wrapper.click_input()
              elif candidate.action_type == "toggle":
                  candidate.wrapper.toggle()
              elif candidate.action_type == "input":
                  candidate.wrapper.set_edit_text(candidate.value or "")
              elif candidate.action_type == "select":
                  candidate.wrapper.expand()
                  items = [
                      item
                      for item in candidate.wrapper.descendants(control_type="ListItem")
                      if item.is_visible() and item.is_enabled()
                  ]
                  if not items:
                      candidate.wrapper.collapse()
                      raise RuntimeError("ComboBox has no selectable UIA items")
                  items[0].select()
      
          def wait_until_stable(self, timeout: float = 5.0) -> None:
              deadline = time.monotonic() + timeout
              previous_hash = None
              stable_reads = 0
              while time.monotonic() < deadline:
                  try:
                      _, current_hash = stable_snapshot(item for item, _ in self.controls())
                  except Exception:
                      return
                  if current_hash == previous_hash:
                      stable_reads += 1
                      if stable_reads >= 2:
                          return
                  else:
                      stable_reads = 0
                      previous_hash = current_hash
                  time.sleep(0.35)
      
          def run(self) -> str:
              self.connect()
              stop_reason = "no_new_actions"
              while self.actions_executed < self.task["max_actions"] and not self.expired():
                  sequence = self.actions_executed + 1
                  before_hash, wrapped = self.snapshot(sequence, "before")
                  candidates = self.candidates(before_hash, wrapped)
                  if not candidates:
                      break
                  candidate = candidates[0]
                  identifier = candidate.identifier + (f"|{candidate.value}" if candidate.value is not None else "")
                  key = action_key(before_hash, candidate.action_type, identifier)
                  self.executed.add(key)
                  success = True
                  error = None
                  try:
                      retry_uia(lambda: self.perform(candidate))
                  except Exception as exc:
                      success = False
                      error = str(exc)
                  self.actions_executed += 1
                  self.wait_until_stable()
                  after_hash, _ = self.snapshot(sequence, "after")
                  self.client.event(
                      self.task["task_id"],
                      "action",
                      f"Executed {candidate.action_type}",
                      {
                          "phase": self.phase,
                          "before_state_hash": before_hash,
                          "after_state_hash": after_hash,
                          "action_type": candidate.action_type,
                          "control_identifier": identifier,
                          "action_key": key,
                          "changed": before_hash != after_hash,
                          "success": success,
                          "error": error,
                      },
                  )
                  try:
                      self.window = self.application.top_window()
                  except Exception:
                      stop_reason = "process_exited"
                      break
              if self.expired():
                  stop_reason = "timeout"
              elif self.actions_executed >= self.task["max_actions"]:
                  stop_reason = "max_actions"
              return stop_reason
      
          def close(self) -> None:
              if self.application is not None:
                  try:
                      self.application.kill()
                  except Exception:
                      pass
      
      
      class InstallerRunner:
          def __init__(self, client: ApiClient, task: dict[str, Any], exe_path: Path, install_dir: Path) -> None:
              self.client = client
              self.task = task
              self.exe_path = exe_path
              self.install_dir = install_dir
              self.application: Any = None
      
          def run(self) -> str:
              from pywinauto import Application
      
              self.application = Application(backend="uia").start(str(self.exe_path))
              deadline = time.monotonic() + max(10, self.task["timeout_seconds"] // 2)
              seen: set[str] = set()
              while time.monotonic() < deadline:
                  try:
                      window = self.application.top_window()
                      window.wait("visible enabled ready", timeout=2)
                      controls = retry_uia(window.descendants)
                  except Exception:
                      if self.application and not self.application.is_process_running():
                          return "installer_exited"
                      time.sleep(0.5)
                      continue
                  for wrapper in controls:
                      try:
                          if wrapper.element_info.control_type == "Edit" and wrapper.is_visible() and wrapper.is_enabled():
                              rectangle = wrapper.rectangle()
                              identifier = f"Edit|{wrapper.element_info.automation_id}|{rectangle.left},{rectangle.top},{rectangle.right},{rectangle.bottom}"
                              if identifier not in seen:
                                  wrapper.set_edit_text(str(self.install_dir))
                                  seen.add(identifier)
                      except Exception:
                          continue
                  buttons = []
                  for wrapper in controls:
                      try:
                          if wrapper.element_info.control_type == "Button" and wrapper.is_visible() and wrapper.is_enabled():
                              rectangle = wrapper.rectangle()
                              identifier = f"Button|{wrapper.element_info.automation_id}|{rectangle.left},{rectangle.top},{rectangle.right},{rectangle.bottom}"
                              if identifier not in seen:
                                  buttons.append((identifier, wrapper))
                      except Exception:
                          continue
                  if not buttons:
                      time.sleep(0.5)
                      continue
                  identifier, button = buttons[0]
                  seen.add(identifier)
                  try:
                      button.click_input()
                  except Exception:
                      continue
                  time.sleep(1)
                  if not self.application.is_process_running():
                      return "installer_exited"
              return "installer_timeout"
      
          def close(self) -> None:
              if self.application is not None:
                  try:
                      self.application.kill()
                  except Exception:
                      pass
      
      
      def process_task(client: ApiClient, task: dict[str, Any]) -> None:
          task_id = task["task_id"]
          stop = threading.Event()
      
          def heartbeat() -> None:
              while not stop.wait(45):
                  client.heartbeat(task_id)
      
          with tempfile.TemporaryDirectory(prefix=f"software-test-{task_id}-") as temporary:
              work_dir = Path(temporary)
              exe_path = work_dir / Path(task["filename"]).name
              explorer: Explorer | None = None
              installer_runner: InstallerRunner | None = None
              started = time.monotonic()
              try:
                  client.download(task, exe_path)
                  client.heartbeat(task_id)
                  heartbeat_thread = threading.Thread(target=heartbeat, daemon=True)
                  heartbeat_thread.start()
                  downloads = Path.home() / "Downloads"
                  install_dir = downloads / f"software-test-{task_id}"
                  install_dir.mkdir(parents=True, exist_ok=True)
                  existing = {path.resolve() for path in install_dir.rglob("*.exe")}
                  client.event(task_id, "log", "Starting installer exploration", {"phase": "installer", "install_directory": str(install_dir)})
                  installer_runner = InstallerRunner(client, task, exe_path, install_dir)
                  installer_reason = installer_runner.run()
                  installer_runner.close()
                  installed = [
                      path for path in install_dir.rglob("*.exe")
                      if path.resolve() not in existing and path.resolve() != exe_path.resolve()
                  ]
                  installed.sort(key=lambda path: path.stat().st_size, reverse=True)
                  target_exe = installed[0] if installed else exe_path
                  remaining_actions = task["max_actions"]
                  remaining_seconds = max(10, task["timeout_seconds"] - int(time.monotonic() - started))
                  application_task = {**task, "max_actions": remaining_actions, "timeout_seconds": remaining_seconds}
                  client.event(
                      task_id,
                      "log",
                      "Starting installed application exploration" if installed else "No installed EXE found; treating upload as a portable application",
                      {"phase": "application", "executable": str(target_exe)},
                  )
                  explorer = Explorer(
                      client,
                      application_task,
                      target_exe,
                      work_dir,
                      phase="application",
                  )
                  reason = explorer.run()
                  result = {
                      "actions_executed": explorer.actions_executed,
                      "states_discovered": len(explorer.states),
                      "stop_reason": reason,
                      "duration_seconds": round(time.monotonic() - started, 3),
                      "install_directory": str(install_dir),
                      "installed_executable": str(target_exe),
                      "installer_stop_reason": installer_reason,
                  }
                  client.complete(task_id, "completed", result)
              except Exception as exc:
                  result = {
                      "actions_executed": explorer.actions_executed if explorer else 0,
                      "states_discovered": len(explorer.states) if explorer else 0,
                      "stop_reason": "error",
                      "duration_seconds": round(time.monotonic() - started, 3),
                  }
                  client.complete(task_id, "failed", result, str(exc))
              finally:
                  stop.set()
                  if explorer:
                      explorer.close()
                  if installer_runner:
                      installer_runner.close()
      
      
      def main() -> None:
          parser = argparse.ArgumentParser(description="Windows GUI software test worker")
          parser.add_argument("--server", default=os.getenv("SOFTWARE_TEST_SERVER"), required=not os.getenv("SOFTWARE_TEST_SERVER"))
          parser.add_argument("--worker-id", default=os.getenv("SOFTWARE_WORKER_ID", os.environ.get("COMPUTERNAME", "windows-worker")))
          parser.add_argument("--poll-seconds", type=float, default=3.0)
          args = parser.parse_args()
          client = ApiClient(args.server, args.worker_id, os.getenv("SOFTWARE_WORKER_TOKEN"))
          while True:
              try:
                  task = client.claim()
                  if task is None:
                      time.sleep(args.poll_seconds)
                      continue
                  process_task(client, task)
              except KeyboardInterrupt:
                  return
              except Exception as exc:
                  print(f"Worker API error: {exc}", flush=True)
                  time.sleep(args.poll_seconds)
      
      
      if __name__ == "__main__":
          main()

## Assistant

分析结论已完成：参照项目的 Android 运行闭环（APK→设备→探索→错误→误报/重放）需要成为本项目的独立测试类型，而不是把 Android APK 当作现有 EXE Worker 的小改动。现在写入完整对比报告。

## Activity

    file changes: Completed · 1 changes
    Add: D:\download\software_safety\ANDROID_PLATFORM_ARCHITECTURE_COMPARISON.md
    # Android Testing Platform 架构与能力对比分析
    
    ## 结论摘要
    
    `android-testing-platform` 是一个面向 Android APK 的本地自动化探索与教学原型；当前根目录项目（下称“本项目”）是面向 Web URL 和 Windows EXE 的软件安全测试平台。两者的目标对象、运行环境、设备控制方式和结果模型均不同。
    
    Android 平台的功能必须作为本项目的**一级测试类型（`android`）**纳入：复用本项目的统一任务、前端、报告、AI 分析和 Worker 调度基础设施，但不能复用 Windows GUI Explorer 或 Playwright 测试引擎。应新增 Android Worker、Android 设备适配层、状态图探索、性质插件、误报规则及重放服务。
    
    ## 1. 两个项目的定位
    
    | 维度 | 本项目 | `android-testing-platform` |
    | --- | --- | --- |
    | 主要目标 | Web 页面质量测试、Windows EXE 静态安全分析和 GUI 动态探索 | Android APK 的 UI 状态化探索测试与教学 |
    | 被测对象 | `http/https` URL、Windows `.exe` | 本地 `.apk`、USB 真机或 Android 模拟器 |
    | 动态自动化技术 | Playwright（Web）；pywinauto/UI Automation（Windows） | adb + uiautomator2/openatx |
    | 架构形态 | Next.js 前端 + FastAPI API + SQLite + 本地/远端 Windows Worker | FastAPI + Jinja2 + SQLite 的单机一体化应用 |
    | 测试策略 | 有限控件遍历；Windows 侧顺序选取候选控件 | 随机、DFS、BFS 状态空间探索；可插拔算法和性质 |
    | 主要问题发现 | Web JS/控制台/网络/HTTP 5xx；EXE 静态风险和运行观察 | 目标 App `FATAL EXCEPTION` 崩溃、性质断言违反 |
    | 可复现性 | Web 保存步骤；Windows Worker 保存运行事件 | 为每个事件保存 selector、坐标、状态、截图与 XML，并提供错误重放 |
    
    ## 2. `android-testing-platform` 的架构与实现
    
    ### 2.1 分层结构
    
    ```text
    浏览器（Jinja2 页面，任务配置/实时详情/报告）
                        │ 表单与轮询
    FastAPI 路由层（任务、暂停/恢复/停止、误报、重放）
                        │ 后台任务
    Android 测试编排器（runner）
       ├── 设备适配层：adb + uiautomator2
       ├── 状态层：UI XML 解析、规范化、状态哈希、状态图
       ├── 动作层：候选控件与 click/input/swipe/back 等动作
       ├── 算法层：random / DFS / BFS / 外部算法插件
       ├── 性质层：外部性质插件与断言执行协议
       └── 报告/重放层：HTML、截图/XML、错误序列、误报规则
                        │
    SQLite（tasks / events / errors / replays / diagnostics）+ 文件产物
                        │
    Android 真机或模拟器（adb / uiautomator2）
    ```
    
    核心实现在 `android-testing-platform/source_code/platform_code/`：
    
    - `main.py`：HTML 页面、任务创建、实时状态接口、暂停/恢复/停止、误报标记与重放入口；测试本身通过 FastAPI `BackgroundTasks` 在同一进程执行。
    - `runner.py`：单个测试任务的主循环；安装 APK、按测试用例重置环境、选择普通探索或性质执行、记录事件和错误。
    - `device.py`：设备边界。使用 adb 安装 APK、清数据、清 logcat、启动/停止 App；使用 uiautomator2 读取 XML、截图、执行 UI 动作、等待页面稳定、检测目标包崩溃。
    - `state.py`：将 UI XML 转为树，保留控件语义和层级、忽略坐标等易变字段，替换时间/数字/UUID/URL 等动态文本，再以 SHA-256 前缀计算状态哈希。
    - `actions.py`：从可见 UI 节点生成动作，保存 selector、bounds 和坐标；过滤系统栏和缺少语义的噪声节点。
    - `algorithms.py`：维护状态图和动作覆盖计数，内置 random/DFS/BFS，并从 `plugins/algorithms/*.py` 动态加载 `Explorer` 子类。
    - `properties.py`：从 `plugins/properties/*.py` 动态加载 `test_*` 函数；通过受控 `PropertyContext` 提供 `tap`、`set_text`、`require_*`、`final_assert_*` 等操作。
    - `reports.py`、`replay.py`、`false_positives.py`：生成任务/错误 HTML，按事件序列重放，并以规则抑制已确认误报。
    
    ### 2.2 任务运行流程
    
    1. 用户输入设备序列号、APK 路径、用例数、每例事件上限、算法、随机种子、动作权重及性质概率。
    2. 平台通过 adb 安装 APK，并借助 `aapt`、`aapt2` 或 `apkanalyzer` 解析包名。
    3. 每个用例先强制停止 App、清除应用数据和 logcat、启动 App、自动允许权限，再等待 UI 状态连续稳定。
    4. 平台读取 UI XML，计算规范化状态哈希，生成可执行候选动作；按配置选择普通探索或性质插件。
    5. 每个动作后至少间隔一秒、等待稳定、保存截图/XML/前后状态哈希和事件元数据，并更新状态图。
    6. 从 logcat 识别目标包的 `FATAL EXCEPTION`；性质最终断言失败则记录非崩溃错误。错误按特征去重。
    7. 未被误报规则抑制的崩溃/性质错误会终止当前用例；结束后生成总报告与每个错误的独立报告。
    
    ### 2.3 已具备的功能
    
    1. **Android 环境与 APK 管理**：指定设备，校验/安装 APK，解析包名，应用重置与权限自动允许。
    2. **真实设备 UI 自动化**：支持 click、long click、输入、滑动、返回和系统恢复动作。
    3. **稳定性控制**：操作最小时间间隔与“连续多个相同状态哈希”的 UI 稳定等待。
    4. **状态空间探索**：随机、DFS、BFS；状态图、访问次数、动作覆盖计数以及探索决策诊断。
    5. **可扩展教学机制**：学生可在插件目录添加探索算法和性质函数，插件无法直接绕过平台的事件记录接口。
    6. **性质测试**：前置条件不满足和中间步骤不完整不记为错误；只有最后 `final_assert_*` 失败才是性质违反。
    7. **错误检测与去重**：检测目标 App 崩溃和性质违反，以异常首栈帧或性质/页面特征形成指纹。
    8. **证据与报告**：逐步截图、原始 UI XML、事件日志、状态哈希、决策日志、任务总报告和错误报告。
    9. **误报与重放**：可创建匹配指纹或错误类型的误报规则；重放优先使用 selector，坐标作为降级策略。
    10. **任务控制**：本地运行中的任务可暂停、恢复或停止；同一设备的并发约束在规格中定义。
    
    ## 3. 本项目的现有架构与功能
    
    ```text
    Next.js + Tailwind 前端
              │ REST API / 轮询
    FastAPI 后端 + SQLite
       ├── Web 测试：后台任务 → Playwright runner
       ├── Windows 软件任务：上传 EXE → 静态分析 + Worker 租约队列
       ├── 报告服务：HTML / JSON / 截图产物
       └── 可选 AI 分析
              │
      Windows Worker（独立交互式桌面）→ pywinauto/UIA → 事件和截图回传
    ```
    
    现有实现的关键能力如下：
    
    - Web 测试任务可创建、启动、重试、查询、查看报告和下载产物。Playwright 对同源页面进行有限探索，填写输入框、操作复选框/下拉框/按钮，并收集 JavaScript、控制台、网络、HTTP 5xx 与操作异常。
    - Windows 软件测试支持 EXE 上传、SHA-256、200 MB 上限、后台静态分析、任务租约、心跳、事件/截图上传及完成回传。Windows Worker 在交互式桌面用 pywinauto 探索安装器和应用控件。
    - 静态分析由 `tester/software/` 协调依赖扫描、capa/DIE 等工具适配结果；运行时行为和崩溃观察由 Windows Worker 产生。
    - 统一报告在 `reports/generator.py` 生成；可选 LLM 分析位于 `ai/analyzer.py`。
    
    ## 4. 功能差异与覆盖关系
    
    | 能力 | 本项目当前状态 | Android 参照项目状态 | 最终本项目要求 |
    | --- | --- | --- | --- |
    | Android 设备发现/选择 | 缺失 | 输入 adb 设备序列号 | 必须新增，最好提供 `adb devices` 列表和刷新 |
    | APK 上传或路径管理 | 缺失 | 输入本地 APK 路径 | 必须新增；建议支持受控上传，并保留可信本地路径模式 |
    | APK 安装、包名解析、清数据 | 缺失 | 已实现 | 必须新增 |
    | adb/uiautomator2 设备控制 | 缺失 | 已实现 | 必须新增独立 Android adapter/worker |
    | Android UI 状态规范化 | 缺失 | XML 树、动态值处理、哈希 | 必须新增 |
    | Android 动作与探索算法 | 缺失 | random/DFS/BFS、插件 | 必须新增并保留插件接口 |
    | 性质测试 | 缺失 | 受控 `PropertyContext`、插件 | 必须新增 |
    | Android 崩溃检测 | 缺失 | 解析目标包 logcat | 必须新增；宜增加 ANR/Native crash 扩展 |
    | Android 错误去重 | Web/Windows 各有结果但无 Android 指纹模型 | 崩溃和性质指纹 | 必须新增 Android 特有指纹 |
    | 事件截图与 UI XML | Web/Windows 已保存截图/事件 | 截图、XML、状态/坐标均保存 | 必须新增 XML 与 Android 事件字段 |
    | 错误重放 | 当前没有统一的错误重放闭环 | 已实现基础重放 | 必须新增，且作为跨测试类型的公共能力演进 |
    | 误报管理 | 缺失 | 规则抑制 | 必须新增，优先设计为通用 findings 规则 |
    | 暂停/恢复/停止 | Web 只有启动/重试；Worker 由租约处理 | 已实现进程内控制 | Android 必须支持；建议抽象为任务取消/控制机制 |
    | 分布式执行 | Windows 有 Worker 租约模型 | 单机 BackgroundTasks | 本项目应采用既有 Worker 模型，以便同机多设备和隔离 |
    | 前端与 API | React API 前端，适合扩展 | Jinja2 单页原型 | 复用本项目 Next.js，不迁移 Jinja2 页面 |
    | HTML 报告与 AI 分析 | 已有统一报告和可选 AI | 具备 Android 专用报告 | 复用报告框架，增加 Android 证据渲染和 AI 输入适配 |
    
    ## 5. 各自优劣
    
    ### 本项目的优势
    
    - 已有多测试类型的 FastAPI API、Next.js 前端、任务状态、产物访问及统一报告基础，产品化边界比单机原型更清晰。
    - Windows 软件测试已经实现上传校验、Worker 领取、租约、心跳和产物回传，可直接作为 Android 远程执行的可靠调度范式。
    - Web 和 Windows 安全检测能力更广，且具备静态分析与可选 AI 分析，不局限于功能测试。
    - API/前端分离使 Android 能力可被网页、自动化脚本或未来 CI 调用。
    
    ### 本项目的不足
    
    - 当前没有 Android 测试域模型、设备生命周期、APK 管理、XML 状态模型、Android 崩溃采集或重放机制，不能执行 Android 测试。
    - 动态探索偏顺序控件遍历，尚没有可配置算法、状态图、覆盖策略或教学型插件机制。
    - 误报规则、跨类型 finding 指纹、任务暂停/取消与错误重放尚未沉淀为平台公共能力。
    - 当前任务表的 `url` 为中心，无法自然表达 Android 的设备、APK、算法和用例配置，直接硬塞字段会使领域模型混乱。
    
    ### `android-testing-platform` 的优势
    
    - Android 测试闭环完整，且细节贴近真实设备：安装、重置、权限、稳定等待、目标包保护、logcat 崩溃、证据保存和重放均有实现。
    - 状态哈希避免 UI 的坐标、时间、计数等易变信息导致状态爆炸；DFS/BFS 同时结合历史覆盖计数，优于简单按界面顺序点击。
    - 性质插件的“前置条件/不完整/最终断言”语义清晰，适合作为教学和扩展机制。
    - 错误报告和误报规则将“发现—人工确认—抑制—继续探索”串成闭环。
    
    ### `android-testing-platform` 的局限
    
    - 任务依赖 FastAPI 进程内 `BackgroundTasks` 与内存控制对象；服务重启会丢失运行控制，无法横向扩展，也不适合长时间/多设备调度。
    - SQLite 虽设置 WAL，但没有实际的设备锁/租约实现；同设备单任务是规格要求，代码层仍需强制保障。
    - UI 动作实现较粗：滑动固定坐标、输入固定文本、权限按钮依赖中英文正则、崩溃只识别 `FATAL EXCEPTION`，设备/系统/应用差异下脆弱。
    - 动态加载本地 Python 插件等同执行本机代码，仅适用于受信任的教学环境；不适用于多租户或不可信用户。
    - 重放对 selector 的“优先定位”在当前 `DeviceAdapter.perform` 中没有完整落实，实际主要按记录坐标执行；性质违反的最终一致性也没有完整验证。
    - 简单 HTML/Jinja2 前端与 form 路由易于教学，但不利于本项目已有 SPA 的统一体验、细粒度 API 和异步 Worker 观察。
    
    ## 6. 推荐的目标架构
    
    不要将 `android-testing-platform/source_code` 原样嵌入本项目。建议以其领域能力为蓝本，以本项目的 API、前端、报告和 Worker 协议为骨架：
    
    ```text
    Next.js 前端
      ├── Web 测试
      ├── Windows 软件测试
      └── Android 测试：设备、APK、算法、用例、动作权重、性质配置
                             │
    FastAPI 平台 API
      ├── 通用：任务、产物、报告、Finding、误报规则、重放、取消
      ├── Web domain：现有 Playwright runner
      ├── Software domain：现有 Windows Worker 租约队列
      └── Android domain：APK/设备/测试配置/Android Worker 租约队列
                             │
    Android Worker（Windows 或 Linux；每个 Worker 管理其可见 adb 设备）
      ├── ADB / aapt(aapt2/apkanalyzer)
      ├── uiautomator2
      ├── Android explorer：状态图、算法、性质、崩溃检测
      └── 上传事件、截图、XML、logcat、重放结果
                             │
    Android 真机 / 模拟器
    ```
    
    ### 6.1 应复用的现有模块
    
    - **任务调度协议**：沿用 `backend/app/software_tests.py` 的 claim、租约、heartbeat、事件、产物上传和 complete 设计，为 Android 建立同构接口。
    - **前端外壳**：在 `frontend/app/page.tsx` 增加 Android 任务创建和详情视图，保持现有轮询/报告跳转体验。
    - **报告和 AI**：扩展 `reports/generator.py` 与 `ai/analyzer.py`，把 Android 事件、截图、XML、logcat、状态图与 replay 结果纳入统一结果。
    - **安全边界**：沿用文件大小、文件名规范化、路径边界校验、Worker Token；APK 不应在 API 服务上直接执行。
    
    ### 6.2 应新增而非复用的模块
    
    建议新增以下边界清晰的目录/模块：
    
    ```text
    backend/app/android_tests.py           # Android 任务 API、数据库、Worker 协议
    tester/android/device.py               # adb/uiautomator2 适配层
    tester/android/state.py                # XML 规范化、状态哈希
    tester/android/actions.py              # Android 动作与定位/回退
    tester/android/algorithms.py           # random/DFS/BFS 与插件契约
    tester/android/properties.py           # 受控性质执行上下文
    tester/android/explorer.py             # 测试用例主循环、状态图、错误发现
    tester/android/replay.py               # Android 错误重放和一致性判断
    android_worker/worker.py               # 领取 Android 任务的独立 Worker
    ```
    
    数据库不应强行改写当前 Web `tasks` 表。可新增 `android_test_jobs`、`android_test_events`、`android_findings`、`android_replays`、`false_positive_rules` 等表；若后续确需统一视图，再抽象一个通用 `test_jobs`/`findings` 聚合层。
    
    ## 7. 最终实现必须包含的 Android 功能清单
    
    以下清单以 `android-testing-platform` 的第一版能力为最低基线；标记“增强”的条目是在保留原能力基础上，因纳入本项目而应补足的工程化要求。
    
    ### P0：可用的 Android 测试闭环
    
    - [ ] 创建 Android 任务：设备序列号、APK、用例数、单用例事件上限、随机种子、算法、动作权重、性质开关/概率、稳定等待参数。
    - [ ] 发现并校验 adb 设备状态；同一设备有且仅有一个运行任务。
    - [ ] 校验 APK，解析包名，安装/覆盖安装；每个用例执行停止、清数据、清 logcat、启动和权限处理。
    - [ ] 使用 uiautomator2 获取 UI XML、截图、前台包名并执行 click、long click、input、swipe、back、restart。
    - [ ] UI 稳定等待、最小动作间隔、离开目标包后的恢复。
    - [ ] XML 规范化状态哈希及状态图；支持 random、DFS、BFS。
    - [ ] 在每一步持久化动作、selector、bounds/坐标、前后状态哈希、截图、原始 XML、时间戳和系统恢复动作。
    - [ ] 检测目标包 `FATAL EXCEPTION`，记录完整相关 logcat、异常特征和首个应用栈帧。
    - [ ] 生成任务总报告和每个错误的独立报告，报告可查看截图、动作序列、状态统计和崩溃详情。
    
    ### P1：教学与质量闭环
    
    - [ ] 算法插件：受控 `Explorer` 契约、插件发现、错误隔离和版本/来源记录。
    - [ ] 性质插件：`require_*`、受控动作、`final_assert_*`、执行次数统计；明确“不适用/不完整/失败”的语义。
    - [ ] 误报规则：标记、规则匹配、`suppressed` 状态、继续探索行为和审计记录。
    - [ ] 重放：从完整事件序列重新准备应用，优先用 selector 定位，坐标降级，判断并显示“可复现/不可复现/环境失败”。
    - [ ] 实时任务进度、最近事件、错误、算法决策日志；支持取消、暂停和恢复。
    - [ ] Android finding 去重：崩溃以异常类型+首应用栈帧，性质以性质 ID+最终断言+状态哈希；跨任务保留发生次数。
    
    ### P2：纳入本项目后必须补强的工程能力
    
    - [ ] Android Worker 租约、心跳、设备能力注册和断线恢复，避免依赖 API 进程内后台任务。
    - [ ] Worker 与设备锁：任务领取时原子绑定 `worker_id + device_id`，超时后安全释放并清理应用状态。
    - [ ] API 鉴权和产物权限校验；APK 上传大小/哈希/路径控制，禁止任意服务器路径作为不可信输入。
    - [ ] Android 任务失败分类：设备离线、adb 失败、安装失败、包名解析失败、UI 自动化失败、App 崩溃、超时、取消。
    - [ ] 报告将 XML、logcat 和截图按产物权限暴露；对日志和 AI 输入进行脱敏。
    - [ ] 明确插件信任模型：教学单机可本地加载；多用户场景需禁用、签名审核或在隔离环境执行。
    - [ ] 增强崩溃和稳定性检测：ANR、native tombstone（可选）、权限/系统弹窗多语言处理、可配置滑动方向和输入数据集。
    
    ## 8. 建议实施顺序
    
    1. **先建 Android 任务域和 Worker 协议**：数据库、APK 存储、设备注册/锁、claim/heartbeat/事件/产物 API；这是避免后续单机实现返工的关键。
    2. **实现最小 Android Worker**：adb 安装与重置、uiautomator2 截图/XML、随机 click/input/back、状态持久化、崩溃采集和报告。
    3. **接入前端与统一结果**：新增 Android 任务表单、详情实时视图、报告链接和产物预览。
    4. **加入状态图和 BFS/DFS**：保持 `random` 为回归基线，增加算法配置、诊断和覆盖统计。
    5. **加入性质插件、误报与重放**：先在受信任本地插件条件下完成教学闭环，再评估隔离执行。
    6. **完成可靠性与安全加固**：设备锁、取消恢复、Worker 断线、APK/产物访问控制、自动化测试和真实设备回归。
    
    ## 9. 验收标准
    
    最终实现完成时，应能在本项目的前端中选择一台 adb 可见的真机或模拟器，提交 APK 和测试配置；Android Worker 成功领取任务并安装/重置 App；平台在多用例中执行 random/DFS/BFS 探索并保存 XML、截图和完整事件；检测到目标 App 崩溃或性质违反时生成可访问报告；用户可以将错误标为误报或发起重放；同一设备不会被两个任务同时操作；Web 和 Windows EXE 的既有能力不受影响。
    
    ## 10. 主要依据
    
    - Android 功能规格、边界与验收语义：`android-testing-platform/source_code/SPEC.md`。
    - Android Web 路由与任务控制：`android-testing-platform/source_code/platform_code/main.py`、`control.py`、`database.py`。
    - Android 设备、状态、动作、算法和性质实现：`android-testing-platform/source_code/platform_code/device.py`、`state.py`、`actions.py`、`algorithms.py`、`properties.py`。
    - 本项目 API、软件 Worker 及报告实现：`backend/app/main.py`、`backend/app/software_tests.py`、`windows_worker/worker.py`、`tester/runner.py`、`reports/generator.py`。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Item ANDROID_PLATFORM_ARCHITECTURE_COMPARISON.md | Select-Object Name,Length,LastWriteTime; rg -n "''^#|''^##|''^- '"\\[ \\]\" ANDROID_PLATFORM_ARCHITECTURE_COMPARISON.md; git diff --check -- ANDROID_PLATFORM_ARCHITECTURE_COMPARISON.md; git status --short"
    status: Failed · exit 1
      
      1:# Android Testing Platform 架构与能力对比分析
      3:## 结论摘要
      9:## 1. 两个项目的定位
      21:## 2. `android-testing-platform` 的架构与实现
      23:### 2.1 分层结构
      54:### 2.2 任务运行流程
      64:### 2.3 已具备的功能
      77:## 3. 本项目的现有架构与功能
      98:## 4. 功能差异与覆盖关系
      119:## 5. 各自优劣
      121:### 本项目的优势
      128:### 本项目的不足
      135:### `android-testing-platform` 的优势
      142:### `android-testing-platform` 的局限
      151:## 6. 推荐的目标架构
      176:### 6.1 应复用的现有模块
      183:### 6.2 应新增而非复用的模块
      201:## 7. 最终实现必须包含的 Android 功能清单
      205:### P0：可用的 Android 测试闭环
      207:- [ ] 创建 Android 任务：设备序列号、APK、用例数、单用例事件上限、随机种子、算法、动作权重、性质开关/概率、稳定等待参数。
      208:- [ ] 发现并校验 adb 设备状态；同一设备有且仅有一个运行任务。
      209:- [ ] 校验 APK，解析包名，安装/覆盖安装；每个用例执行停止、清数据、清 logcat、启动和权限处理。
      210:- [ ] 使用 uiautomator2 获取 UI XML、截图、前台包名并执行 click、long click、input、swipe、back、restart。
      211:- [ ] UI 稳定等待、最小动作间隔、离开目标包后的恢复。
      212:- [ ] XML 规范化状态哈希及状态图；支持 random、DFS、BFS。
      213:- [ ] 在每一步持久化动作、selector、bounds/坐标、前后状态哈希、截图、原始 XML、时间戳和系统恢复动作。
      214:- [ ] 检测目标包 `FATAL EXCEPTION`，记录完整相关 logcat、异常特征和首个应用栈帧。
      215:- [ ] 生成任务总报告和每个错误的独立报告，报告可查看截图、动作序列、状态统计和崩溃详情。
      217:### P1：教学与质量闭环
      219:- [ ] 算法插件：受控 `Explorer` 契约、插件发现、错误隔离和版本/来源记录。
      220:- [ ] 性质插件：`require_*`、受控动作、`final_assert_*`、执行次数统计；明确“不适用/不完整/失败”的语义。
      221:- [ ] 误报规则：标记、规则匹配、`suppressed` 状态、继续探索行为和审计记录。
      222:- [ ] 重放：从完整事件序列重新准备应用，优先用 selector 定位，坐标降级，判断并显示“可复现/不可复现/环境失败”。
      223:- [ ] 实时任务进度、最近事件、错误、算法决策日志；支持取消、暂停和恢复。
      224:- [ ] Android finding 去重：崩溃以异常类型+首应用栈帧，性质以性质 ID+最终断言+状态哈希；跨任务保留发生次数。
      226:### P2：纳入本项目后必须补强的工程能力
      228:- [ ] Android Worker 租约、心跳、设备能力注册和断线恢复，避免依赖 API 进程内后台任务。
      229:- [ ] Worker 与设备锁：任务领取时原子绑定 `worker_id + device_id`，超时后安全释放并清理应用状态。
      230:- [ ] API 鉴权和产物权限校验；APK 上传大小/哈希/路径控制，禁止任意服务器路径作为不可信输入。
      231:- [ ] Android 任务失败分类：设备离线、adb 失败、安装失败、包名解析失败、UI 自动化失败、App 崩溃、超时、取消。
      232:- [ ] 报告将 XML、logcat 和截图按产物权限暴露；对日志和 AI 输入进行脱敏。
      233:- [ ] 明确插件信任模型：教学单机可本地加载；多用户场景需禁用、签名审核或在隔离环境执行。
      234:- [ ] 增强崩溃和稳定性检测：ANR、native tombstone（可选）、权限/系统弹窗多语言处理、可配置滑动方向和输入数据集。
      236:## 8. 建议实施顺序
      245:## 9. 验收标准
      249:## 10. 主要依据
      Name                                        Length LastWriteTime
      ----                                        ------ -------------
      ANDROID_PLATFORM_ARCHITECTURE_COMPARISON.md  20401 2026/9/15 11:01:21
      git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the spelling of the name, or if a path was included, verify
       that the path is correct and try again.
      At line:2 char:166
      + ... ##|^- \[ \]" ANDROID_PLATFORM_ARCHITECTURE_COMPARISON.md; git diff -- ...
      +                                                               ~~~
          + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
          + FullyQualifiedErrorId : CommandNotFoundException
      
      git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the spelling of the name, or if a path was included, verify
       that the path is correct and try again.
      At line:2 char:231
      + ... f --check -- ANDROID_PLATFORM_ARCHITECTURE_COMPARISON.md; git status  ...
      +                                                               ~~~
          + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
          + FullyQualifiedErrorId : CommandNotFoundException
      
      
      

## Assistant

已输出完整分析报告：

[ANDROID_PLATFORM_ARCHITECTURE_COMPARISON.md](D:\download\software_safety\ANDROID_PLATFORM_ARCHITECTURE_COMPARISON.md)

包含架构、功能、差异、优劣、目标架构、必需功能清单、实施顺序与验收标准。

## User

将android-testing-platform中的项目功能融入到本项目中来，实现用户可选择url exe .apk三种可选功能，可复用函数和功能不必重复写，将修改步骤逐步列出，然后逐步实现，每步实现后向我确认，项目实现后需要列出一个android-testing-platform中相似的md文档作为项目功能介绍和运行参照

## Assistant

我会按“先统一任务模型，再接入 Android Worker，最后前端与文档”的顺序推进。第一步先检查现有 API/数据库/前端类型约束，确定最小改动边界，然后只实现三种任务类型的统一建模并停下来向你确认。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -Encoding utf8 backend\\app\\schemas.py; Get-Content -Encoding utf8 backend\\app\\db.py; Get-Content -Encoding utf8 backend\\app\\main.py; Get-Content -Encoding utf8 frontend\\app\\page.tsx; Get-Content -Encoding utf8 frontend\\app\\layout.tsx; Get-Content -Encoding utf8 frontend\\app\\globals.css"
    status: Completed · exit 0
      from datetime import datetime
      from typing import Literal
      
      from pydantic import AnyHttpUrl, BaseModel, ConfigDict
      
      
      TaskStatus = Literal["pending", "running", "completed", "failed"]
      TaskType = Literal["web", "software"]
      
      
      class TaskCreate(BaseModel):
          url: AnyHttpUrl
          test_type: TaskType = "web"
      
      
      class TaskResponse(BaseModel):
          model_config = ConfigDict(from_attributes=True)
      
          id: int
          url: str
          test_type: TaskType = "web"
          status: TaskStatus
          error_message: str | None = None
          report_path: str | None = None
          artifacts_path: str | None = None
          errors_path: str | None = None
          error_count: int = 0
          created_at: datetime
          updated_at: datetime
      from datetime import datetime, timezone
      from pathlib import Path
      import sqlite3
      from typing import Any
      
      
      BACKEND_ROOT = Path(__file__).resolve().parents[1]
      DATABASE_PATH = BACKEND_ROOT / "data" / "app.sqlite3"
      
      
      def utc_now() -> str:
          return datetime.now(timezone.utc).isoformat()
      
      
      def get_connection() -> sqlite3.Connection:
          DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
          connection = sqlite3.connect(DATABASE_PATH)
          connection.row_factory = sqlite3.Row
          return connection
      
      
      def init_db() -> None:
          with get_connection() as connection:
              connection.execute(
                  """
                  CREATE TABLE IF NOT EXISTS test_tasks (
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      url TEXT NOT NULL,
                      test_type TEXT NOT NULL DEFAULT 'web',
                      status TEXT NOT NULL DEFAULT 'pending',
                      error_message TEXT,
                      report_path TEXT,
                      errors_path TEXT,
                      error_count INTEGER NOT NULL DEFAULT 0,
                      created_at TEXT NOT NULL,
                      updated_at TEXT NOT NULL
                  )
                  """
              )
              columns = {
                  row["name"]
                  for row in connection.execute("PRAGMA table_info(test_tasks)").fetchall()
              }
              if "artifacts_path" not in columns:
                  connection.execute(
                      "ALTER TABLE test_tasks ADD COLUMN artifacts_path TEXT"
                  )
              if "errors_path" not in columns:
                  connection.execute(
                      "ALTER TABLE test_tasks ADD COLUMN errors_path TEXT"
                  )
              if "error_count" not in columns:
                  connection.execute(
                      "ALTER TABLE test_tasks ADD COLUMN error_count INTEGER NOT NULL DEFAULT 0"
                  )
              if "test_type" not in columns:
                  connection.execute("ALTER TABLE test_tasks ADD COLUMN test_type TEXT NOT NULL DEFAULT 'web'")
      
      
      def recover_interrupted_tasks() -> None:
          with get_connection() as connection:
              connection.execute(
                  "UPDATE test_tasks SET status = 'failed', error_message = ?, updated_at = ? WHERE status = 'running'",
                  ("后端已重启，请重试测试。", utc_now()),
              )
      
      
      def create_task(url: str, test_type: str = "web") -> dict[str, Any]:
          timestamp = utc_now()
          with get_connection() as connection:
              cursor = connection.execute(
                  """
                  INSERT INTO test_tasks (url, test_type, status, created_at, updated_at)
                  VALUES (?, ?, 'pending', ?, ?)
                  """,
                  (url, test_type, timestamp, timestamp),
              )
              task_id = cursor.lastrowid
      
          task = get_task(task_id)
          if task is None:
              raise RuntimeError("Created task could not be loaded")
          return task
      
      
      def update_task(
          task_id: int,
          *,
          status: str,
          error_message: str | None = None,
          artifacts_path: str | None = None,
          report_path: str | None = None,
          errors_path: str | None = None,
          error_count: int | None = None,
      ) -> dict[str, Any] | None:
          fields = ["status = ?", "updated_at = ?"]
          values: list[Any] = [status, utc_now()]
      
          fields.extend(
              [
                  "error_message = ?",
                  "artifacts_path = ?",
                  "report_path = ?",
                  "errors_path = ?",
                  "error_count = COALESCE(?, error_count)",
              ]
          )
          values.extend(
              [error_message, artifacts_path, report_path, errors_path, error_count]
          )
      
          values.append(task_id)
          with get_connection() as connection:
              connection.execute(
                  f"UPDATE test_tasks SET {', '.join(fields)} WHERE id = ?",
                  values,
              )
          return get_task(task_id)
      
      
      def get_task(task_id: int) -> dict[str, Any] | None:
          with get_connection() as connection:
              row = connection.execute(
                  "SELECT * FROM test_tasks WHERE id = ?", (task_id,)
              ).fetchone()
          return dict(row) if row else None
      
      
      def list_tasks(limit: int = 20) -> list[dict[str, Any]]:
          with get_connection() as connection:
              rows = connection.execute(
                  """
                  SELECT * FROM test_tasks
                  ORDER BY created_at DESC
                  LIMIT ?
                  """,
                  (limit,),
              ).fetchall()
          return [dict(row) for row in rows]
      from contextlib import asynccontextmanager
      import json
      import os
      from pathlib import Path
      
      from fastapi import BackgroundTasks, FastAPI, HTTPException, Query, UploadFile, File, status
      from fastapi.middleware.cors import CORSMiddleware
      from fastapi.responses import FileResponse
      
      from reports.generator import generate_report
      from ai.analyzer import analyze_artifacts
      from .db import create_task, get_task, init_db, list_tasks, recover_interrupted_tasks, update_task
      from .schemas import TaskCreate, TaskResponse
      from .software_tests import init_software_test_db, router as software_tests_router
      
      
      @asynccontextmanager
      async def lifespan(_: FastAPI):
          init_db()
          init_software_test_db()
          recover_interrupted_tasks()
          yield
      
      
      app = FastAPI(
          title="AI Web Test Lab API",
          version="0.1.0",
          description="Local MVP API for AI-assisted web automation testing.",
          lifespan=lifespan,
      )
      
      app.add_middleware(
          CORSMiddleware,
          allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
          allow_credentials=True,
          allow_methods=["*"],
          allow_headers=["*"],
      )
      
      app.include_router(software_tests_router)
      
      
      @app.get("/health")
      def health_check() -> dict[str, str]:
          return {"status": "ok", "service": "backend"}
      
      
      @app.get("/api/ai/status")
      def get_ai_status() -> dict:
          enabled = os.getenv("AI_ENABLED", "true").lower() in {"true", "1", "yes"}
          return {"enabled": enabled, "configured": enabled and bool(os.getenv("AI_API_KEY")), "model": os.getenv("AI_MODEL", "deepseek-chat")}
      
      
      @app.post(
          "/api/tasks",
          response_model=TaskResponse,
          status_code=status.HTTP_201_CREATED,
      )
      def create_test_task(payload: TaskCreate) -> TaskResponse:
          if payload.test_type != "web":
              raise HTTPException(status_code=400, detail="software 任务请使用文件上传接口")
          task = create_task(str(payload.url), "web")
          return task
      
      
      @app.post("/api/software-tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
      async def create_software_task(file: UploadFile = File(...)) -> TaskResponse:
          filename = Path(file.filename or "").name
          if Path(filename).suffix.lower() not in {".exe", ".msi"}:
              raise HTTPException(status_code=400, detail="仅支持 .exe 或 .msi 文件")
          task = create_task(filename, "software")
          artifacts_dir = Path(__file__).resolve().parents[2] / "reports" / "runs" / str(task["id"])
          artifacts_dir.mkdir(parents=True, exist_ok=True)
          target = artifacts_dir / filename
          size = 0
          with target.open("wb") as output:
              while chunk := await file.read(1024 * 1024):
                  size += len(chunk)
                  if size > 200 * 1024 * 1024:
                      target.unlink(missing_ok=True)
                      raise HTTPException(status_code=413, detail="文件不能超过 200 MB")
                  output.write(chunk)
          updated = update_task(task["id"], status="pending", artifacts_path=str(artifacts_dir))
          return updated or task
      
      
      def execute_task(task_id: int, url: str, test_type: str = "web") -> None:
          try:
              if test_type == "software":
                  from tester.software.software_engine import SoftwareSecurityEngine
                  artifacts_dir = Path(__file__).resolve().parents[2] / "reports" / "runs" / str(task_id)
                  target = artifacts_dir / Path(url).name
                  result = SoftwareSecurityEngine(str(target), artifacts_dir).run()
                  errors = [{"index": i + 1, "type": finding["category"], "message": finding["description"], "url": url} for i, finding in enumerate(result["findings"])]
                  (artifacts_dir / "errors.json").write_text(json.dumps(errors, ensure_ascii=False, indent=2), encoding="utf-8")
                  (artifacts_dir / "steps.json").write_text("[]", encoding="utf-8")
                  analyze_artifacts(url, artifacts_dir)
                  artifact_dir = artifacts_dir
                  error_count = len(errors)
              else:
                  from tester.runner import run_test
                  result = run_test(url=url, task_id=task_id, output_root=Path(__file__).resolve().parents[2] / "reports" / "runs")
                  analyze_artifacts(url, result.artifacts_dir)
                  artifact_dir = result.artifacts_dir
                  error_count = len(result.errors)
              report_path = generate_report(
                  task_id=task_id,
                  url=url,
                  artifacts_dir=artifact_dir,
              )
              update_task(
                  task_id,
                  status="completed",
                  artifacts_path=str(artifact_dir),
                  errors_path=str(artifact_dir / "errors.json"),
                  error_count=error_count,
                  report_path=str(report_path),
              )
          except Exception as exc:
              artifacts_dir = Path(__file__).resolve().parents[2] / "reports" / "runs" / str(
                  task_id
              )
              errors_path = artifacts_dir / "errors.json"
              error_count = 0
              if errors_path.exists():
                  try:
                      error_count = len(
                          json.loads(errors_path.read_text(encoding="utf-8"))
                      )
                  except (OSError, json.JSONDecodeError):
                      pass
              report_path = None
              if artifacts_dir.exists():
                  try:
                      analyze_artifacts(url, artifacts_dir)
                      report_path = generate_report(
                          task_id=task_id,
                          url=url,
                          artifacts_dir=artifacts_dir,
                          status="failed",
                      )
                  except Exception:
                      pass
              update_task(
                  task_id,
                  status="failed",
                  error_message=str(exc),
                  artifacts_path=str(artifacts_dir) if artifacts_dir.exists() else None,
                  errors_path=str(errors_path) if errors_path.exists() else None,
                  error_count=error_count,
                  report_path=str(report_path) if report_path else None,
              )
      
      
      @app.post(
          "/api/tasks/{task_id}/run",
          response_model=TaskResponse,
      )
      def run_test_task(task_id: int, background_tasks: BackgroundTasks) -> TaskResponse:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          if task["status"] == "running":
              raise HTTPException(
                  status_code=status.HTTP_409_CONFLICT,
                  detail="Test task is already running",
              )
          updated_task = update_task(
              task_id,
              status="running",
              error_message=None,
              artifacts_path=None,
              report_path=None,
              errors_path=None,
              error_count=0,
          )
          if updated_task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          background_tasks.add_task(execute_task, task_id, task["url"], task.get("test_type", "web"))
          return updated_task
      
      
      @app.get("/api/tasks", response_model=list[TaskResponse])
      def get_test_tasks(
          limit: int = Query(default=20, ge=1, le=100),
      ) -> list[TaskResponse]:
          return list_tasks(limit)
      
      
      @app.get("/api/tasks/{task_id}", response_model=TaskResponse)
      def get_test_task(task_id: int) -> TaskResponse:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          return task
      
      
      @app.get("/api/tasks/{task_id}/report")
      def get_test_report(task_id: int) -> FileResponse:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          report_path = task.get("report_path")
          if not report_path or not Path(report_path).is_file():
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test report is not available",
              )
          return FileResponse(
              report_path,
              media_type="text/html",
          )
      
      
      @app.get("/api/tasks/{task_id}/results")
      def get_test_results(task_id: int) -> dict:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(status_code=404, detail="Test task not found")
          result = {"task": task, "steps": [], "errors": [], "analysis": None}
          if task.get("artifacts_path"):
              for name in ("steps", "errors", "analysis"):
                  try:
                      value = json.loads(
                          (Path(task["artifacts_path"]) / f"{name}.json").read_text(encoding="utf-8")
                      )
                      if name == "analysis":
                          result[name] = value if isinstance(value, dict) else None
                      else:
                          result[name] = value if isinstance(value, list) else []
                  except (OSError, json.JSONDecodeError):
                      pass
              if task.get("test_type") == "software":
                  try:
                      result["software"] = json.loads((Path(task["artifacts_path"]) / "software_results.json").read_text(encoding="utf-8"))
                  except (OSError, json.JSONDecodeError):
                      result["software"] = None
          return result
      
      
      @app.get("/api/tasks/{task_id}/artifacts/{artifact_name:path}")
      def get_test_artifact(task_id: int, artifact_name: str) -> FileResponse:
          task = get_task(task_id)
          if task is None:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test task not found",
              )
          artifacts_path = task.get("artifacts_path")
          if not artifacts_path:
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test artifacts are not available",
              )
      
          artifacts_dir = Path(artifacts_path).resolve()
          requested_path = (artifacts_dir / artifact_name).resolve()
          if artifacts_dir not in requested_path.parents or not requested_path.is_file():
              raise HTTPException(
                  status_code=status.HTTP_404_NOT_FOUND,
                  detail="Test artifact not found",
              )
          return FileResponse(requested_path)
      "use client";
      
      import { FormEvent, useCallback, useEffect, useState } from "react";
      
      type TaskStatus = "pending" | "running" | "completed" | "failed";
      
      type SoftwareTest = {
        task_id: number; filename: string; sha256: string; file_size: number;
        max_actions: number; timeout_seconds: number;
        status: "queued" | "claimed" | "running" | "completed" | "failed";
        worker_id: string | null; error_message: string | null;
        analysis_status: "pending" | "running" | "completed" | "failed";
        analysis_error: string | null;
        analysis: { static_analysis?: Record<string, unknown>; dependency_scan?: Record<string, unknown>; findings?: Record<string, unknown>[] } | null;
        result: { actions_executed?: number; states_discovered?: number; stop_reason?: string; duration_seconds?: number } | null;
        events?: { id: number; event_type: string; message: string | null; payload: Record<string, unknown>; created_at: string }[];
      };
      
      type Task = {
        id: number;
        url: string;
        status: TaskStatus;
        error_message: string | null;
        report_path: string | null;
        artifacts_path: string | null;
        errors_path: string | null;
        error_count: number;
        created_at: string;
        updated_at: string;
        test_type: "web" | "software";
      };
      
      const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
      
      type TestResults = {
        task: Task;
        steps: { index: number; action: string; target: string; url: string; screenshot: string }[];
        errors: { index: number; type: string; message: string; url?: string }[];
        analysis: {
          status: string; model: string; summary: string; analyzed_error_count: number;
          bugs: { error_index: number; error_indices: number[]; title: string; severity: string; confidence: string; cause: string; evidence: string; reproduction_steps: string[]; recommendation: string }[];
        } | null;
        software?: {
          static_analysis?: Record<string, unknown>;
          dependency_scan?: Record<string, unknown>;
          dynamic_analysis?: Record<string, unknown>;
          crash_detection?: Record<string, unknown>;
          findings?: { id: string; category: string; severity: string; title: string; description: string; status: string }[];
        } | null;
      };
      
      const statusLabels: Record<TaskStatus, string> = {
        pending: "等待执行",
        running: "测试中",
        completed: "已完成",
        failed: "失败"
      };
      
      function formatDate(value: string) {
        return new Intl.DateTimeFormat("zh-CN", {
          dateStyle: "short",
          timeStyle: "short"
        }).format(new Date(value));
      }
      
      export default function HomePage() {
        const [url, setUrl] = useState("");
        const [testType, setTestType] = useState<"web" | "software">("web");
        const [softwareFile, setSoftwareFile] = useState<File | null>(null);
        const [maxActions, setMaxActions] = useState(50);
        const [timeoutSeconds, setTimeoutSeconds] = useState(300);
        const [softwareTest, setSoftwareTest] = useState<SoftwareTest | null>(null);
        const [softwareTasks, setSoftwareTasks] = useState<SoftwareTest[]>([]);
        const [tasks, setTasks] = useState<Task[]>([]);
        const [isLoading, setIsLoading] = useState(true);
        const [isSubmitting, setIsSubmitting] = useState(false);
        const [runningTaskId, setRunningTaskId] = useState<number | null>(null);
        const [isRefreshing, setIsRefreshing] = useState(false);
        const [message, setMessage] = useState("");
        const [results, setResults] = useState<TestResults | null>(null);
        const [activeTaskId, setActiveTaskId] = useState<number | null>(null);
        const [aiStatus, setAiStatus] = useState<{ configured: boolean; model: string } | null>(null);
      
        const showResults = useCallback(async (taskId: number) => {
          try {
            const response = await fetch(`${API_URL}/api/tasks/${taskId}/results`, { cache: "no-store" });
            if (!response.ok) throw new Error("无法加载测试结果");
            setResults(await response.json());
          } catch (error) {
            setMessage(error instanceof Error ? error.message : "无法加载测试结果");
          }
        }, []);
      
        const loadTasks = useCallback(async () => {
          setIsRefreshing(true);
          try {
            const [webResponse, softwareResponse] = await Promise.all([
              fetch(`${API_URL}/api/tasks`, { cache: "no-store" }),
              fetch(`${API_URL}/api/software-tests`, { cache: "no-store" })
            ]);
            if (!webResponse.ok || !softwareResponse.ok) {
              throw new Error("无法加载任务列表");
            }
            setTasks(await webResponse.json());
            setSoftwareTasks(await softwareResponse.json());
          } catch (error) {
            setMessage(error instanceof Error ? error.message : "无法连接后端服务");
          } finally {
            setIsLoading(false);
            setIsRefreshing(false);
          }
        }, []);
      
        useEffect(() => {
          void loadTasks();
          void fetch(`${API_URL}/api/ai/status`)
            .then((response) => response.ok ? response.json() : null)
            .then(setAiStatus)
            .catch(() => setAiStatus(null));
        }, [loadTasks]);
      
        useEffect(() => {
          const task = tasks.find((item) => item.id === activeTaskId);
          if (task && (task.status === "completed" || task.status === "failed")) {
            setActiveTaskId(null);
            setMessage(`任务 #${task.id} ${statusLabels[task.status]}，结果已展示在下方。`);
            void showResults(task.id);
          }
        }, [tasks, activeTaskId, showResults]);
      
        useEffect(() => {
          const intervalId = window.setInterval(() => {
            void loadTasks();
          }, 2500);
      
          return () => window.clearInterval(intervalId);
        }, [loadTasks]);
      
        useEffect(() => {
          if (!softwareTest || (softwareTest.status === "completed" && ["completed", "failed"].includes(softwareTest.analysis_status))) return;
          const intervalId = window.setInterval(async () => {
            try {
              const response = await fetch(`${API_URL}/api/software-tests/${softwareTest.task_id}`, { cache: "no-store" });
              if (!response.ok) throw new Error("无法加载软件测试结果");
              setSoftwareTest(await response.json());
            } catch (error) {
              setMessage(error instanceof Error ? error.message : "无法加载软件测试结果");
            }
          }, 2500);
          return () => window.clearInterval(intervalId);
        }, [softwareTest?.task_id, softwareTest?.status, softwareTest?.analysis_status]);
      
        async function handleSubmit(event: FormEvent<HTMLFormElement>) {
          event.preventDefault();
          setMessage("");
          setIsSubmitting(true);
      
          try {
            const request = testType === "software"
              ? (() => { const body = new FormData(); if (softwareFile) body.append("exe", softwareFile); body.append("max_actions", String(maxActions)); body.append("timeout_seconds", String(timeoutSeconds)); return fetch(`${API_URL}/api/software-tests`, { method: "POST", body }); })()
              : fetch(`${API_URL}/api/tasks`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ url }) });
            const response = await request;
            const result = await response.json();
            if (!response.ok) {
              const detail = Array.isArray(result.detail)
                ? "请输入有效的 http 或 https URL"
                : result.detail;
              throw new Error(detail || "创建任务失败");
            }
            setUrl("");
            setSoftwareFile(null);
            if (testType === "software") {
              setSoftwareTest(result);
              setSoftwareTasks((current) => [result, ...current]);
              setMessage(`软件测试任务 #${result.task_id} 已创建，静态分析已启动，正在等待 Windows Worker。`);
            } else {
              setTasks((current) => [result, ...current]);
              setMessage(`任务 #${result.id} 已创建。`);
              await startTask(result.id);
            }
          } catch (error) {
            setMessage(error instanceof Error ? error.message : "创建任务失败");
          } finally {
            setIsSubmitting(false);
          }
        }
      
        async function startTask(taskId: number) {
          setRunningTaskId(taskId);
          try {
            const response = await fetch(`${API_URL}/api/tasks/${taskId}/run`, {
              method: "POST"
            });
            const result = await response.json();
            if (!response.ok) {
              throw new Error(result.detail || "无法启动测试");
            }
            const task = result as Task;
            setResults(null);
            setActiveTaskId(task.id);
            setTasks((current) =>
              current.map((item) => (item.id === task.id ? task : item))
            );
            setMessage(`任务 #${taskId} 已开始执行。`);
          } catch (error) {
            setMessage(error instanceof Error ? error.message : "无法启动测试");
          } finally {
            setRunningTaskId(null);
          }
        }
      
        return (
          <main className="min-h-screen bg-mist text-ink">
            <div className="mx-auto flex min-h-screen w-full max-w-6xl flex-col px-6 py-8 lg:px-10">
              <header className="flex items-center justify-between border-b border-slate-200 pb-6">
                <div>
                  <p className="text-sm font-semibold uppercase tracking-[0.18em] text-signal">
                    Web Test Lab
                  </p>
                  <h1 className="mt-2 text-2xl font-semibold tracking-tight">
                    AI Web 自动化测试
                  </h1>
                </div>
                <span className="rounded-full border border-slate-300 bg-white px-3 py-1 text-xs text-slate-600">
                  MVP · 本地模式
                </span>
              </header>
      
              <section className="grid flex-1 items-start gap-12 py-16 lg:grid-cols-[1.1fr_0.9fr]">
                <div>
                  <p className="mb-4 text-sm font-medium text-slate-500">新建测试任务</p>
                  <h2 className="max-w-xl text-4xl font-semibold leading-tight tracking-tight">
                    让网站自己跑一遍，
                    <br />
                    自动记录测试结果。
                  </h2>
                  <p className="mt-6 max-w-lg text-base leading-7 text-slate-600">
                    输入一个网站地址，平台将探索页面交互、捕获运行时错误，并生成可以复现和修复的测试报告。
                  </p>
                  <p className="mt-3 text-sm text-slate-500">
                    最多探索 5 个同源页面。使用远程开源模型 API 分析，未配置或失败时使用规则；请仅测试获授权的网站，自动填写和点击可能改变网站数据。
                  </p>
                  {aiStatus && <p className="mt-3 text-sm text-slate-600">{aiStatus.configured ? `远程 AI 模型：${aiStatus.model} · 日志将发送至模型服务` : "远程 AI 尚未配置：请在后端设置 API Key，目前仍可测试并查看截图和错误。"}</p>}
      
                  <form className="mt-10 max-w-xl" onSubmit={handleSubmit}>
                    <div className="mb-5 flex gap-2"><button type="button" onClick={() => setTestType("web")} className={`border px-3 py-2 text-sm ${testType === "web" ? "border-signal bg-teal-50" : "border-slate-300"}`}>Web 网站测试</button><button type="button" onClick={() => setTestType("software")} className={`border px-3 py-2 text-sm ${testType === "software" ? "border-signal bg-teal-50" : "border-slate-300"}`}>Windows EXE 综合测试</button></div>
                    <label
                      className="mb-2 block text-sm font-medium text-slate-700"
                      htmlFor="target-url"
                    >
                      {testType === "web" ? "网站 URL" : "上传 EXE（自动完成静态分析与 GUI 探索）"}
                    </label>
                    <div className="flex flex-col gap-3 sm:flex-row">
                      {testType === "web" ? <input
                        id="target-url"
                        name="url"
                        type="url"
                        required
                        value={url}
                        onChange={(event) => setUrl(event.target.value)}
                        placeholder="https://the-internet.herokuapp.com/"
                        className="min-w-0 flex-1 border border-slate-300 bg-white px-4 py-3 text-sm outline-none transition focus:border-signal focus:ring-2 focus:ring-teal-100"
                      /> : <input type="file" accept=".exe" required={!softwareFile} onChange={(event) => setSoftwareFile(event.target.files?.[0] ?? null)} className="min-w-0 flex-1 border border-slate-300 bg-white px-4 py-3 text-sm" />}
                      <button
                        type="submit"
                        disabled={isSubmitting}
                        className="bg-signal px-5 py-3 text-sm font-semibold text-white transition hover:bg-teal-800 disabled:cursor-wait disabled:opacity-60"
                      >
                        {isSubmitting ? "启动中..." : "开始自动测试"}
                      </button>
                    </div>
                    {testType === "software" && <div className="mt-3 grid grid-cols-2 gap-3"><label className="text-sm text-slate-600">最大 GUI 操作数<input type="number" min={1} max={1000} value={maxActions} onChange={(event) => setMaxActions(Number(event.target.value))} className="mt-1 w-full border border-slate-300 px-3 py-2" /></label><label className="text-sm text-slate-600">GUI 超时秒数<input type="number" min={10} max={7200} value={timeoutSeconds} onChange={(event) => setTimeoutSeconds(Number(event.target.value))} className="mt-1 w-full border border-slate-300 px-3 py-2" /></label></div>}
                    {message && (
                      <p className="mt-3 text-sm text-slate-600" role="status">
                        {message}
                      </p>
                    )}
                  </form>
                </div>
      
                <div className="border border-slate-200 bg-white p-6 shadow-sm">
                  <div className="flex items-center justify-between border-b border-slate-100 pb-4">
                    <span className="text-sm font-semibold">最近测试任务</span>
                    <button
                      type="button"
                      onClick={() => void loadTasks()}
                      disabled={isRefreshing}
                      className="text-xs text-signal hover:text-teal-800 disabled:cursor-wait disabled:opacity-50"
                    >
                      {isRefreshing ? "刷新中..." : "刷新"}
                    </button>
                  </div>
                  {isLoading ? (
                    <p className="py-8 text-sm text-slate-400">正在加载...</p>
                  ) : tasks.length === 0 && softwareTasks.length === 0 ? (
                    <p className="py-8 text-sm text-slate-400">还没有测试任务。</p>
                  ) : (
                    <ol className="divide-y divide-slate-100">
                      {softwareTasks.map((task) => (
                        <li key={`software-${task.task_id}`} className="py-5">
                          <div className="flex items-start gap-3"><span className="text-xs font-semibold text-signal">S#{task.task_id}</span><div className="min-w-0 flex-1"><p className="truncate text-sm text-slate-700">{task.filename}</p><p className="mt-1 text-xs text-slate-400">静态分析 {task.analysis_status} · GUI {task.status}</p></div><button type="button" onClick={async () => { const response = await fetch(`${API_URL}/api/software-tests/${task.task_id}`, { cache: "no-store" }); if (response.ok) setSoftwareTest(await response.json()); }} className="shrink-0 text-xs font-medium text-signal">查看结果</button></div>
                          {task.error_message && <p className="mt-2 text-xs text-red-600">{task.error_message}</p>}
                        </li>
                      ))}
                      {tasks.map((task) => (
                        <li key={task.id} className="py-5">
                          <div className="flex items-start gap-3">
                            <span className="text-xs font-semibold text-signal">
                              #{task.id}
                            </span>
                            <div className="min-w-0 flex-1">
                              <p className="truncate text-sm text-slate-700">
                                {task.url}
                              </p>
                              <p className="mt-1 text-xs text-slate-400">
                                {formatDate(task.created_at)}
                              </p>
                            </div>
                            <span className="shrink-0 text-xs text-slate-500">
                              {statusLabels[task.status]}
                            </span>
                          </div>
                          {task.status === "completed" && (
                            <p className="mt-2 text-xs text-slate-500">
                              发现 {task.error_count} 个错误
                            </p>
                          )}
                          {task.report_path && (
                            <a
                              href={`${API_URL}/api/tasks/${task.id}/report`}
                              target="_blank"
                              rel="noreferrer"
                              className="mt-3 inline-block text-xs font-medium text-signal hover:text-teal-800"
                            >
                              查看测试报告
                            </a>
                          )}
                          {(task.status === "pending" || task.status === "failed") && (
                            <button
                              type="button"
                              disabled={runningTaskId === task.id}
                              onClick={() => void startTask(task.id)}
                              className="mt-3 text-xs font-medium text-signal hover:text-teal-800 disabled:opacity-50"
                            >
                              {runningTaskId === task.id
                                ? "启动中..."
                                : task.status === "failed"
                                  ? "重试测试"
                                  : "开始测试"}
                            </button>
                          )}
                          {task.status === "failed" && task.error_message && (
                            <p className="mt-2 text-xs text-red-600">
                              {task.error_message}
                            </p>
                          )}
                        </li>
                      ))}
                    </ol>
                  )}
                </div>
              </section>
              {softwareTest && <section className="mb-12 border border-slate-200 bg-white p-6">
                <div className="flex justify-between gap-4"><div><h2 className="text-xl font-semibold">EXE 综合测试 #{softwareTest.task_id}</h2><p className="mt-2 break-all text-sm text-slate-600">{softwareTest.filename}</p></div><button type="button" onClick={() => setSoftwareTest(null)} className="text-sm text-slate-500">关闭</button></div>
                <div className="mt-4 grid gap-3 text-sm sm:grid-cols-3"><div className="border p-3"><span className="text-slate-500">静态分析</span><p className="mt-1 font-medium">{softwareTest.analysis_status}</p></div><div className="border p-3"><span className="text-slate-500">GUI 探索</span><p className="mt-1 font-medium">{softwareTest.status}</p></div><div className="border p-3"><span className="text-slate-500">Windows Worker</span><p className="mt-1">{softwareTest.worker_id ?? "等待领取"}</p></div></div>
                {softwareTest.analysis_error && <p className="mt-3 text-sm text-red-600">静态分析失败：{softwareTest.analysis_error}</p>}
                {softwareTest.error_message && <p className="mt-3 text-sm text-red-600">GUI 探索失败：{softwareTest.error_message}</p>}
                {softwareTest.analysis && <div className="mt-6 space-y-3"><h3 className="font-semibold">静态分析与依赖结果</h3><details open className="border p-3"><summary className="cursor-pointer">PE / 静态分析</summary><pre className="mt-2 max-h-80 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(softwareTest.analysis.static_analysis ?? {}, null, 2)}</pre></details><details className="border p-3"><summary className="cursor-pointer">依赖与漏洞</summary><pre className="mt-2 max-h-80 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(softwareTest.analysis.dependency_scan ?? {}, null, 2)}</pre></details><details className="border p-3"><summary className="cursor-pointer">发现项</summary><pre className="mt-2 max-h-80 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(softwareTest.analysis.findings ?? [], null, 2)}</pre></details></div>}
                {softwareTest.result && <div className="mt-6 border border-teal-100 bg-teal-50 p-4 text-sm"><h3 className="font-semibold">GUI 探索汇总</h3><p className="mt-2">动作 {softwareTest.result.actions_executed ?? 0} · 状态 {softwareTest.result.states_discovered ?? 0} · 停止原因 {softwareTest.result.stop_reason ?? "-"} · {softwareTest.result.duration_seconds ?? 0} 秒</p></div>}
                <h3 className="mt-6 font-semibold">GUI 状态、动作与截图</h3><ol className="mt-2 divide-y divide-slate-100">{(softwareTest.events ?? []).map((event) => { const screenshotUrl = typeof event.payload.screenshot_url === "string" ? event.payload.screenshot_url : null; return <li key={event.id} className="py-3 text-sm"><p>{event.event_type} · {event.message ?? "-"}</p>{event.event_type === "action" && <p className="mt-1 text-xs text-slate-500">{String(event.payload.action_type ?? "")} · changed={String(event.payload.changed ?? false)} · success={String(event.payload.success ?? false)}</p>}{screenshotUrl && <a href={`${API_URL}${screenshotUrl}`} target="_blank" rel="noreferrer" className="mt-2 block"><img src={`${API_URL}${screenshotUrl}`} alt="Windows UI snapshot" className="max-h-96 w-full border object-contain" /></a>}</li>; })}</ol>{(softwareTest.events ?? []).length === 0 && <p className="mt-2 text-sm text-slate-500">等待 Windows Worker 上报。</p>}
              </section>}
              {results && (
                <section className="mb-12 border border-slate-200 bg-white p-6" aria-label="测试结果">
                  <div className="flex justify-between gap-4">
                    <h2 className="text-xl font-semibold">任务 #{results.task.id} 测试结果</h2>
                    <button type="button" onClick={() => setResults(null)} className="text-sm text-slate-500">关闭</button>
                  </div>
                  <p className="mt-3 break-all text-sm text-slate-600">{results.task.url}</p>
                  <p className="mt-2 text-sm">{statusLabels[results.task.status]} · {results.steps.length} 个步骤 · {results.errors.length} 个错误事件</p>
                  {results.task.error_message && <p className="mt-3 text-sm text-red-600">{results.task.error_message}</p>}
                  {results.task.test_type === "software" && results.software && (
                    <div className="mt-6 space-y-4">
                      <h3 className="font-semibold">Windows 软件安全分析</h3>
                      <div className="grid gap-3 sm:grid-cols-2 text-sm">
                        <div className="border p-3"><span className="text-slate-500">文件</span><p className="break-all">{String(results.software.static_analysis?.file ?? results.task.url)}</p></div>
                        <div className="border p-3"><span className="text-slate-500">SHA256</span><p className="break-all">{String(results.software.static_analysis?.sha256 ?? "-")}</p></div>
                      </div>
                      <details open className="border p-3"><summary className="cursor-pointer font-medium">静态分析</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.static_analysis ?? {}, null, 2)}</pre></details>
                      <details className="border p-3"><summary className="cursor-pointer font-medium">依赖与漏洞</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.dependency_scan ?? {}, null, 2)}</pre></details>
                      <details className="border p-3"><summary className="cursor-pointer font-medium">动态行为</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.dynamic_analysis ?? {}, null, 2)}</pre></details>
                      <details className="border p-3"><summary className="cursor-pointer font-medium">Crash / 异常</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.crash_detection ?? {}, null, 2)}</pre></details>
                      <div><h4 className="font-medium">Security Findings</h4>{(results.software.findings ?? []).map((finding) => <article key={finding.id} className="mt-2 border-l-2 border-amber-400 bg-amber-50 p-3 text-sm"><p className="font-medium">{finding.id} · {finding.category} · {finding.severity}</p><p className="mt-1">{finding.title}</p><p className="mt-1 text-slate-600">{finding.description}</p><p className="mt-1 text-xs text-slate-500">状态：{finding.status}</p></article>)}</div>
                    </div>
                  )}
                  {results.analysis && (
                    <div className="mt-6 border border-teal-100 bg-teal-50 p-4">
                      <h3 className="font-semibold">AI 分析 · {results.analysis.status === "completed" ? results.analysis.model : "未使用 AI 结果"}</h3>
                      <p className="mt-2 whitespace-pre-wrap text-sm">{results.analysis.summary}</p>
                      {results.analysis.status === "completed" && <p className="mt-2 text-sm">AI 覆盖 {results.analysis.analyzed_error_count}/{results.errors.length} 个错误事件；其余事件使用规则分析。</p>}
                      <p className="mt-2 text-xs text-slate-500">AI 判断需要人工核实，不能据此直接确认网站缺陷。</p>
                      {results.analysis.bugs.map((bug) => (
                        <article key={bug.error_index} className="mt-4 border-t border-teal-200 pt-4 text-sm">
                          <h4 className="font-semibold">{bug.title} · 严重度 {bug.severity} · 置信度 {bug.confidence}</h4>
                          <p className="mt-2">关联错误：{bug.error_indices.join("、")}</p>
                          <p className="mt-2 whitespace-pre-wrap">可能原因：{bug.cause}</p>
                          <p className="mt-2 whitespace-pre-wrap">证据：{bug.evidence}</p>
                          <ol className="mt-2 list-inside list-decimal">{bug.reproduction_steps.map((step, index) => <li key={index}>{step}</li>)}</ol>
                          <p className="mt-2 whitespace-pre-wrap">建议：{bug.recommendation}</p>
                        </article>
                      ))}
                    </div>
                  )}
                  <h3 className="mt-6 font-semibold">错误记录</h3>
                  {results.errors.length === 0 && <p className="mt-2 text-sm text-slate-500">未记录到错误，不代表网站没有缺陷。</p>}
                  {results.errors.map((error) => (
                    <article key={error.index} className="mt-3 border-l-2 border-red-400 bg-red-50 p-3">
                      <p className="text-sm font-medium">#{error.index} · {error.type}</p>
                      <p className="mt-2 whitespace-pre-wrap break-all text-sm">{error.message}</p>
                      <p className="mt-2 break-all text-xs text-slate-500">{error.url}</p>
                    </article>
                  ))}
                  <h3 className="mt-6 font-semibold">操作步骤</h3>
                  <ol className="mt-3 divide-y divide-slate-100">
                    {results.steps.map((step) => (
                      <li key={step.index} className="py-3 text-sm">
                        <span className="break-all">{step.index}. {step.action} · {step.target}</span>
                        {step.screenshot && (
                          <a href={`${API_URL}/api/tasks/${results.task.id}/artifacts/${encodeURIComponent(step.screenshot)}`} target="_blank" rel="noreferrer" className="mt-3 block text-signal">
                            <img src={`${API_URL}/api/tasks/${results.task.id}/artifacts/${encodeURIComponent(step.screenshot)}`} alt={`步骤 ${step.index}：${step.action} 的网页截图`} loading="lazy" className="max-h-96 w-full rounded border border-slate-200 bg-slate-50 object-contain" />
                            <span className="mt-1 block text-xs">点击查看完整截图</span>
                          </a>
                        )}
                      </li>
                    ))}
                  </ol>
                </section>
              )}
            </div>
          </main>
        );
      }
      import type { Metadata } from "next";
      import "./globals.css";
      
      export const metadata: Metadata = {
        title: "Web Test Lab",
        description: "AI-powered web automation testing platform"
      };
      
      export default function RootLayout({
        children
      }: Readonly<{
        children: React.ReactNode;
      }>) {
        return (
          <html lang="zh-CN">
            <body>{children}</body>
          </html>
        );
      }
      @tailwind base;
      @tailwind components;
      @tailwind utilities;
      
      :root {
        color-scheme: light;
      }
      
      * {
        box-sizing: border-box;
      }
      
      body {
        margin: 0;
        background: #f4f6f8;
        font-family: Arial, Helvetica, sans-serif;
      }

## Assistant

第一步将统一任务模型扩展为 `web/software/android`，保持现有 Web/EXE 接口兼容；Android 上传与执行接口留到下一步，避免一次改动过大。现在修改后端类型定义、数据库任务校验和 API 描述。

## Activity

    file changes: Completed · 4 changes
    Update { move_path: None }: D:\download\software_safety\backend\app\db.py
    @@ -6,2 +6,5 @@
     
    +SUPPORTED_TASK_TYPES = {"web", "software", "android"}
    +
    +
     BACKEND_ROOT = Path(__file__).resolve().parents[1]
    @@ -68,2 +71,4 @@
     def create_task(url: str, test_type: str = "web") -> dict[str, Any]:
    +    if test_type not in SUPPORTED_TASK_TYPES:
    +        raise ValueError(f"Unsupported test type: {test_type}")
         timestamp = utc_now()
    Update { move_path: None }: D:\download\software_safety\backend\app\main.py
    @@ -25,5 +25,5 @@
     app = FastAPI(
    -    title="AI Web Test Lab API",
    +    title="AI Software Test Lab API",
         version="0.1.0",
    -    description="Local MVP API for AI-assisted web automation testing.",
    +    description="Local API for Web, Windows EXE, and Android APK testing.",
         lifespan=lifespan,
    @@ -60,3 +60,3 @@
         if payload.test_type != "web":
    -        raise HTTPException(status_code=400, detail="software 任务请使用文件上传接口")
    +        raise HTTPException(status_code=400, detail="software/android 任务请使用对应文件上传接口")
         task = create_task(str(payload.url), "web")
    Update { move_path: None }: D:\download\software_safety\backend\app\schemas.py
    @@ -7,3 +7,3 @@
     TaskStatus = Literal["pending", "running", "completed", "failed"]
    -TaskType = Literal["web", "software"]
    +TaskType = Literal["web", "software", "android"]
     
    Update { move_path: None }: D:\download\software_safety\frontend\app\page.tsx
    @@ -29,3 +29,3 @@
       updated_at: string;
    -  test_type: "web" | "software";
    +  test_type: "web" | "software" | "android";
     };

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'python -m compileall -q backend/app; python -m pytest -q tester/software/test_engine_smoke.py'
    status: Failed · exit 1
      F                                                                        [100%]
      ================================== FAILURES ===================================
      ______________________________ test_engine_smoke ______________________________
      
          def test_engine_smoke():
              with tempfile.TemporaryDirectory() as tmp:
                  target = Path(tmp) / "sample.exe"
      >           target.write_bytes(b"MZ" + b" powershell http://example.invalid " * 3)
      
      tester\software\test_engine_smoke.py:8:
      _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
      C:\anaconda3\Lib\pathlib.py:1036: in write_bytes
          with self.open(mode='wb') as f:
      _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
      
      self = WindowsPath('C:/Users/14946/AppData/Local/Temp/tmptyy2tgfw/sample.exe')
      mode = 'wb', buffering = -1, encoding = None, errors = None, newline = None
      
          def open(self, mode='r', buffering=-1, encoding=None,
                   errors=None, newline=None):
              """
              Open the file pointed to by this path and return a file object, as
              the built-in open() function does.
              """
              if "b" not in mode:
                  encoding = io.text_encoding(encoding)
      >       return io.open(self, mode, buffering, encoding, errors, newline)
      E       PermissionError: [Errno 13] Permission denied: 'C:\\Users\\14946\\AppData\\Local\\Temp\\tmptyy2tgfw\\sample.exe'
      
      C:\anaconda3\Lib\pathlib.py:1013: PermissionError
      
      During handling of the above exception, another exception occurred:
      
      top = 'C:\\Users\\14946\\AppData\\Local\\Temp\\tmptyy2tgfw', topdown = False
      onerror = <function _rmtree_unsafe.<locals>.onerror at 0x000001E9C5838CC0>
      followlinks = <object object at 0x000001E9C2C381E0>
      
      >   ???
      E   PermissionError: [WinError 5] �ܾ����ʡ�: 'C:\\Users\\14946\\AppData\\Local\\Temp\\tmptyy2tgfw'
      
      <frozen os>:366: PermissionError
      
      During handling of the above exception, another exception occurred:
      
          def test_engine_smoke():
      >       with tempfile.TemporaryDirectory() as tmp:
      
      tester\software\test_engine_smoke.py:6:
      _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
      C:\anaconda3\Lib\tempfile.py:946: in __exit__
          self.cleanup()
      C:\anaconda3\Lib\tempfile.py:950: in cleanup
          self._rmtree(self.name, ignore_errors=self._ignore_cleanup_errors)
      C:\anaconda3\Lib\tempfile.py:930: in _rmtree
          _shutil.rmtree(name, onexc=onexc)
      C:\anaconda3\Lib\shutil.py:781: in rmtree
          return _rmtree_unsafe(path, onexc)
      C:\anaconda3\Lib\shutil.py:623: in _rmtree_unsafe
          for dirpath, dirnames, filenames in results:
      <frozen os>:369: in walk
          ???
      C:\anaconda3\Lib\shutil.py:621: in onerror
          onexc(os.scandir, err.filename, err)
      C:\anaconda3\Lib\tempfile.py:902: in onexc
          _resetperms(path)
      C:\anaconda3\Lib\tempfile.py:286: in _resetperms
          _dont_follow_symlinks(_os.chmod, path, 0o700)
      _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
      
      func = <built-in function chmod>
      path = 'C:\\Users\\14946\\AppData\\Local\\Temp\\tmptyy2tgfw', args = (448,)
      
          def _dont_follow_symlinks(func, path, *args):
              # Pass follow_symlinks=False, unless not supported on this platform.
              if func in _os.supports_follow_symlinks:
                  func(path, *args, follow_symlinks=False)
              elif _os.name == 'nt' or not _os.path.islink(path):
      >           func(path, *args)
      E           PermissionError: [WinError 5] �ܾ����ʡ�: 'C:\\Users\\14946\\AppData\\Local\\Temp\\tmptyy2tgfw'
      
      C:\anaconda3\Lib\tempfile.py:277: PermissionError
      =========================== short test summary info ===========================
      FAILED tester/software/test_engine_smoke.py::test_engine_smoke - PermissionEr...
      1 failed in 0.67s

## Assistant

第一步已完成：统一任务类型模型已支持 `web`、`software`、`android`。

修改内容：

- `backend/app/schemas.py`：`TaskType` 增加 `android`。
- `backend/app/db.py`：增加三种任务类型校验。
- `backend/app/main.py`：更新 API 名称、描述及错误提示。
- `frontend/app/page.tsx`：任务类型加入 `android`。

验证结果：

- 后端代码编译通过。
- 现有软件测试用例因 Windows 临时目录权限不足失败，与本次修改无关。

请确认是否继续第二步：实现 Android APK 上传接口、任务字段和 Android Worker 任务协议。

## User

继续

## Assistant

第 1 步已确认，我开始第 2 步：建立 Android APK 后端任务域。它会负责 APK 上传与校验、SHA-256、任务配置持久化，以及供 Android Worker 使用的领取/心跳/事件/产物/完成接口；本步不改前端。

## Activity

    file changes: Completed · 2 changes
    Add: D:\download\software_safety\backend\app\android_tests.py
    from __future__ import annotations
    
    import hashlib
    import json
    import os
    import sqlite3
    from datetime import datetime, timedelta, timezone
    from pathlib import Path
    from typing import Any, Literal
    
    from fastapi import APIRouter, Depends, File, Form, Header, HTTPException, UploadFile, status
    from fastapi.responses import FileResponse
    from pydantic import BaseModel, Field
    
    from .db import get_connection, utc_now
    
    
    PROJECT_ROOT = Path(__file__).resolve().parents[2]
    ANDROID_TEST_ROOT = PROJECT_ROOT / "reports" / "android-tests"
    MAX_APK_SIZE = 500 * 1024 * 1024
    LEASE_SECONDS = 120
    
    router = APIRouter(prefix="/api", tags=["android-tests"])
    
    
    class AndroidWorkerIdentity(BaseModel):
        worker_id: str = Field(min_length=1, max_length=128)
        device_id: str | None = Field(default=None, max_length=256)
    
    
    class AndroidWorkerEvent(BaseModel):
        event_type: Literal["log", "state", "action", "error"]
        message: str | None = Field(default=None, max_length=4000)
        payload: dict[str, Any] = Field(default_factory=dict)
    
    
    class AndroidWorkerCompletion(BaseModel):
        status: Literal["completed", "failed"]
        result: dict[str, Any] = Field(default_factory=dict)
        error_message: str | None = Field(default=None, max_length=4000)
    
    
    def init_android_test_db() -> None:
        with get_connection() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS android_test_jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    filename TEXT NOT NULL,
                    apk_path TEXT NOT NULL,
                    sha256 TEXT NOT NULL,
                    file_size INTEGER NOT NULL,
                    device_id TEXT,
                    test_cases INTEGER NOT NULL DEFAULT 3,
                    events_per_case INTEGER NOT NULL DEFAULT 50,
                    algorithm TEXT NOT NULL DEFAULT 'random',
                    seed INTEGER,
                    property_probability REAL NOT NULL DEFAULT 0.2,
                    enable_properties INTEGER NOT NULL DEFAULT 0,
                    action_weights_json TEXT NOT NULL DEFAULT '{}',
                    status TEXT NOT NULL DEFAULT 'queued',
                    worker_id TEXT,
                    lease_expires_at TEXT,
                    result_json TEXT,
                    error_message TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    started_at TEXT,
                    completed_at TEXT
                );
                CREATE TABLE IF NOT EXISTS android_test_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task_id INTEGER NOT NULL,
                    event_type TEXT NOT NULL,
                    message TEXT,
                    payload_json TEXT NOT NULL DEFAULT '{}',
                    created_at TEXT NOT NULL,
                    FOREIGN KEY(task_id) REFERENCES android_test_jobs(id)
                );
                CREATE INDEX IF NOT EXISTS idx_android_test_jobs_status
                ON android_test_jobs(status, created_at);
                CREATE INDEX IF NOT EXISTS idx_android_test_events_task
                ON android_test_events(task_id, id);
                """
            )
    
    
    def require_android_worker_token(x_worker_token: str | None = Header(default=None)) -> None:
        expected = os.getenv("ANDROID_WORKER_TOKEN") or os.getenv("SOFTWARE_WORKER_TOKEN")
        if expected and x_worker_token != expected:
            raise HTTPException(status_code=401, detail="Invalid Android worker token")
    
    
    def _task_dir(task_id: int) -> Path:
        return ANDROID_TEST_ROOT / str(task_id)
    
    
    def _serialize(row: sqlite3.Row | None, include_events: bool = False) -> dict[str, Any] | None:
        if row is None:
            return None
        task = dict(row)
        task.pop("apk_path", None)
        task["task_id"] = task["id"]
        task["enable_properties"] = bool(task["enable_properties"])
        task["action_weights"] = json.loads(task.pop("action_weights_json") or "{}")
        task["result"] = json.loads(task.pop("result_json") or "null")
        task["download_url"] = f"/api/android-worker/tasks/{task['id']}/apk"
        task["artifact_base_url"] = f"/api/android-tests/{task['id']}/artifacts/"
        if include_events:
            with get_connection() as connection:
                rows = connection.execute(
                    "SELECT * FROM android_test_events WHERE task_id = ? ORDER BY id", (task["id"],)
                ).fetchall()
            task["events"] = [
                {**dict(event), "payload": json.loads(event["payload_json"] or "{}")} for event in rows
            ]
            for event in task["events"]:
                event.pop("payload_json", None)
        return task
    
    
    def _get_job(task_id: int) -> sqlite3.Row | None:
        with get_connection() as connection:
            return connection.execute("SELECT * FROM android_test_jobs WHERE id = ?", (task_id,)).fetchone()
    
    
    def _owned_job(task_id: int, worker_id: str) -> sqlite3.Row:
        row = _get_job(task_id)
        if row is None:
            raise HTTPException(status_code=404, detail="Android test not found")
        if row["worker_id"] != worker_id or row["status"] not in {"claimed", "running"}:
            raise HTTPException(status_code=409, detail="Task is not owned by this worker")
        lease = row["lease_expires_at"]
        if lease and datetime.fromisoformat(lease) < datetime.now(timezone.utc):
            raise HTTPException(status_code=409, detail="Task lease has expired")
        return row
    
    
    @router.post("/android-tests", status_code=status.HTTP_201_CREATED)
    async def create_android_test(
        apk: UploadFile = File(...),
        device_id: str = Form(..., min_length=1, max_length=256),
        test_cases: int = Form(default=3, ge=1, le=100),
        events_per_case: int = Form(default=50, ge=1, le=2000),
        algorithm: str = Form(default="random", pattern="^[A-Za-z0-9_.-]+$"),
        seed: int | None = Form(default=None),
        property_probability: float = Form(default=0.2, ge=0, le=1),
        enable_properties: bool = Form(default=False),
        action_weights: str = Form(default='{"click":0.7,"long_click":0.0,"swipe":0.0,"input":0.15,"back":0.05}'),
    ) -> dict[str, Any]:
        filename = Path(apk.filename or "").name
        if Path(filename).suffix.lower() != ".apk":
            raise HTTPException(status_code=400, detail="Only Android .apk files are supported")
        try:
            parsed_weights = json.loads(action_weights)
            if not isinstance(parsed_weights, dict):
                raise ValueError
        except (TypeError, ValueError, json.JSONDecodeError) as exc:
            raise HTTPException(status_code=400, detail="action_weights must be a JSON object") from exc
    
        timestamp = utc_now()
        with get_connection() as connection:
            cursor = connection.execute(
                """INSERT INTO android_test_jobs
                (filename, apk_path, sha256, file_size, device_id, test_cases, events_per_case,
                 algorithm, seed, property_probability, enable_properties, action_weights_json,
                 created_at, updated_at)
                VALUES (?, '', '', 0, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (filename, device_id.strip(), test_cases, events_per_case, algorithm, seed,
                 property_probability, int(enable_properties), json.dumps(parsed_weights), timestamp, timestamp),
            )
            task_id = int(cursor.lastrowid)
    
        task_dir = _task_dir(task_id)
        task_dir.mkdir(parents=True, exist_ok=True)
        target = task_dir / filename
        digest = hashlib.sha256()
        file_size = 0
        try:
            with target.open("wb") as output:
                while chunk := await apk.read(1024 * 1024):
                    file_size += len(chunk)
                    if file_size > MAX_APK_SIZE:
                        raise HTTPException(status_code=413, detail="APK cannot exceed 500 MB")
                    digest.update(chunk)
                    output.write(chunk)
        except Exception:
            target.unlink(missing_ok=True)
            with get_connection() as connection:
                connection.execute("DELETE FROM android_test_jobs WHERE id = ?", (task_id,))
            raise
        with get_connection() as connection:
            connection.execute(
                "UPDATE android_test_jobs SET apk_path = ?, sha256 = ?, file_size = ?, updated_at = ? WHERE id = ?",
                (str(target), digest.hexdigest(), file_size, utc_now(), task_id),
            )
        return _serialize(_get_job(task_id)) or {}
    
    
    @router.get("/android-tests/{task_id}")
    def get_android_test(task_id: int) -> dict[str, Any]:
        task = _serialize(_get_job(task_id), include_events=True)
        if task is None:
            raise HTTPException(status_code=404, detail="Android test not found")
        return task
    
    
    @router.get("/android-tests")
    def list_android_tests(limit: int = 20) -> list[dict[str, Any]]:
        limit = max(1, min(limit, 100))
        with get_connection() as connection:
            rows = connection.execute("SELECT * FROM android_test_jobs ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
        return [_serialize(row) or {} for row in rows]
    
    
    @router.get("/android-tests/{task_id}/artifacts/{artifact_name:path}")
    def get_android_artifact(task_id: int, artifact_name: str) -> FileResponse:
        if _get_job(task_id) is None:
            raise HTTPException(status_code=404, detail="Android test not found")
        root = (_task_dir(task_id) / "artifacts").resolve()
        requested = (root / artifact_name).resolve()
        if root not in requested.parents or not requested.is_file():
            raise HTTPException(status_code=404, detail="Artifact not found")
        return FileResponse(requested)
    
    
    @router.post("/android-worker/tasks/claim", dependencies=[Depends(require_android_worker_token)])
    def claim_android_test(identity: AndroidWorkerIdentity) -> dict[str, Any] | None:
        now = datetime.now(timezone.utc)
        lease = (now + timedelta(seconds=LEASE_SECONDS)).isoformat()
        with get_connection() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                """SELECT * FROM android_test_jobs
                WHERE status = 'queued' OR (status IN ('claimed', 'running') AND lease_expires_at < ?)
                ORDER BY created_at LIMIT 1""", (now.isoformat(),),
            ).fetchone()
            if row is None:
                return None
            requested_device = row["device_id"]
            if identity.device_id and requested_device and identity.device_id != requested_device:
                return None
            connection.execute(
                """UPDATE android_test_jobs SET status='claimed', worker_id=?, lease_expires_at=?,
                started_at=COALESCE(started_at, ?), updated_at=? WHERE id=?""",
                (identity.worker_id, lease, now.isoformat(), now.isoformat(), row["id"]),
            )
            claimed = connection.execute("SELECT * FROM android_test_jobs WHERE id=?", (row["id"],)).fetchone()
        return _serialize(claimed)
    
    
    @router.get("/android-worker/tasks/{task_id}/apk", dependencies=[Depends(require_android_worker_token)])
    def download_android_apk(task_id: int, worker_id: str) -> FileResponse:
        row = _owned_job(task_id, worker_id)
        path = Path(row["apk_path"])
        if not path.is_file():
            raise HTTPException(status_code=404, detail="APK not found")
        return FileResponse(path, filename=row["filename"], media_type="application/vnd.android.package-archive")
    
    
    @router.post("/android-worker/tasks/{task_id}/heartbeat", dependencies=[Depends(require_android_worker_token)])
    def heartbeat_android_test(task_id: int, identity: AndroidWorkerIdentity) -> dict[str, Any]:
        _owned_job(task_id, identity.worker_id)
        now = datetime.now(timezone.utc)
        lease = (now + timedelta(seconds=LEASE_SECONDS)).isoformat()
        with get_connection() as connection:
            connection.execute("UPDATE android_test_jobs SET status='running', lease_expires_at=?, updated_at=? WHERE id=?", (lease, now.isoformat(), task_id))
        return {"task_id": task_id, "status": "running", "lease_expires_at": lease}
    
    
    @router.post("/android-worker/tasks/{task_id}/events", dependencies=[Depends(require_android_worker_token)])
    def add_android_event(task_id: int, worker_id: str, event: AndroidWorkerEvent) -> dict[str, int]:
        _owned_job(task_id, worker_id)
        with get_connection() as connection:
            cursor = connection.execute("INSERT INTO android_test_events (task_id,event_type,message,payload_json,created_at) VALUES (?,?,?,?,?)", (task_id, event.event_type, event.message, json.dumps(event.payload, ensure_ascii=False), utc_now()))
        return {"event_id": int(cursor.lastrowid)}
    
    
    @router.post("/android-worker/tasks/{task_id}/artifacts", dependencies=[Depends(require_android_worker_token)])
    async def upload_android_artifact(task_id: int, worker_id: str = Form(...), artifact: UploadFile = File(...)) -> dict[str, str]:
        _owned_job(task_id, worker_id)
        filename = Path(artifact.filename or "artifact.bin").name
        artifact_dir = _task_dir(task_id) / "artifacts"
        artifact_dir.mkdir(parents=True, exist_ok=True)
        target = artifact_dir / filename
        with target.open("wb") as output:
            while chunk := await artifact.read(1024 * 1024):
                output.write(chunk)
        return {"name": filename, "url": f"/api/android-tests/{task_id}/artifacts/{filename}"}
    
    
    @router.post("/android-worker/tasks/{task_id}/complete", dependencies=[Depends(require_android_worker_token)])
    def complete_android_test(task_id: int, worker_id: str, completion: AndroidWorkerCompletion) -> dict[str, Any]:
        _owned_job(task_id, worker_id)
        now = utc_now()
        with get_connection() as connection:
            connection.execute("UPDATE android_test_jobs SET status=?, result_json=?, error_message=?, lease_expires_at=NULL, completed_at=?, updated_at=? WHERE id=?", (completion.status, json.dumps(completion.result, ensure_ascii=False), completion.error_message, now, now, task_id))
        return _serialize(_get_job(task_id)) or {}
    Update { move_path: None }: D:\download\software_safety\backend\app\main.py
    @@ -14,2 +14,3 @@
     from .software_tests import init_software_test_db, router as software_tests_router
    +from .android_tests import init_android_test_db, router as android_tests_router
     
    @@ -20,2 +21,3 @@
         init_software_test_db()
    +    init_android_test_db()
         recover_interrupted_tasks()
    @@ -40,2 +42,3 @@
     app.include_router(software_tests_router)
    +app.include_router(android_tests_router)
     

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -m compileall -q backend/app; python -c \"from backend.app.main import app; paths=sorted(route.path for route in app.routes if 'android' in route.path); print('\\\\n'.join(paths))\""
    status: Failed · exit 1
      Traceback (most recent call last):
        File "<string>", line 1, in <module>
        File "D:\download\software_safety\backend\app\main.py", line 6, in <module>
          from fastapi import BackgroundTasks, FastAPI, HTTPException, Query, UploadFile, File, status
      ModuleNotFoundError: No module named 'fastapi'

## Assistant

第二步已完成：Android APK 后端任务域已建立。

新增：

- `backend/app/android_tests.py`
  - APK 上传与 `.apk` 校验
  - 文件大小限制（500 MB）
  - SHA-256 计算
  - 设备号、用例数、事件数、算法、随机种子、性质概率等配置
  - Android 任务查询与列表
  - Worker 领取、心跳、事件上报、产物上传、任务完成
  - Worker Token 鉴权
  - APK 与产物路径安全校验
- `backend/app/main.py`
  - 初始化 Android 数据表
  - 注册 Android API 路由

主要接口：

- `POST /api/android-tests`
- `GET /api/android-tests`
- `GET /api/android-tests/{task_id}`
- `POST /api/android-worker/tasks/claim`
- `POST /api/android-worker/tasks/{task_id}/heartbeat`
- `POST /api/android-worker/tasks/{task_id}/events`
- `POST /api/android-worker/tasks/{task_id}/artifacts`
- `POST /api/android-worker/tasks/{task_id}/complete`

后端源码编译通过，但当前环境未安装 `fastapi`，无法执行导入级 API 测试。

请确认是否继续第三步：实现 Android Worker，接入 adb、uiautomator2、APK 安装、UI XML、截图和基础随机探索。

## User

继续同时安装fastapi

## Assistant

第 2 步已完成。现在按你的要求先安装 `fastapi`，随后实现第 3 步 Android Worker：优先复用参照项目的设备/状态/动作逻辑，并通过新建的 Worker 协议与后端通信。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'python -m pip install fastapi==0.115.6 uvicorn==0.32.1 python-multipart==0.0.19'
    status: Failed · exit 1
      Defaulting to user installation because normal site-packages is not writeable
      ERROR: Could not find a version that satisfies the requirement fastapi==0.115.6 (from versions: none)
      ERROR: No matching distribution found for fastapi==0.115.6
      WARNING: Failed to remove contents in a temporary directory 'C:\Users\14946\AppData\Local\Temp\pip-build-tracker-i529wmfw'.
      You can safely remove it manually.
      WARNING: Failed to remove contents in a temporary directory 'C:\Users\14946\AppData\Local\Temp\pip-ephem-wheel-cache-7tncgnp3'.
      You can safely remove it manually.
      WARNING: Failed to remove contents in a temporary directory 'C:\Users\14946\AppData\Local\Temp\pip-install-c2vi353s'.
      You can safely remove it manually.

## Assistant

安装命令因当前沙箱无法访问 PyPI 失败；我将申请网络权限重试同一安装命令，然后继续 Worker 实现。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'python -m pip install fastapi==0.115.6 uvicorn==0.32.1 python-multipart==0.0.19'
    status: Completed · exit 0
      Collecting fastapi==0.115.6
        Downloading fastapi-0.115.6-py3-none-any.whl.metadata (27 kB)
      Collecting uvicorn==0.32.1
        Downloading uvicorn-0.32.1-py3-none-any.whl.metadata (6.6 kB)
      Collecting python-multipart==0.0.19
        Downloading python_multipart-0.0.19-py3-none-any.whl.metadata (1.8 kB)
      Collecting starlette<0.42.0,>=0.40.0 (from fastapi==0.115.6)
        Downloading starlette-0.41.3-py3-none-any.whl.metadata (6.0 kB)
      Requirement already satisfied: pydantic!=1.8,!=1.8.1,!=2.0.0,!=2.0.1,!=2.1.0,<3.0.0,>=1.7.4 in c:\anaconda3\lib\site-packages (from fastapi==0.115.6) (2.8.2)
      Requirement already satisfied: typing-extensions>=4.8.0 in c:\anaconda3\lib\site-packages (from fastapi==0.115.6) (4.11.0)
      Requirement already satisfied: click>=7.0 in c:\anaconda3\lib\site-packages (from uvicorn==0.32.1) (8.1.7)
      Requirement already satisfied: h11>=0.8 in c:\anaconda3\lib\site-packages (from uvicorn==0.32.1) (0.14.0)
      Requirement already satisfied: colorama in c:\anaconda3\lib\site-packages (from click>=7.0->uvicorn==0.32.1) (0.4.6)
      Requirement already satisfied: annotated-types>=0.4.0 in c:\anaconda3\lib\site-packages (from pydantic!=1.8,!=1.8.1,!=2.0.0,!=2.0.1,!=2.1.0,<3.0.0,>=1.7.4->fastapi==0.115.6) (0.6.0)
      Requirement already satisfied: pydantic-core==2.20.1 in c:\anaconda3\lib\site-packages (from pydantic!=1.8,!=1.8.1,!=2.0.0,!=2.0.1,!=2.1.0,<3.0.0,>=1.7.4->fastapi==0.115.6) (2.20.1)
      Requirement already satisfied: anyio<5,>=3.4.0 in c:\anaconda3\lib\site-packages (from starlette<0.42.0,>=0.40.0->fastapi==0.115.6) (4.2.0)
      Requirement already satisfied: idna>=2.8 in c:\anaconda3\lib\site-packages (from anyio<5,>=3.4.0->starlette<0.42.0,>=0.40.0->fastapi==0.115.6) (3.7)
      Requirement already satisfied: sniffio>=1.1 in c:\anaconda3\lib\site-packages (from anyio<5,>=3.4.0->starlette<0.42.0,>=0.40.0->fastapi==0.115.6) (1.3.0)
      Downloading fastapi-0.115.6-py3-none-any.whl (94 kB)
      Downloading uvicorn-0.32.1-py3-none-any.whl (63 kB)
      Downloading python_multipart-0.0.19-py3-none-any.whl (24 kB)
      Downloading starlette-0.41.3-py3-none-any.whl (73 kB)
      Installing collected packages: python-multipart, uvicorn, starlette, fastapi
      Successfully installed fastapi-0.115.6 python-multipart-0.0.19 starlette-0.41.3 uvicorn-0.32.1

## Assistant

依赖已安装成功。第 3 步会新增可独立部署的 Android Worker：它领取指定设备任务、下载并校验 APK、通过 adb/uiautomator2 执行基础探索、保存截图/XML/状态与崩溃证据，再回传结果。

## Activity

    file changes: Completed · 8 changes
    Add: D:\download\software_safety\android_worker\__init__.py
    """Remote Android device worker."""
    Add: D:\download\software_safety\android_worker\requirements.txt
    requests==2.32.3
    uiautomator2==3.2.7
    adbutils==2.8.0
    Add: D:\download\software_safety\android_worker\worker.py
    from __future__ import annotations
    
    import argparse
    import hashlib
    import json
    import os
    import random
    import tempfile
    import threading
    import time
    from pathlib import Path
    from typing import Any
    
    import requests
    
    from tester.android.actions import candidates
    from tester.android.device import AndroidDevice
    from tester.android.state import parse_xml, state_hash
    
    
    class ApiClient:
        def __init__(self, server: str, worker_id: str, token: str | None, device_id: str | None) -> None:
            self.server, self.worker_id, self.device_id = server.rstrip("/"), worker_id, device_id
            self.session = requests.Session()
            if token:
                self.session.headers["X-Worker-Token"] = token
    
        def _post(self, path: str, **kwargs):
            response = self.session.post(f"{self.server}{path}", timeout=60, **kwargs)
            response.raise_for_status()
            return response
    
        def claim(self) -> dict[str, Any] | None:
            return self._post("/api/android-worker/tasks/claim", json={"worker_id": self.worker_id, "device_id": self.device_id}).json()
    
        def heartbeat(self, task_id: int) -> None:
            self._post(f"/api/android-worker/tasks/{task_id}/heartbeat", json={"worker_id": self.worker_id, "device_id": self.device_id})
    
        def download(self, task: dict[str, Any], destination: Path) -> None:
            response = self.session.get(f"{self.server}{task['download_url']}", params={"worker_id": self.worker_id}, timeout=120)
            response.raise_for_status()
            destination.write_bytes(response.content)
            if hashlib.sha256(destination.read_bytes()).hexdigest() != task["sha256"]:
                raise RuntimeError("Downloaded APK hash does not match task metadata")
    
        def event(self, task_id: int, event_type: str, message: str, payload: dict[str, Any]) -> None:
            self._post(f"/api/android-worker/tasks/{task_id}/events", params={"worker_id": self.worker_id}, json={"event_type": event_type, "message": message, "payload": payload})
    
        def artifact(self, task_id: int, path: Path) -> str:
            with path.open("rb") as source:
                response = self._post(f"/api/android-worker/tasks/{task_id}/artifacts", data={"worker_id": self.worker_id}, files={"artifact": (path.name, source)})
            return response.json()["url"]
    
        def complete(self, task_id: int, status: str, result: dict[str, Any], error: str | None = None) -> None:
            self._post(f"/api/android-worker/tasks/{task_id}/complete", params={"worker_id": self.worker_id}, json={"status": status, "result": result, "error_message": error})
    
    
    def process_task(client: ApiClient, task: dict[str, Any]) -> None:
        task_id, device_id = task["task_id"], task["device_id"]
        stop = threading.Event()
        heartbeat = threading.Thread(target=lambda: _heartbeat_loop(client, task_id, stop), daemon=True)
        with tempfile.TemporaryDirectory(prefix=f"android-test-{task_id}-") as temporary:
            work_dir = Path(temporary)
            apk_path = work_dir / task["filename"]
            executed = 0
            states: set[str] = set()
            errors: list[dict[str, Any]] = []
            try:
                client.download(task, apk_path)
                client.heartbeat(task_id)
                heartbeat.start()
                device = AndroidDevice(device_id)
                package_name = device.install(apk_path)
                rng = random.Random(task.get("seed"))
                for case_index in range(1, task["test_cases"] + 1):
                    device.reset()
                    for event_index in range(1, task["events_per_case"] + 1):
                        before_xml = device.wait_stable()
                        before_hash = state_hash(before_xml)
                        states.add(before_hash)
                        options = candidates(parse_xml(before_xml), package_name)
                        if not options:
                            break
                        weights = task.get("action_weights") or {}
                        action = rng.choices(options, weights=[max(0.0, float(weights.get(item.kind, 1.0))) for item in options], k=1)[0]
                        device.perform(action)
                        after_xml = device.wait_stable()
                        after_hash = state_hash(after_xml)
                        states.add(after_hash)
                        executed += 1
                        prefix = f"case-{case_index:03d}-event-{event_index:04d}"
                        screenshot = work_dir / f"{prefix}.png"
                        hierarchy = work_dir / f"{prefix}.xml"
                        device.screenshot(screenshot)
                        hierarchy.write_text(after_xml, encoding="utf-8")
                        screenshot_url = client.artifact(task_id, screenshot)
                        hierarchy_url = client.artifact(task_id, hierarchy)
                        client.event(task_id, "action", f"Executed {action.kind}", {"case_index": case_index, "event_index": event_index, "action": action.to_dict(), "before_state_hash": before_hash, "after_state_hash": after_hash, "screenshot_url": screenshot_url, "hierarchy_url": hierarchy_url})
                        crash = device.crash_log()
                        if crash:
                            log_path = work_dir / f"{prefix}-logcat.txt"
                            log_path.write_text(crash, encoding="utf-8")
                            log_url = client.artifact(task_id, log_path)
                            finding = {"type": "crash", "case_index": case_index, "event_index": event_index, "logcat_url": log_url, "state_hash": after_hash}
                            errors.append(finding)
                            client.event(task_id, "error", "Target application FATAL EXCEPTION", finding)
                            break
                client.complete(task_id, "completed", {"package_name": package_name, "actions_executed": executed, "states_discovered": len(states), "errors": errors})
            except Exception as error:
                client.complete(task_id, "failed", {"actions_executed": executed, "states_discovered": len(states), "errors": errors}, str(error))
            finally:
                stop.set()
    
    
    def _heartbeat_loop(client: ApiClient, task_id: int, stop: threading.Event) -> None:
        while not stop.wait(45):
            client.heartbeat(task_id)
    
    
    def main() -> None:
        parser = argparse.ArgumentParser(description="Android UI testing worker")
        parser.add_argument("--server", default=os.getenv("ANDROID_TEST_SERVER"), required=not os.getenv("ANDROID_TEST_SERVER"))
        parser.add_argument("--worker-id", default=os.getenv("ANDROID_WORKER_ID", os.environ.get("COMPUTERNAME", "android-worker")))
        parser.add_argument("--device-id", default=os.getenv("ANDROID_DEVICE_ID"))
        parser.add_argument("--poll-seconds", type=float, default=3.0)
        args = parser.parse_args()
        client = ApiClient(args.server, args.worker_id, os.getenv("ANDROID_WORKER_TOKEN") or os.getenv("SOFTWARE_WORKER_TOKEN"), args.device_id)
        while True:
            try:
                task = client.claim()
                if task is None:
                    time.sleep(args.poll_seconds)
                else:
                    process_task(client, task)
            except KeyboardInterrupt:
                return
            except Exception as error:
                print(f"Android Worker API error: {error}", flush=True)
                time.sleep(args.poll_seconds)
    
    
    if __name__ == "__main__":
        main()
    Update { move_path: None }: D:\download\software_safety\backend\app\android_tests.py
    @@ -234,3 +234,4 @@
                 """SELECT * FROM android_test_jobs
    -            WHERE status = 'queued' OR (status IN ('claimed', 'running') AND lease_expires_at < ?)
    +            WHERE (device_id IS NULL OR ? IS NULL OR device_id = ?)
    +            AND (status = 'queued' OR (status IN ('claimed', 'running') AND lease_expires_at < ?))
                 ORDER BY created_at LIMIT 1""", (now.isoformat(),),
    @@ -238,5 +239,2 @@
             if row is None:
    -            return None
    -        requested_device = row["device_id"]
    -        if identity.device_id and requested_device and identity.device_id != requested_device:
                 return None
    Add: D:\download\software_safety\tester\android\__init__.py
    """Android UI exploration primitives shared by the Android worker."""
    Add: D:\download\software_safety\tester\android\actions.py
    from __future__ import annotations
    
    from dataclasses import asdict, dataclass
    from typing import Any
    
    from .state import UiNode, iter_nodes
    
    
    @dataclass(frozen=True)
    class AndroidAction:
        kind: str
        selector: dict[str, Any] | None = None
        coordinates: tuple[int, int] | None = None
        text: str | None = None
    
        def to_dict(self) -> dict[str, Any]:
            return asdict(self)
    
    
    def candidates(root: UiNode, package_name: str) -> list[AndroidAction]:
        actions: list[AndroidAction] = []
        seen: set[tuple[str, tuple[int, int] | None]] = set()
        for node in iter_nodes(root):
            if node.package != package_name or not node.bounds:
                continue
            if not (node.resource_id or node.text or node.description or node.editable):
                continue
            left, top, right, bottom = node.bounds
            point = ((left + right) // 2, (top + bottom) // 2)
            selector = {"className": node.class_name}
            if node.resource_id:
                selector["resourceId"] = node.resource_id
            if node.text:
                selector["text"] = node.text
            if node.description:
                selector["description"] = node.description
            for action in ([AndroidAction("click", selector, point)] + ([AndroidAction("input", selector, point, "codex-test")] if node.editable else [])):
                key = (action.kind, point)
                if key not in seen:
                    seen.add(key)
                    actions.append(action)
        return actions + [AndroidAction("back"), AndroidAction("swipe", coordinates=(500, 1500))]
    Add: D:\download\software_safety\tester\android\device.py
    from __future__ import annotations
    
    import shutil
    import subprocess
    import time
    from pathlib import Path
    
    from .actions import AndroidAction
    from .state import state_hash
    
    
    class AndroidDevice:
        def __init__(self, device_id: str, min_interval_seconds: float = 1.0) -> None:
            self.device_id = device_id
            self.min_interval_seconds = min_interval_seconds
            self.package_name = ""
            self._last_action_at = 0.0
            if not shutil.which("adb"):
                raise RuntimeError("adb is not available on PATH")
            try:
                import uiautomator2 as u2
            except ImportError as error:
                raise RuntimeError("uiautomator2 is required by the Android Worker") from error
            self.client = u2.connect(device_id)
    
        def _adb(self, *arguments: str, check: bool = False) -> str:
            result = subprocess.run(["adb", "-s", self.device_id, *arguments], capture_output=True, text=True, encoding="utf-8", errors="replace")
            output = result.stdout + result.stderr
            if check and result.returncode:
                raise RuntimeError(output.strip() or "adb command failed")
            return output
    
        def install(self, apk_path: Path) -> str:
            self._adb("install", "-r", str(apk_path), check=True)
            for tool, arguments in (("aapt", ["dump", "badging", str(apk_path)]), ("aapt2", ["dump", "packagename", str(apk_path)])):
                executable = shutil.which(tool)
                if not executable:
                    continue
                output = subprocess.run([executable, *arguments], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
                if tool == "aapt":
                    import re
                    match = re.search(r"package: name='([^']+)'", output)
                    if match:
                        self.package_name = match.group(1)
                        return self.package_name
                elif output.strip():
                    self.package_name = output.strip().splitlines()[0]
                    return self.package_name
            raise RuntimeError("Cannot determine APK package name; install aapt or aapt2")
    
        def reset(self) -> None:
            self._adb("shell", "am", "force-stop", self.package_name)
            self._adb("shell", "pm", "clear", self.package_name)
            self._adb("logcat", "-c")
            self.client.app_start(self.package_name)
            self.allow_permissions()
    
        def allow_permissions(self) -> None:
            for _ in range(5):
                button = self.client(textMatches=r"(?i)(allow|允许|仅在使用中允许|始终允许)")
                if not button.exists:
                    return
                button.click()
                time.sleep(0.4)
    
        def xml(self) -> str:
            value = str(self.client.dump_hierarchy(compressed=False))
            if not value:
                raise RuntimeError("Android UI hierarchy is empty")
            return value
    
        def screenshot(self, path: Path) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            self.client.screenshot(str(path))
    
        def wait_stable(self, timeout_seconds: float = 4.0) -> str:
            deadline = time.monotonic() + timeout_seconds
            previous = ""
            stable_reads = 0
            latest = self.xml()
            while time.monotonic() < deadline:
                latest = self.xml()
                current = state_hash(latest)
                stable_reads = stable_reads + 1 if current == previous else 0
                if stable_reads >= 1:
                    return latest
                previous = current
                time.sleep(0.4)
            return latest
    
        def perform(self, action: AndroidAction) -> None:
            remaining = self.min_interval_seconds - (time.monotonic() - self._last_action_at)
            if remaining > 0:
                time.sleep(remaining)
            if action.kind == "click" and action.coordinates:
                self.client.click(*action.coordinates)
            elif action.kind == "input" and action.coordinates:
                self.client.click(*action.coordinates)
                self.client.send_keys(action.text or "codex-test", clear=True)
            elif action.kind == "back":
                self.client.press("back")
            elif action.kind == "swipe":
                self.client.swipe(500, 1500, 500, 400)
            self._last_action_at = time.monotonic()
    
        def crash_log(self) -> str | None:
            output = self._adb("logcat", "-d", "-t", "1500", "-v", "brief")
            if "FATAL EXCEPTION" not in output or self.package_name not in output:
                return None
            return output
    Add: D:\download\software_safety\tester\android\state.py
    from __future__ import annotations
    
    import hashlib
    import re
    import xml.etree.ElementTree as element_tree
    from dataclasses import dataclass
    
    
    @dataclass(frozen=True)
    class UiNode:
        package: str
        class_name: str
        resource_id: str
        text: str
        description: str
        bounds: tuple[int, int, int, int] | None
        editable: bool
        children: tuple["UiNode", ...]
    
    
    def parse_bounds(raw: str) -> tuple[int, int, int, int] | None:
        values = [int(value) for value in re.findall(r"\d+", raw)]
        return tuple(values) if len(values) == 4 else None  # type: ignore[return-value]
    
    
    def _clean(value: str | None) -> str:
        text = re.sub(r"\s+", " ", value or "").strip()
        text = re.sub(r"https?://\S+", "<url>", text)
        text = re.sub(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F-]{27,}\b", "<uuid>", text)
        text = re.sub(r"\b\d{1,2}:\d{2}(?::\d{2})?\b", "<time>", text)
        return re.sub(r"\b\d+\b", "<num>", text)
    
    
    def parse_xml(xml_text: str) -> UiNode:
        root = element_tree.fromstring(xml_text)
        return _parse(root)
    
    
    def _parse(element: element_tree.Element) -> UiNode:
        children = tuple(_parse(child) for child in element if child.attrib.get("visible-to-user", "true") != "false")
        class_name = element.attrib.get("class", element.tag)
        return UiNode(
            package=element.attrib.get("package", ""),
            class_name=class_name,
            resource_id=element.attrib.get("resource-id", "").split("/", 1)[-1],
            text=_clean(element.attrib.get("text")),
            description=_clean(element.attrib.get("content-desc")),
            bounds=parse_bounds(element.attrib.get("bounds", "")),
            editable=class_name.endswith("EditText") or element.attrib.get("password") == "true",
            children=children,
        )
    
    
    def _representation(node: UiNode) -> str:
        children = []
        seen: set[str] = set()
        for child in node.children:
            value = _representation(child)
            if value not in seen:
                seen.add(value)
                children.append(value)
        return f"({node.class_name}|{node.resource_id}|{node.text}|{node.description}|{int(node.editable)}[{','.join(children)}])"
    
    
    def state_hash(xml_text: str) -> str:
        return hashlib.sha256(_representation(parse_xml(xml_text)).encode("utf-8")).hexdigest()[:16]
    
    
    def iter_nodes(node: UiNode):
        yield node
        for child in node.children:
            yield from iter_nodes(child)

## Assistant

Worker 核心代码已写入；我在接口核对中发现任务领取 SQL 的参数数量需要修正，先完成这个小修复再进行导入和路由验证。

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: D:\download\software_safety\backend\app\android_tests.py
    @@ -236,3 +236,3 @@
                 AND (status = 'queued' OR (status IN ('claimed', 'running') AND lease_expires_at < ?))
    -            ORDER BY created_at LIMIT 1""", (now.isoformat(),),
    +            ORDER BY created_at LIMIT 1""", (identity.device_id, identity.device_id, now.isoformat()),
             ).fetchone()

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -m compileall -q backend/app tester/android android_worker; python -c \"from backend.app.main import app; print('\\\\n'.join(sorted(route.path for route in app.routes if 'android' in route.path)))\"; python -c \"from fastapi.testclient import TestClient; from backend.app.main import app; client=TestClient(app); response=client.get('/health'); print(response.status_code, response.json())\""
    status: Completed · exit 0
      /api/android-tests\n/api/android-tests\n/api/android-tests/{task_id}\n/api/android-tests/{task_id}/artifacts/{artifact_name:path}\n/api/android-worker/tasks/claim\n/api/android-worker/tasks/{task_id}/apk\n/api/android-worker/tasks/{task_id}/artifacts\n/api/android-worker/tasks/{task_id}/complete\n/api/android-worker/tasks/{task_id}/events\n/api/android-worker/tasks/{task_id}/heartbeat
      200 {'status': 'ok', 'service': 'backend'}

## Assistant

Android API 已成功载入，健康检查通过。再做一次本地 APK 上传—列表—领取流程验证，确保新增 Worker 协议实际可用。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"from fastapi.testclient import TestClient; from backend.app.main import app; client=TestClient(app); files={'apk':('sample.apk',b'PK\\\\x03\\\\x04','application/vnd.android.package-archive')}; data={'device_id':'emulator-5554','test_cases':'1','events_per_case':'2'}; response=client.post('/api/android-tests',files=files,data=data); print(response.status_code); task=response.json(); print(task['task_id'], task['filename'], task['status']); claimed=client.post('/api/android-worker/tasks/claim',json={'worker_id':'test-worker','device_id':'emulator-5554'}); print(claimed.status_code, claimed.json()['task_id'], claimed.json()['status'])\""
    status: Failed · exit 1
      Traceback (most recent call last):
        File "<string>", line 1, in <module>
        File "C:\anaconda3\Lib\site-packages\starlette\testclient.py", line 593, in post
          return super().post(
                 ^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\httpx\_client.py", line 1145, in post
          return self.request(
                 ^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\starlette\testclient.py", line 484, in request
          return super().request(
                 ^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\httpx\_client.py", line 827, in request
          return self.send(request, auth=auth, follow_redirects=follow_redirects)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\httpx\_client.py", line 914, in send
          response = self._send_handling_auth(
                     ^^^^^^^^^^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\httpx\_client.py", line 942, in _send_handling_auth
          response = self._send_handling_redirects(
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\httpx\_client.py", line 979, in _send_handling_redirects
          response = self._send_single_request(request)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\httpx\_client.py", line 1015, in _send_single_request
          response = transport.handle_request(request)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\starlette\testclient.py", line 377, in handle_request
          raise exc
        File "C:\anaconda3\Lib\site-packages\starlette\testclient.py", line 374, in handle_request
          portal.call(self.app, scope, receive, send)
        File "C:\anaconda3\Lib\site-packages\anyio\from_thread.py", line 288, in call
          return cast(T_Retval, self.start_task_soon(func, *args).result())
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\concurrent\futures\_base.py", line 456, in result
          return self.__get_result()
                 ^^^^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\concurrent\futures\_base.py", line 401, in __get_result
          raise self._exception
        File "C:\anaconda3\Lib\site-packages\anyio\from_thread.py", line 217, in _call_func
          retval = await retval_or_awaitable
                   ^^^^^^^^^^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\fastapi\applications.py", line 1054, in __call__
          await super().__call__(scope, receive, send)
        File "C:\anaconda3\Lib\site-packages\starlette\applications.py", line 113, in __call__
          await self.middleware_stack(scope, receive, send)
        File "C:\anaconda3\Lib\site-packages\starlette\middleware\errors.py", line 187, in __call__
          raise exc
        File "C:\anaconda3\Lib\site-packages\starlette\middleware\errors.py", line 165, in __call__
          await self.app(scope, receive, _send)
        File "C:\anaconda3\Lib\site-packages\starlette\middleware\cors.py", line 85, in __call__
          await self.app(scope, receive, send)
        File "C:\anaconda3\Lib\site-packages\starlette\middleware\exceptions.py", line 62, in __call__
          await wrap_app_handling_exceptions(self.app, conn)(scope, receive, send)
        File "C:\anaconda3\Lib\site-packages\starlette\_exception_handler.py", line 53, in wrapped_app
          raise exc
        File "C:\anaconda3\Lib\site-packages\starlette\_exception_handler.py", line 42, in wrapped_app
          await app(scope, receive, sender)
        File "C:\anaconda3\Lib\site-packages\starlette\routing.py", line 715, in __call__
          await self.middleware_stack(scope, receive, send)
        File "C:\anaconda3\Lib\site-packages\starlette\routing.py", line 735, in app
          await route.handle(scope, receive, send)
        File "C:\anaconda3\Lib\site-packages\starlette\routing.py", line 288, in handle
          await self.app(scope, receive, send)
        File "C:\anaconda3\Lib\site-packages\starlette\routing.py", line 76, in app
          await wrap_app_handling_exceptions(app, request)(scope, receive, send)
        File "C:\anaconda3\Lib\site-packages\starlette\_exception_handler.py", line 53, in wrapped_app
          raise exc
        File "C:\anaconda3\Lib\site-packages\starlette\_exception_handler.py", line 42, in wrapped_app
          await app(scope, receive, sender)
        File "C:\anaconda3\Lib\site-packages\starlette\routing.py", line 73, in app
          response = await f(request)
                     ^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\fastapi\routing.py", line 301, in app
          raw_response = await run_endpoint_function(
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "C:\anaconda3\Lib\site-packages\fastapi\routing.py", line 212, in run_endpoint_function
          return await dependant.call(**values)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "D:\download\software_safety\backend\app\android_tests.py", line 163, in create_android_test
          cursor = connection.execute(
                   ^^^^^^^^^^^^^^^^^^^
      sqlite3.OperationalError: no such table: android_test_jobs

## Assistant

上传流程的首次验证未触发生命周期初始化，因此缺少表；服务正常启动时会初始化。为验证接口本身，我将显式调用初始化后重试。

## Activity

    $ "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"from fastapi.testclient import TestClient; from backend.app.android_tests import init_android_test_db; from backend.app.main import app; init_android_test_db(); client=TestClient(app); files={'apk':('sample.apk',b'PK\\\\x03\\\\x04','application/vnd.android.package-archive')}; data={'device_id':'emulator-5554','test_cases':'1','events_per_case':'2'}; response=client.post('/api/android-tests',files=files,data=data); print(response.status_code); task=response.json(); print(task['task_id'], task['filename'], task['status']); claimed=client.post('/api/android-worker/tasks/claim',json={'worker_id':'test-worker','device_id':'emulator-5554'}); print(claimed.status_code, claimed.json()['task_id'], claimed.json()['status'])\""
    status: Completed · exit 0
      201
      1 sample.apk queued
      200 1 claimed

## User

继续
