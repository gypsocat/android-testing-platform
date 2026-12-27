import tempfile
from pathlib import Path
from .software_engine import SoftwareSecurityEngine

def test_engine_smoke():
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "sample.exe"
        target.write_bytes(b"MZ" + b" powershell http://example.invalid " * 3)
        result = SoftwareSecurityEngine(str(target), Path(tmp) / "out").run()
        assert result["static_analysis"]["sha256"]
        assert result["static_analysis"]["file"] == "sample.exe"
        assert isinstance(result["findings"], list)
