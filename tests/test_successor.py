import importlib.util
import sys
import types
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("_warppipe_successor_test", _ROOT / "successor.py")
_successor = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_successor)
warp_studio_installed = _successor.warp_studio_installed


def _write_pyproject(folder: Path, name: str) -> None:
    folder.mkdir(parents=True)
    (folder / "pyproject.toml").write_text(
        f'[project]\nname = "{name}"\nversion = "1.0.0"\n', encoding="utf-8"
    )


def test_installed_when_warp_studio_present(tmp_path):
    _write_pyproject(tmp_path / "ComfyUI-WarpStudio", "warp-studio")
    assert warp_studio_installed([tmp_path]) is True


def test_not_installed_when_disabled(tmp_path):
    _write_pyproject(tmp_path / ".disabled" / "warp-studio", "warp-studio")
    _write_pyproject(tmp_path / "warp-studio.disabled", "warp-studio")
    assert warp_studio_installed([tmp_path]) is False


def test_not_installed_when_absent(tmp_path):
    _write_pyproject(tmp_path / "other-pack", "other-pack")
    assert warp_studio_installed([tmp_path, tmp_path / "missing"]) is False


def _fake_folder_paths(monkeypatch, dirs):
    fake = types.ModuleType("folder_paths")
    fake.get_folder_paths = lambda kind: [str(d) for d in dirs]
    monkeypatch.setitem(sys.modules, "folder_paths", fake)


def test_package_stays_off_with_warp_studio(tmp_path, monkeypatch, package_loader):
    _write_pyproject(tmp_path / "ComfyUI-WarpStudio", "warp-studio")
    _fake_folder_paths(monkeypatch, [tmp_path])
    package = package_loader()
    assert package.NODE_CLASS_MAPPINGS == {}
    assert package.NODE_DISPLAY_NAME_MAPPINGS == {}
    assert not hasattr(package, "WEB_DIRECTORY")
    assert not hasattr(package, "comfy_entrypoint")
    assert f"{package.__name__}.warp_pipe" not in sys.modules


def test_package_works_without_warp_studio(tmp_path, monkeypatch, package_loader):
    _write_pyproject(tmp_path / "other-pack", "other-pack")
    _fake_folder_paths(monkeypatch, [tmp_path])
    package = package_loader()
    assert package.WEB_DIRECTORY == "./web"
    assert f"{package.__name__}.warp_pipe" in sys.modules


def test_package_works_when_check_fails(monkeypatch, package_loader, caplog):
    fake = types.ModuleType("folder_paths")

    def boom(kind):
        raise RuntimeError("broken")

    fake.get_folder_paths = boom
    monkeypatch.setitem(sys.modules, "folder_paths", fake)
    package = package_loader()
    assert package.WEB_DIRECTORY == "./web"


def test_package_works_outside_comfyui(monkeypatch, package_loader):
    monkeypatch.setitem(sys.modules, "folder_paths", None)  # import raises ImportError
    package = package_loader()
    assert package.WEB_DIRECTORY == "./web"


@pytest.mark.parametrize("name", ["warp-studio"])
def test_project_table_only(tmp_path, name):
    folder = tmp_path / "x"
    folder.mkdir()
    (folder / "pyproject.toml").write_text(
        f'[tool.other]\nname = "{name}"\n\n[project]\nname = "x"\n', encoding="utf-8"
    )
    assert warp_studio_installed([tmp_path]) is False
