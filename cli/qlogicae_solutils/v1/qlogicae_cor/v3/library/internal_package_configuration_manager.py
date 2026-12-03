__all__ = (
    "InternalPackageConfigurationManager",
)

_pathlib = None
_InternalPackageConfigurationManager = None

def _allocate():
    global _allocate
    global _InternalPackageConfigurationManager

    from .abstract_manager import AbstractManager

    class __InternalPackageConfigurationManager(AbstractManager()):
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
                self._properties = (
                    self.read_file_data()
                )

            return True

        def read_file_data(self):
            if not isinstance(self._target_filesystem_path, (str, _pathlib.Path)):
                raise TypeError("")

            data = {}
            with self._target_filesystem_path.open(
                    mode="r",
                    encoding="utf-8",
                ) as file:
                    data = (
                        _json.load(file) or {}
                    )

            return data

        def write_file_data(self, data):
            if not isinstance(self._target_filesystem_path, (str, _pathlib.Path)):
                raise TypeError("")

            if not isinstance(data, (dict)):
                raise TypeError("")

            with self._target_filesystem_path.open(
                    mode="w",
                    encoding="utf-8",
                ) as file:
                    _json().dump(
                        data,
                        file,
                        indent=4,
                        ensure_ascii=False,
                        sort_keys=False,
                    )

            return True

        def write_file_data_property(self, key, value):
            if not isinstance(self._target_filesystem_path, (str, _pathlib.Path)):
                raise TypeError("")

            if not isinstance(key, (str)):
                raise TypeError("")

            data = (
                self.read_file_data()
            )
            data[key] = value

            self.write_file_data(
                data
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


    _InternalPackageConfigurationManager = __InternalPackageConfigurationManager
    _allocate = lambda: None


def InternalPackageConfigurationManager():
    if _InternalPackageConfigurationManager is None:
        _allocate()

    return _InternalPackageConfigurationManager


# InternalPackageConfigurationManager()

