"""
ComfyUI entrypoint for WarpPipe.

This is the last release. When Warp Studio is installed and will run, the package
stays off: no nodes, no web directory, no routes. Warp Studio switches itself off
while a Civitai Updater before 1.10.0 is active, so WarpPipe then stays on.
warp_pipe registers its routes when it is imported, so it is only imported when
the package stays on.
"""

import logging

_log = logging.getLogger(__name__)


def _warp_studio_takes_over():
    try:
        import folder_paths  # type: ignore

        if __package__:
            from .successor import warp_studio_takes_over
        else:
            # Support direct import smoke tests from the node-pack root.
            from successor import warp_studio_takes_over

        from pathlib import Path

        return warp_studio_takes_over(
            [Path(p) for p in folder_paths.get_folder_paths("custom_nodes")],
            Path(__file__).resolve().parent,
        )
    except ImportError:
        return False  # not running inside ComfyUI
    except Exception as exc:  # never break the import
        _log.warning("WarpPipe could not check for Warp Studio: %s", exc)
        return False


if _warp_studio_takes_over():
    NODE_CLASS_MAPPINGS = {}
    NODE_DISPLAY_NAME_MAPPINGS = {}
    __all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
    _log.info(
        "WarpPipe stays off: Warp Studio is installed and does everything this package did. "
        "You can uninstall WarpPipe."
    )
else:
    if __package__:
        from . import warp_pipe as _warp_pipe
    else:
        # Support direct import smoke tests from the node-pack root.
        import warp_pipe as _warp_pipe

    WEB_DIRECTORY = _warp_pipe.WEB_DIRECTORY

    if hasattr(_warp_pipe, "comfy_entrypoint"):
        comfy_entrypoint = _warp_pipe.comfy_entrypoint
        __all__ = ["WEB_DIRECTORY", "comfy_entrypoint"]
    else:
        NODE_CLASS_MAPPINGS = _warp_pipe.NODE_CLASS_MAPPINGS
        NODE_DISPLAY_NAME_MAPPINGS = _warp_pipe.NODE_DISPLAY_NAME_MAPPINGS
        __all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
