import pytest

from paths import UnsafePathError, safe_path


def test_allows_paths_inside(tmp_path):
    assert safe_path(tmp_path, "group", "run") == tmp_path.resolve() / "group" / "run"


@pytest.mark.parametrize("parts", [("..",), ("group", "..", ".."), (".",), ("",), ("/etc/passwd",)])
def test_rejects_everything_else(tmp_path, parts):
    with pytest.raises(UnsafePathError):
        safe_path(tmp_path, *parts)
