__all__ = (
    "DebugDataManager",
)

_DebugDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _DebugDataManager

    from .base_data_manager import (
        BaseDataManager
    )

    class __DebugDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "debug"
            })

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({})
            )


    _DebugDataManager = __DebugDataManager
    _allocate = lambda: None


def DebugDataManager():
    if _DebugDataManager is None:
        _allocate()

    return _DebugDataManager
