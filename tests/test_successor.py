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
warp_studio_takes_over = _successor.warp_studio_takes_over


def _write_pyproject(folder: Path, name: str, version: str = "1.0.0") -> None:
    folder.mkdir(parents=True)
    (folder / "pyproject.toml").write_text(
        f'[project]\nname = "{name}"\nversion = "{version}"\n', encoding="utf-8"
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


def _write_warp_studio(base: Path) -> None:
    # A Warp Studio checkout holds both old packages' files; its name keeps it from
    # counting as either.
    folder = base / "ComfyUI-WarpStudio"
    _write_pyproject(folder, "warp-studio")
    (folder / "warp_pipe.py").write_text("", encoding="utf-8")
    (folder / "comfy_updater").mkdir()
    (folder / "comfy_updater" / "plugin.py").write_text("", encoding="utf-8")


def test_stays_on_while_the_other_old_package_is_active(tmp_path, monkeypatch, package_loader):
    # Warp Studio switches itself off beside Civitai Updater 1.9.2, so WarpPipe stays on.
    _write_warp_studio(tmp_path)
    _write_pyproject(tmp_path / "civitai-updater", "civitai-updater", "1.9.2")
    _fake_folder_paths(monkeypatch, [tmp_path])
    package = package_loader()
    assert package.WEB_DIRECTORY == "./web"
    assert f"{package.__name__}.warp_pipe" in sys.modules


def test_stays_off_when_the_other_is_a_goodbye_too(tmp_path, monkeypatch, package_loader):
    _write_warp_studio(tmp_path)
    _write_pyproject(tmp_path / "civitai-updater", "civitai-updater", "1.10.0")
    _fake_folder_paths(monkeypatch, [tmp_path])
    package = package_loader()
    assert package.NODE_CLASS_MAPPINGS == {}
    assert not hasattr(package, "WEB_DIRECTORY")
    assert f"{package.__name__}.warp_pipe" not in sys.modules


def test_an_old_updater_clone_keeps_it_on(tmp_path):
    _write_warp_studio(tmp_path)
    clone = tmp_path / "comfyui-civitai-updater"
    (clone / "comfy_updater").mkdir(parents=True)
    (clone / "comfy_updater" / "plugin.py").write_text("", encoding="utf-8")
    assert warp_studio_takes_over([tmp_path], tmp_path / "warppipe") is False


def test_an_old_updater_named_in_capitals_keeps_it_on(tmp_path):
    # Warp Studio lowercases the name before it decides to stay off.
    _write_warp_studio(tmp_path)
    _write_pyproject(tmp_path / "civitai-updater", "Civitai-Updater", "1.9.2")
    assert warp_studio_takes_over([tmp_path], tmp_path / "warppipe") is False


def test_a_disabled_old_updater_does_not_count(tmp_path):
    _write_warp_studio(tmp_path)
    _write_pyproject(tmp_path / ".disabled" / "civitai-updater", "civitai-updater", "1.9.2")
    _write_pyproject(tmp_path / "civitai-updater.disabled", "civitai-updater", "1.9.2")
    assert warp_studio_takes_over([tmp_path], tmp_path / "warppipe") is True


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
