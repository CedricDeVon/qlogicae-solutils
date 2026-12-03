__all__ = (
    "InternalDataManager",
)

_pathlib = None
_InternalDataManager = None

def _allocate():
    global _allocate
    global _InternalDataManager

    from .abstract_manager import AbstractManager

    class __InternalDataManager(AbstractManager()):
        __slots__ = (
            "_properties",
            "_target_filesystem_path",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _pathlib

            self._target_filesystem_path = ""
            self._properties = {}

            if not _pathlib:
                global _json

                import json
                import pathlib

                _json = (
                    json
                )
                _pathlib = (
                    pathlib
                )

                self._target_filesystem_path = (
                    _pathlib.Path(__file__).parent.parent /
                    "configuration" /
                    "root.json"
                )
            
                with self._target_filesystem_path.open(
                    mode="r",
                    encoding="utf-8",
                ) as file:
                    self._properties = (
                        _json.load(file) or {}
                    )

            return True

        @property
        def properties(self):
            return self._properties

        @properties.setter
        def properties(self, value):
            if not isinstance(value, (dict)):
                raise TypeError("")

            self._properties = value

        def read_is_import_pre_allocated(self):
            return (
                self._properties
                    .get("is_import_pre_allocated", False)
            )

        def read_is_debug_enabled(self):
            return (
                self._properties
                    .get("is_debug_enabled", False)
            )

        def read_is_debug_console_log_enabled(self):
            return (
                self._properties
                    .get("is_debug_enabled", False) or
                self._properties
                    .get("is_debug_console_log_enabled", False)
            )

        def read_is_debug_file_log_enabled(self):
            return (
                self._properties
                    .get("is_debug_enabled", False) or
                self._properties
                    .get("is_debug_file_log_enabled", False)
            )

        def read_is_application_entry_method_try_catch_throw_enabled(self):
            return (
                self._properties
                    .get("is_application_entry_method_try_catch_throw_enabled", True)
            )


    _InternalDataManager = __InternalDataManager
    _allocate = lambda: None


def InternalDataManager():
    if _InternalDataManager is None:
        _allocate()

    return _InternalDataManager


# InternalDataManager()

