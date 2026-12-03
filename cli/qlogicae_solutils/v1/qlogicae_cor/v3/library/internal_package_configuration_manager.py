__all__ = (
    "InternalPackageConfigurationManager",
)

_json = None
_pathlib = None
_InternalPackageConfigurationManager = None

def _allocate():
    global _allocate
    global _InternalPackageConfigurationManager

    from .abstract_manager import AbstractManager

    class __InternalPackageConfigurationManager(AbstractManager()):
        __slots__ = (
            "_data",
            "_valid_throw_output_types",
            "_target_filesystem_path",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _pathlib

            self._target_filesystem_path = ""
            self._data = {}

            if _pathlib:
                return True

            global _json

            import json
            import pathlib

            _json = (
                json
            )
            _pathlib = (
                pathlib
            )

            self._valid_throw_output_types = {
                "exception",
                "simplified",
            }
            self._target_filesystem_path = (
                _pathlib.Path(__file__).parent.parent /
                "configuration" /
                "root.json"
            )
            self._data = (
                self.read_file_data()
            )
            
            return True

        def read_file_data(self):
            self.throw_if_invalid_instance(
                self._target_filesystem_path, (str, _pathlib.Path)
            )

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
            self.throw_if_invalid_instance(
                self._target_filesystem_path, (str, _pathlib.Path)
            )
            self.throw_if_invalid_instance(data, (dict))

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
            self.throw_if_invalid_instance(
                self._target_filesystem_path, (str, _pathlib.Path)
            )
            self.throw_if_invalid_instance(key, (str))

            data = (
                self.read_file_data()
            )
            data[key] = value

            self.write_file_data(
                data
            )

            return True

        @property
        def data(self):
            return self._data

        @data.setter
        def data(self, value):
            self.throw_if_invalid_instance(value, (dict))

            self._data = value

        def read_is_import_pre_allocated(self):
            value = (
                self._data
                    .get("is_import_pre_allocated")
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        def read_is_debug_enabled(self):
            value = (
                self._data
                    .get("is_debug_enabled")
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        def read_is_debug_console_log_enabled(self):
            value = (
                self._data
                    .get("is_debug_enabled") or
                self._data
                    .get("is_debug_console_log_enabled")
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        def read_is_debug_file_log_enabled(self):
            value = (
                self._data
                    .get("is_debug_enabled") or
                self._data
                    .get("is_debug_file_log_enabled")
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        def read_is_try_catch_wrap_enabled(self):
            value = (
                self._data
                    .get("is_try_catch_wrap_enabled")
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        def read_is_try_catch_throw_enabled(self):
            value = (
                self._data
                    .get("is_try_catch_throw_enabled")
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        def read_try_catch_on_throw_output_type(self):
            value = (
                self._data
                    .get("try_catch_on_throw_output_type", "exception")                    
            )
            self.throw_if_not_item(
                value,
                self._valid_throw_output_types
            )            

            return value

        def display_on_throw_output(self, exception_object):
            self.throw_if_invalid_instance(
                exception_object, (Exception)
            )

            value = (
                self.read_try_catch_on_throw_output_type()
            )

            match value:
                case "exception":
                    print(exception_object)
                    return True

                case "simplified":
                    print(
                        f"Something went wrong. "
                        "To enabled full troubleshooting capabilities, "
                        "please inspect "
                        f"'{self._target_filesystem_path}', "
                        f"and set 'is_debug_enabled' to 'true'. "
                        f"Re-execute the previous failed command."
                    )
                    return True

                case _:
                    raise AttributeError(
                        "'try_catch_on_throw_output_type' "
                        f"property must either be: {self._valid_throw_output_types}"
                    )

            return True            

    _InternalPackageConfigurationManager = __InternalPackageConfigurationManager
    _allocate = lambda: None


def InternalPackageConfigurationManager():
    if _InternalPackageConfigurationManager is None:
        _allocate()

    return _InternalPackageConfigurationManager


# InternalPackageConfigurationManager()

