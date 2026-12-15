__all__ = (
    "InternalsConfigurationManager",
)

_time = None
_pathlib = None
_InternalsConfigurationManager = None
_RedundantImplementationManager = None

def _allocate():
    global _allocate
    global _InternalsConfigurationManager

    class __InternalsConfigurationManager:
        __slots__ = (
            "_macros",
            "_build_mode_data",
            "_valid_macros_types",
            "_internals_configuration_data",
            "_build_mode_configuration_filesystem_path",
            "_internals_configuration_filesystem_path",
            "_valid_throw_output_types",
            "_valid_build_modes",
        )

        def __init__(self):
            self.construct()

        @property
        def valid_macros_types(self):
            return self._valid_macros_types

        @valid_macros_types.setter
        def valid_macros_types(self, value):
            self.throw_if_invalid_instance(value, (set))
            
            self._valid_macros_types = value

        @property
        def valid_build_modes(self):
            return self._valid_build_modes

        @valid_build_modes.setter
        def valid_build_modes(self, value):
            self.throw_if_invalid_instance(value, (set))
            
            self._valid_build_modes = value

        @property
        def macros(self):
            return self._macros

        @macros.setter
        def macros(self, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                value, (dict)
            )
            
            self._macros = value

        @property
        def internals_configuration_data(self):
            return self._internals_configuration_data

        @internals_configuration_data.setter
        def internals_configuration_data(self, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                value, (dict)
            )

            self._internals_configuration_data = value

        @property
        def build_mode_data(self):
            return self._build_mode_data

        @build_mode_data.setter
        def build_mode_data(self, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                value, (dict)
            )

            self._build_mode_data = value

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
        def build_mode_configuration_filesystem_path(self):
            return self._build_mode_configuration_filesystem_path

        @build_mode_configuration_filesystem_path.setter
        def build_mode_configuration_filesystem_path(self, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                value, (str, _pathlib().Path)
            )

            self._build_mode_configuration_filesystem_path = value

        @property
        def internals_configuration_filesystem_path(self):
            return self._internals_configuration_filesystem_path

        @internals_configuration_filesystem_path.setter
        def internals_configuration_filesystem_path(self, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            redundant_implementation_manager.throw_if_invalid_instance(
                value, (str, _pathlib().Path)
            )

            self._internals_configuration_filesystem_path = value

        @classmethod
        def read_singleton(cls):
            if cls.__dict__.get("_singleton") is None:
                cls._singleton = cls()

            return cls._singleton

        def construct(self):
            global _pathlib

            self._macros = {}
            self._internals_configuration_filesystem_path = ""
            self._internals_configuration_data = {}
            self._build_mode_configuration_filesystem_path = ""
            self._build_mode_data = {}
            self._valid_throw_output_types = {
                "exception",
                "simplified",
            }
            self._valid_macros_types = {
                "value",
                "timestamp_raw",
                "timestamp_date",
            }
            self._valid_build_modes = {
                "debug",
                "release",
            }
            

            if _pathlib:
                return True

            from .redundant_implementation_manager import (
                RedundantImplementationManager
            )
            import pathlib
            import time
            
            global _RedundantImplementationManager
            global _time            
            
            _time = (
                time
            )
            _pathlib = (
                pathlib
            )
            _RedundantImplementationManager = (
                RedundantImplementationManager
            )
            
            self._internals_configuration_filesystem_path = (
                self.setup_internals_configuration_filesystem_path()
            )
            self._internals_configuration_data = (
                self.setup_internals_configuration_data()
            )

            self._build_mode_configuration_filesystem_path = (
                self.setup_build_mode_configuration_filesystem_path()
            )
            self._build_mode_data = (
                self.setup_build_mode_configuration_data()
            )            

            self._macros = (
                self.setup_macros()
            )            
            
            return True

        def read_internals_configuration_filesystem_path(self):
            return (
                self._internals_configuration_filesystem_path
            )

        def read_build_mode_configuration_filesystem_path(self):
            return (
                self._build_mode_configuration_filesystem_path
            )

        def setup_internals_configuration_filesystem_path(self):
            return (
                _pathlib.Path(__file__).parent.parent /
                "configuration" /
                "internals.json"
            )

        def setup_build_mode_configuration_filesystem_path(self):
            build_mode = (
                (self._internals_configuration_data
                    .get("build_mode", "") or "")
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                build_mode
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                build_mode, (str)
            )
            redundant_implementation_manager.throw_if_not_collection_item(
                build_mode, self._valid_build_modes
            )

            return (
                _pathlib.Path(__file__).parent.parent /
                "configuration" /
                "build_mode" /
                f"{build_mode}.json"
            )

        def setup_internals_configuration_data(self):
            return (
                self.read_file_data(
                    self._internals_configuration_filesystem_path
                )
            )

        def setup_build_mode_configuration_data(self):
            return (
                self.read_file_data(
                    self._build_mode_configuration_filesystem_path
                )
            )

        def setup_macros(self):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            macros_items = (
                self.read_macros_items()
            )
            macros = {}
            for macros_item in macros_items:
                redundant_implementation_manager.throw_if_undefined(
                    macros_item
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    macros_item, (dict)
                )

                is_enabled = (
                    self.read_macros_value(
                        macros_item, "is_enabled"
                    )
                )
                if not is_enabled:
                    continue

                type_value = (
                    self.read_macros_value(
                        macros_item, "type"
                    )
                )                
                name = (
                    self.read_macros_value(
                        macros_item, "name"
                    )
                )
                macros_value = (
                    self.read_macros_type_value(
                        macros_item, type_value
                    )
                )            

                macros[name] = (
                    macros_value
                )

            return macros

        def read_macros_value(self, data, property_name):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                data
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                data, (dict)
            )
            redundant_implementation_manager.throw_if_undefined(
                property_name
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                property_name, (str)
            )

            result = ""
            match property_name:
                case "is_enabled":
                    result = (
                        data.get(property_name, True)
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        result, (bool)
                    )

                case "name":
                    result = (
                        data.get(property_name, data.get("type", "")) or data.get("type", "")
                    )                    
                    redundant_implementation_manager.throw_if_undefined(
                        result
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        result, (str)
                    )

                case "type":
                    result = (
                        data.get(property_name, "") or ""
                    )                    
                    redundant_implementation_manager.throw_if_undefined(
                        result
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        result, (str)
                    )
                    redundant_implementation_manager.throw_if_not_collection_item(
                        result, self._valid_macros_types
                    )

            return result

        def read_macros_type_value(self, data, property_name):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                data
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                data, (dict)
            )
            redundant_implementation_manager.throw_if_undefined(
                property_name
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                property_name, (str)
            )

            result = ""
            match property_name:
                case "value":
                    result = (
                        data.get(
                            property_name, ""
                        ) or ""
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        result
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        result, (str)
                    )

                case "timestamp_raw":
                    result = (
                        f"{_time.time_ns()}"
                    )

                case "timestamp_date":
                    default_timezone_type = (
                        redundant_implementation_manager
                            .read_default_timezone_type()
                    )
                    timezone_type = (
                        data.get(
                            "timezone_type",
                            default_timezone_type
                        ) or default_timezone_type
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        timezone_type
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        timezone_type, (str)
                    )

                    default_timezone_format = (
                        redundant_implementation_manager
                            .read_default_timezone_format()
                    )
                    timezone_format = (
                        data.get(
                            "timezone_format",
                            default_timezone_format
                        ) or default_timezone_format
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        timezone_format
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        timezone_format, (str)
                    )

                    default_time_unit = (
                        redundant_implementation_manager
                            .read_default_time_unit()
                    )
                    time_unit = (
                        data.get(
                            "time_unit",
                            default_time_unit
                        ) or default_time_unit
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        time_unit
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        time_unit, (str)
                    )

                    result = (
                        redundant_implementation_manager
                            .generate_current_timestamp({
                                "timezone_format": timezone_format,
                                "timezone_type": timezone_type,
                                "time_unit": time_unit,
                            })
                    )

                case _:
                    redundant_implementation_manager.throw_if_not_collection_item(
                        property_name, self._valid_macros_types
                    )

            return result

        def read_file_data(self, filesystem_path):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            result = redundant_implementation_manager.read_json_file(
                filesystem_path,
            )

            return result

        def write_file_data(self, data):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            result = redundant_implementation_manager.write_json_file(
                self._internals_configuration_filesystem_path,
                data,
            )

            return result

        def write_file_data_property(self, key, value):
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            result = redundant_implementation_manager.write_json_file_property(
                self._internals_configuration_filesystem_path,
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
                self._build_mode_data.get(key, "") or ""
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

            self._build_mode_data[key] = value
            
            return True

        def read_debug_is_enabled(self):
            value = (
                ((self._build_mode_data.get("debug", {}) or {}).get("is_enabled", True))
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )
            
            redundant_implementation_manager.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        def read_macros(self):
            return (
                self._macros
            )

        def read_macros_items(self):
            value = (
                ((self._build_mode_data.get("macros", {}) or {})
                    .get("items", tuple()) or tuple())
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
                    ((self._build_mode_data.get("debug", {}) or {})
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
                    ((self._build_mode_data.get("debug", {}) or {})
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
                ((self._build_mode_data.get("debug", {}) or {})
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
                ((self._build_mode_data.get("debug", {}) or {})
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
                ((self._build_mode_data.get("debug", {}) or {})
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
                ((self._build_mode_data.get("debug", {}) or {})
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
                (((self._build_mode_data.get("debug", {}) or {})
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
                (((self._build_mode_data.get("debug", {}) or {})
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
                ((self._build_mode_data.get("debug", {}) or {})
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
                (((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                ((self._build_mode_data.get("debug", {}) or {})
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
                ((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                ((((self._build_mode_data.get("debug", {}) or {})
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
                (self._build_mode_data.get("import", {}) or {})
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
                (self._build_mode_data.get("decorator", {}) or {})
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
                ((self._build_mode_data.get("decorator", {}) or {})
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
                ((((self._build_mode_data.get("decorator", {}) or {})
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
                ((((self._build_mode_data.get("decorator", {}) or {})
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
