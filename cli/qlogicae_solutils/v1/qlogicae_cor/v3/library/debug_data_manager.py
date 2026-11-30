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
                self.base_setup_plugin_data({
                    "data": {
                        "options": {
                            "is_enabled": True,
                        }
                    }
                })
            )

        def read_is_enabled(self):
            return (
                self.read_one_data(
                    ("options", "is_enabled",),
                )
            )

        def write_is_enabled(self, value):
            return (
                self.write_one_data(
                    ("options", "is_enabled",),
                    value,
                )
            )


    _DebugDataManager = __DebugDataManager
    _allocate = lambda: None


def DebugDataManager():
    if _DebugDataManager is None:
        _allocate()

    return _DebugDataManager
