__all__ = (
    "InternalsConfigurationManager",
)

_json = None
_pathlib = None
_InternalsConfigurationManager = None
_RedundantImplementationManager = None

def _allocate():
    global _allocate
    global _InternalsConfigurationManager

    class __InternalsConfigurationManager:
        __slots__ = (
            "_data",
            "_valid_throw_output_types",
            "_target_filesystem_path",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        @property
        def data(self):
            return self._data

        @data.setter
        def data(self, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                value, (dict)
            )

            self._data = value

        @property
        def valid_throw_output_types(self):
            return self._valid_throw_output_types

        @valid_throw_output_types.setter
        def valid_throw_output_types(self, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                value, (set)
            )

            self._valid_throw_output_types = value

        @property
        def target_filesystem_path(self):
            return self._target_filesystem_path

        @target_filesystem_path.setter
        def target_filesystem_path(self, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                value, (str, _pathlib().Path)
            )

            self._target_filesystem_path = value

        @classmethod
        def read_singleton(cls):
            if cls.__dict__.get("_singleton") is None:
                cls._singleton = cls()

            return cls._singleton

        def construct(self):
            global _pathlib

            self._target_filesystem_path = ""
            self._data = {}

            if _pathlib:
                return True

            import json
            import pathlib
            from .redundant_implementation_manager import (
                RedundantImplementationManager
            )
            
            global _json
            global _RedundantImplementationManager
            
            _json = (
                json
            )
            _pathlib = (
                pathlib
            )
            _RedundantImplementationManager = (
                RedundantImplementationManager
            )
            
            self._valid_throw_output_types = {
                "exception",
                "simplified",
            }
            self._target_filesystem_path = (
                _pathlib.Path(__file__).parent.parent /
                "configuration" /
                "internals.json"
            )
            self._data = (
                self.read_file_data()
            )
            
            return True

        def read_file_data(self):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            result = redundant_implementation_manager.read_json_file(
                self._target_filesystem_path,
            )

            return result

        def write_file_data(self, data):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            result = redundant_implementation_manager.write_json_file(
                self._target_filesystem_path,
                data,
            )

            return result

        def write_file_data_property(self, key, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            result = redundant_implementation_manager.write_json_file_property(
                self._target_filesystem_path,
                key,
                value,
            )

            return result

        def read_one_data(self, key):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                key, (str)
            )

            value = (
                self._data.get(key, "") or ""
            )

            return value

        def write_one_data(self, key, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                key, (str)
            )

            self._data[key] = value
            
            return True

        def read_debug_is_enabled(self):
            value = (
                ((self._data.get("debug", {}) or {}).get("is_enabled", True))
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_macros(self):
            value = (
                ((self._data.get("debug", {}) or {}).get("macros", tuple()) or tuple())
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_console_is_enabled(self):
            value = (
                (
                    self.read_debug_is_enabled()
                ) or
                (
                    ((self._data.get("debug", {}) or {})
                        .get("console", {}) or {})
                        .get("is_enabled", True)
                )
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_file_is_enabled(self):
            value = (
                (
                    self.read_debug_is_enabled()
                ) or
                (
                    ((self._data.get("debug", {}) or {})
                        .get("file", {}) or {})
                        .get("is_enabled", True)     
                )
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_pagination_is_enabled(self):
            value = (
                ((self._data.get("debug", {}) or {})
                    .get("pagination", {}) or {})
                    .get("is_enabled", False)
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_pagination_count(self):
            value = (
                ((self._data.get("debug", {}) or {})
                    .get("pagination", {}) or {})
                    .get("count", 10)
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (int)
            )

            return value

        def read_debug_properties(self):
            value = (
                ((self._data.get("debug", {}) or {})
                    .get("properties", tuple()) or tuple())
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_filter_is_enabled(self):
            value = (
                ((self._data.get("debug", {}) or {})
                    .get("filter", {}) or {})
                    .get("is_enabled", True)
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_filter_included(self):
            value = (
                (((self._data.get("debug", {}) or {})
                    .get("filter", {}) or {})
                    .get("included", tuple()) or tuple())
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_filter_excluded(self):
            value = (
                (((self._data.get("debug", {}) or {})
                    .get("filter", {}) or {})
                    .get("excluded", tuple()) or tuple())
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_console_is_enabled(self):
            value = (
                ((self._data.get("debug", {}) or {})
                    .get("console", {}) or {})
                    .get("is_enabled", True)
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_console_formats(self):
            value = (
                (((self._data.get("debug", {}) or {})
                    .get("console", {}) or {})
                    .get("formats", []) or [])
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_console_properties(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("console", {}) or {})
                    .get("properties", tuple())) or tuple())
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_file_properties(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("properties", tuple())) or tuple())
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_file_is_enabled(self):
            value = (
                ((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("is_enabled", True)
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_file_is_immediate(self):
            value = (
                ((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("is_immediate", True)
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_file_internal_is_enabled(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("internal", {}) or {})
                    .get("is_enabled", True))
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_file_internal_formats(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("internal", {}) or {})
                    .get("formats", []) or [])
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_file_internal_format_folder_paths(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("internal", {}) or {})
                    .get("format_folder_paths", []) or [])
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_file_internal_custom_file_paths(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("internal", {}) or {})
                    .get("custom_file_paths", []) or [])
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_file_external_is_enabled(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("external", {}) or {})
                    .get("is_enabled", True))
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_debug_file_external_formats(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("external", {}) or {})
                    .get("formats", []) or [])
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_file_external_format_folder_paths(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("external", {}) or {})
                    .get("format_folder_paths", []) or [])
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_debug_file_external_custom_file_paths(self):
            value = (
                ((((self._data.get("debug", {}) or {})
                    .get("file", {}) or {})
                    .get("external", {}) or {})
                    .get("custom_file_paths", []) or [])
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (tuple, list)
            )

            return value

        def read_import_is_pre_allocated(self):
            value = (
                (self._data.get("import", {}) or {})
                    .get("is_pre_allocated", False)
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_decorator_is_enabled(self):
            value = (
                (self._data.get("decorator", {}) or {})
                    .get("is_enabled", True)
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_decorator_try_catch_is_enabled(self):
            value = (
                ((self._data.get("decorator", {}) or {})
                    .get("try_catch", {}) or {})
                    .get("is_enabled", True)
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_decorator_try_catch_throw_is_enabled(self):
            value = (
                ((((self._data.get("decorator", {}) or {})
                    .get("try_catch", {}) or {})
                    .get("throw", {}) or {})
                    .get("is_enabled", True))
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_decorator_try_catch_throw_type(self):
            value = (
                ((((self._data.get("decorator", {}) or {})
                    .get("try_catch", {}) or {})
                    .get("throw", {}) or {})
                    .get("type", "exception") or "exception")               
            )

            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            redundant_implementation_manager.throw_if_not_collection_item(
                value,
                self._valid_throw_output_types
            )            

            return value


    _InternalsConfigurationManager = __InternalsConfigurationManager
    _allocate = lambda: None


def InternalsConfigurationManager():
    if _InternalsConfigurationManager is None:
        _allocate()

    return _InternalsConfigurationManager


# InternalsConfigurationManager()


#     "type": "timestamp_datetime",
#     "timezone": "utc",
#     "is_enabled": true,
#     "format": "%Y-%m-%dT%H-%M-%S"
# },
# {
#     "type": "timestamp_datetime",
#     "timezone": "local",
#     "is_enabled": true,
#     "format": "%Y-%m-%dT%H-%M-%S"
# },
