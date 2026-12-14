__all__ = (
    "DebugManager",
)

_DebugManager = None

_re = None
_time = None
_inspect = None
_pathlib = None
_ImportManager = None
_InternalsConfigurationManager = None
_RedundantImplementationManager = None


def _allocate():
    global _allocate
    global _DebugManager

    class __DebugManager:
        __slots__ = (
            "_raw_checkpoint_logs",
            "_checkpoint_states",
            "_valid_checkpoint_types",
            "_valid_checkpoint_log_formats",
            "_valid_checkpoint_log_property_types",
            "_valid_macros_types",
            "_current_pagination_count",
            "_macros",
        )

        def __init__(self):
            self.construct()

        @property
        def macros(self):
            return self._macros

        @macros.setter
        def macros(self, value):
            self.throw_if_invalid_instance(value, (dict))
            
            self._macros = value

        @property
        def current_pagination_count(self):
            return self._current_pagination_count

        @current_pagination_count.setter
        def current_pagination_count(self, value):
            self.throw_if_invalid_instance(value, (int))
            
            self._current_pagination_count = value

        @property
        def raw_checkpoint_logs(self):
            return self._raw_checkpoint_logs

        @raw_checkpoint_logs.setter
        def raw_checkpoint_logs(self, value):
            self.throw_if_invalid_instance(value, (tuple, list))
            
            self._raw_checkpoint_logs = value

        @property
        def checkpoint_states(self):
            return self._checkpoint_states

        @checkpoint_states.setter
        def checkpoint_states(self, value):
            self.throw_if_invalid_instance(value, (dict))
            
            self._checkpoint_states = value

        @property
        def valid_macros_types(self):
            return self._valid_macros_types

        @valid_macros_types.setter
        def valid_macros_types(self, value):
            self.throw_if_invalid_instance(value, (set))
            
            self._valid_macros_types = value

        @property
        def valid_checkpoint_types(self):
            return self._valid_checkpoint_types

        @valid_checkpoint_types.setter
        def valid_checkpoint_types(self, value):
            self.throw_if_invalid_instance(value, (set))
            
            self._valid_checkpoint_types = value

        @property
        def valid_checkpoint_log_property_types(self):
            return self._valid_checkpoint_log_property_types

        @valid_checkpoint_log_property_types.setter
        def valid_checkpoint_log_property_types(self, value):
            self.throw_if_invalid_instance(value, (set))
            
            self._valid_checkpoint_log_property_types = value

        @property
        def valid_checkpoint_log_formats(self):
            return self._valid_checkpoint_log_formats

        @valid_checkpoint_log_formats.setter
        def valid_checkpoint_log_formats(self, value):
            self.throw_if_invalid_instance(value, (set))
            
            self._valid_checkpoint_log_formats = value

        @classmethod
        def read_singleton(cls):
            if cls.__dict__.get("_singleton") is None:
                cls._singleton = cls()

            return cls._singleton

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _re
                global _time
                global _inspect
                global _pathlib
                global _InternalsConfigurationManager
                global _RedundantImplementationManager

                _ImportManager = (
                    ImportManager
                )

                _re = (
                    _ImportManager().read_singleton().import_module(
                        path="re"
                    )                    
                )
                _time = (
                    _ImportManager().read_singleton().import_module(
                        path="time"
                    )                    
                )
                _inspect = (
                    _ImportManager().read_singleton().import_module(
                        path="inspect"
                    )                    
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib"
                    )                    
                )
                _InternalsConfigurationManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.internals_configuration_manager",
                        member="InternalsConfigurationManager",
                        is_member_callable=True
                    )
                )
                _RedundantImplementationManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.redundant_implementation_manager",
                        member="RedundantImplementationManager",
                        is_member_callable=True
                    )                    
                )

            self._raw_checkpoint_logs = []
            self._checkpoint_states = {}
            self._current_pagination_count = 0
            self._valid_checkpoint_types = { "start", "end" }
            self._valid_checkpoint_log_property_types = {
                "name",
                "call_count",
                "checkpoint_count",
                "raw_timestamp_start",
                "raw_timestamp_end",
                "module_name",
                "class_name",
                "method_name",
                "method_name",
                "method_reference",
                "level",
                "message",
                "checkpoint_type",
                "raw_runtime_duration",
                "raw_rss_delta_status",
                "raw_rss_delta_statm",
                "raw_rss_maxrss",
                "timestamp_datetime",
                "timestamp_datetime"
            }
            self._valid_checkpoint_log_formats = {
                "text",
                "json"
            }
            self._valid_macros_types = {
                "value",
                "raw_timestamp",
                "timestamp_date",
            }
            self._macros = {}

            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )

            debug_macros = (
                internals_configuration_manager
                    .read_debug_macros()
            )
            for debug_macros_value in debug_macros:
                if not debug_macros_value:
                    continue

                redundant_implementation_manager.throw_if_invalid_instance(
                    debug_macros_value, (dict)
                )

                is_enabled = (
                    debug_macros_value.get(
                        "is_enabled", True
                    )
                )
                if not is_enabled:
                    continue

                type_value = (
                    debug_macros_value.get(
                        "type", ""
                    ) or ""
                )
                redundant_implementation_manager.throw_if_undefined(
                    type_value
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    type_value, (str)
                )
                redundant_implementation_manager.throw_if_not_collection_item(
                    type_value, self._valid_macros_types
                )

                name = (
                    debug_macros_value.get(
                        "name", type_value
                    ) or type_value
                )
                redundant_implementation_manager.throw_if_undefined(
                    name
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    name, (str)
                )

                value = ""
                match type_value:
                    case "value":
                        value = (
                            debug_macros_value.get(
                                "value", ""
                            ) or ""
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            value
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (str)
                        )

                    case "raw_timestamp":
                        value = (
                            f"{_time().time_ns()}"
                        )

                    case "timestamp_date":
                        timezone_type = (
                            debug_macros_value.get(
                                "timezone_type", "utc"
                            ) or "utc"
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            timezone_type
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            timezone_type, (str)
                        )
                        timezone_format = (
                            debug_macros_value.get(
                                "timezone_format", "%Y-%m-%dT%H-%M-%S"
                            ) or "%Y-%m-%dT%H-%M-%S"
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            timezone_format
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            timezone_format, (str)
                        )
                        time_unit = (
                            debug_macros_value.get(
                                "time_unit", "ns"
                            ) or "ns"
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            time_unit
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            time_unit, (str)
                        )

                        value = (
                            redundant_implementation_manager
                                .generate_current_timestamp({
                                    "timezone_format": timezone_format,
                                    "timezone_type": timezone_type,
                                    "time_unit": time_unit,
                                })
                        )

                    case _:
                        redundant_implementation_manager.throw_if_not_collection_item(
                            type_value, self._valid_macros_types
                        )

                self._macros[name] = (
                    value
                )

            return True

        def setup_decorator_checkpoint_state(self, decorator_kwargs, **kwargs):
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                decorator_kwargs, (dict)
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                kwargs, (dict)
            )

            method_reference = (
                kwargs.get("method_reference", None) or None
            )
            redundant_implementation_manager.throw_if_invalid_callable(
                method_reference
            )
            if method_reference in self._checkpoint_states:
                return True

            file_reference = (
                (
                    _inspect().getfile(method_reference)
                    if method_reference
                    else ""
                )                
            )

            module_name = ""
            if method_reference:
                module_name = (
                    f"{method_reference.__module__}"
                )

            class_name = ""
            if method_reference:
                class_name = (
                    f"{method_reference.__qualname__.rsplit(".", 1)[0].split(".")[-1]}"
                )

            method_name = ""
            if method_reference:
                method_name = (
                    f"{method_reference.__name__}"
                )

            delimeter = ";"
            name = (
                f"{ f"module_name={module_name}{delimeter}" if module_name else "" }"
                f"{ f"class_name={class_name}{delimeter}" if class_name else "" }"
                f"{ f"method_name={method_name}{delimeter}" if method_name else "" }"
            )

            checkpoint_state = (
                {
                    "name": (
                        name
                    ),
                    "call_count": (
                        0
                    ),
                    "checkpoint_count": (
                        0
                    ),
                    "raw_timestamp_start": (
                        0
                    ),
                    "raw_timestamp_end": (
                        0
                    ),
                    "file_reference": (
                        file_reference
                    ),
                    "module_name": (
                        module_name
                    ),
                    "class_name": (
                        class_name
                    ),
                    "method_name": (
                        method_name
                    ),
                } |
                kwargs |
                decorator_kwargs
            )

            self._checkpoint_states[method_reference] = checkpoint_state

            return True

        def run_checkpoint(self, **kwargs):        
            raw_timestamp_end = _time().time_ns()
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )   
            raw_rss_delta_status = (
                redundant_implementation_manager.read_rss_via_status()
            )
            raw_rss_delta_statm = (
                redundant_implementation_manager.read_rss_via_statm()
            )
            raw_rss_maxrss = (
                redundant_implementation_manager.read_rss_maxrss()
            )
            
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                kwargs, (dict)
            )
            checkpoint_type = (
                kwargs.get(
                    "checkpoint_type", ""
                ) or ""
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_type, (str)
            )
            redundant_implementation_manager.throw_if_not_collection_item(
                checkpoint_type, self._valid_checkpoint_types
            )

            method_reference = (
                kwargs.get(
                    "method_reference", None
                )
            )
            redundant_implementation_manager.throw_if_invalid_callable(
                method_reference
            )
            redundant_implementation_manager.throw_if_not_collection_item(
                method_reference, self._checkpoint_states
            )

            checkpoint_state = (
                self._checkpoint_states.get(method_reference) or {}
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_state
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_state, (dict)
            )

            match checkpoint_type:
                case "start":
                    checkpoint_state["call_count"] += 1

                case "end":
                    checkpoint_state["raw_timestamp_end"] = (
                        raw_timestamp_end
                    )

                case _:
                    redundant_implementation_manager.throw_if_not_collection_item(
                        checkpoint_type, self._valid_checkpoint_types
                    )

            checkpoint_state["checkpoint_count"] += 1
            debug_properties = (
                internals_configuration_manager
                    .read_debug_properties()
            )

            checkpoint_log_data = {}
            for log_property in debug_properties:
                if not log_property:
                    continue

                redundant_implementation_manager.throw_if_invalid_instance(
                    log_property, (dict)
                )

                log_property_is_enabled = (
                    log_property.get("is_enabled", True)
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    log_property_is_enabled, (bool)
                )
                if not log_property_is_enabled:
                    continue

                log_property_type = (
                    log_property.get("type", "") or ""
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    log_property_type, (str)
                )
                redundant_implementation_manager.throw_if_undefined(
                    log_property_type
                )

                log_property_name = (
                    log_property.get("name", log_property_type) or log_property_type
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    log_property_name, (str)
                )
                redundant_implementation_manager.throw_if_undefined(
                    log_property_name
                )

                value = None
                match log_property_type:
                    case "name":
                        value = (
                            checkpoint_state["name"]
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (str)
                        )                        

                    case "call_count":
                        value = (
                            checkpoint_state["call_count"]
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (int)
                        )

                    case "checkpoint_count":
                        value = (
                            checkpoint_state["checkpoint_count"]
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (int)
                        )

                    case "raw_timestamp_start":
                        value = (
                            checkpoint_state["raw_timestamp_start"]
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (int)
                        )

                    case "raw_timestamp_end":
                        value = (
                            checkpoint_state["raw_timestamp_end"]
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (int)
                        )

                    case "file_reference":
                        value = (
                            checkpoint_state["file_reference"]
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (str)
                        )

                    case "module_name":
                        value = (
                            checkpoint_state["module_name"]
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (str)
                        )

                    case "class_name":
                        value = (
                            checkpoint_state["class_name"]
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (str)
                        )

                    case "method_name":
                        value = (
                            checkpoint_state["method_name"]
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (str)
                        )
                    
                    case "method_reference":
                        value = (
                            method_reference
                        )
        
                    case "level":
                        value = (
                            log_property.get("value", "debug") or "debug"
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (str)
                        )

                    case "message":
                        value = (
                            f"'{checkpoint_type}' checkpoint reached"
                        )                        

                    case "checkpoint_type":
                        value = (
                            checkpoint_type
                        )                        

                    case "raw_runtime_duration":
                        value = (
                            checkpoint_state["raw_timestamp_end"] - checkpoint_state["raw_timestamp_start"]
                            if checkpoint_state["raw_timestamp_end"]
                            else 0.0
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (int, float)
                        )                        

                    case "raw_rss_delta_status":
                        value = (
                            raw_rss_delta_status
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (int)
                        )                        

                    case "raw_rss_delta_statm":
                        value = (
                            raw_rss_delta_statm
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (int)
                        )                        

                    case "raw_rss_maxrss":
                        value = (
                            raw_rss_maxrss
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (int)
                        )

                    case "timestamp_datetime":
                        timezone_type = (
                            log_property.get(
                                "timezone_type",
                                "utc"
                            ) or "utc"
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            timezone_type, (str)
                        )                 
                        timezone_format = (
                            log_property.get(
                                "timezone_format",
                                "%Y-%m-%dT%H-%M-%S"
                            ) or "%Y-%m-%dT%H-%M-%S"
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            timezone_format, (str)
                        )
                        time_unit = (
                            log_property.get(
                                "time_unit",
                                "ns"
                            ) or "ns"
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            time_unit, (str)
                        )

                        value = (
                            redundant_implementation_manager
                                .generate_current_timestamp({
                                    "timezone_format": timezone_format,
                                    "timezone_type": timezone_type,
                                    "time_unit": time_unit,
                                })
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            value, (str)
                        )

                    case _:
                        redundant_implementation_manager.throw_if_not_collection_item(
                            log_property_type,
                            self._valid_checkpoint_log_property_types
                        )                        

                checkpoint_log_data[log_property_name] = (
                    value
                )

            filter_is_enabled = (
                internals_configuration_manager
                    .read_debug_filter_is_enabled()
            )
            if filter_is_enabled:
                filter_included_items = (
                    internals_configuration_manager
                        .read_debug_filter_included()
                )
                filter_excluded_items = (
                    internals_configuration_manager
                        .read_debug_filter_excluded()
                )
                if filter_included_items:
                    filter_result = (
                        any(
                            all(
                                _re().search(
                                    value,
                                    str(checkpoint_log_data.get(property_name, ""))
                                ) is not None
                                for property_name, value in filter_item.items()
                            )
                            for filter_item in filter_included_items
                        )
                    )
                    if not filter_result:
                        return True

                elif filter_excluded_items:
                    filter_result = (
                        any(
                            all(
                                _re().search(
                                    value,
                                    str(checkpoint_log_data.get(property_name, ""))
                                ) is not None
                                for property_name, value in filter_item.items()
                            )
                            for filter_item in filter_excluded_items
                        )
                    )
                    if filter_result:
                        return True        
            
            console_is_enabled = (
                internals_configuration_manager
                    .read_debug_console_is_enabled()
            )
            file_is_enabled = (
                internals_configuration_manager
                    .read_debug_file_is_enabled()
            )
            file_is_immediate = (
                internals_configuration_manager
                    .read_debug_file_is_immediate()
            )
            if console_is_enabled:
                console_formats = (
                    internals_configuration_manager
                        .read_debug_console_formats()
                )
                
                current_logs = []
                for console_format_data in console_formats:
                    if not console_format_data:
                        continue
                        
                    redundant_implementation_manager.throw_if_invalid_instance(
                        console_format_data, (dict)
                    )

                    console_format_data_is_enabled = (
                        console_format_data.get(
                            "is_enabled", True
                        )
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        console_format_data_is_enabled, (bool)
                    )

                    if not console_format_data_is_enabled:
                        continue

                    console_format_data_type = (
                        console_format_data.get(
                            "type", ""
                        ) or ""
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        console_format_data_type, (str)
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        console_format_data_type
                    )
                    redundant_implementation_manager.throw_if_not_collection_item(
                        console_format_data_type,
                        self._valid_checkpoint_log_formats
                    )

                    console_properties = (
                        console_format_data.get(
                            "properties",
                            checkpoint_log_data.keys()
                        ) or checkpoint_log_data.keys()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        console_properties, (tuple, list)
                    )

                    console_format_data_raw_color = (
                        console_format_data.get(
                            "raw_color", "\u001b[35m"
                        ) or "\u001b[35m"
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        console_format_data_raw_color, (str)
                    )
                    if not redundant_implementation_manager.is_styling_supported():
                        console_format_data_raw_color = ""

                    current_log = ""
                    match console_format_data_type:
                        case "text":                            
                            console_format_data_format = (
                                console_format_data.get(
                                    "format", ""
                                ) or ""
                            )                            
                            redundant_implementation_manager.throw_if_invalid_instance(
                                console_format_data_format, (str)
                            )
                            redundant_implementation_manager.throw_if_undefined(
                                console_format_data_format
                            )                            

                            current_log_filtered = console_format_data_format
                            for key in console_properties:
                                current_log_filtered = current_log_filtered.replace(
                                    f"${{{{ {key} }}}}", str(checkpoint_log_data.get(key, ""))
                                )

                            current_log = (
                                current_log_filtered
                            )

                        case "json":
                            current_log_filtered = {}
                            for key in console_properties:
                                current_log_filtered[key] = value

                            current_log = (
                                current_log_filtered
                            )

                        case _:
                            redundant_implementation_manager.throw_if_not_collection_item(
                                console_format_data_type,
                                self._valid_checkpoint_log_formats
                            )      

                    if console_format_data_raw_color:
                        current_log = (
                            f"{console_format_data_raw_color}{current_log}\033[0m"
                        )

                    current_logs.append(
                        current_log
                    )

                for current_log in current_logs:
                    redundant_implementation_manager.throw_if_undefined(
                        current_log
                    )

                    print(current_log)


            file_is_immediate = (
                internals_configuration_manager
                    .read_debug_file_is_immediate()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                file_is_immediate, (bool)
            )

            if file_is_enabled and not file_is_immediate:
                self._raw_checkpoint_logs.append(
                    checkpoint_log_data
                )

            elif file_is_enabled and file_is_immediate:
                file_internal_is_enabled = (
                    internals_configuration_manager
                        .read_debug_file_internal_is_enabled()
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    file_internal_is_enabled, (bool)
                )
                
                file_external_is_enabled = (
                    internals_configuration_manager
                        .read_debug_file_external_is_enabled()
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    file_external_is_enabled, (bool)
                )

                entry_executing_script_filesystem_path = (
                    redundant_implementation_manager
                        .read_entry_executing_script_filesystem_path()
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    entry_executing_script_filesystem_path, (_pathlib().Path, str)
                )

                if file_internal_is_enabled:
                    internal_formats = (
                        internals_configuration_manager
                            .read_debug_file_internal_formats()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        internal_formats, (tuple, list)
                    )                    
                    
                    for internal_format_item in internal_formats:
                        redundant_implementation_manager.throw_if_undefined(
                            internal_format_item
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            internal_format_item, (dict)
                        )

                        format_is_enabled = (
                            internal_format_item.get("is_enabled", True)
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_is_enabled, (bool)
                        )
                        if not format_is_enabled:
                            continue

                        format_type = (
                            internal_format_item.get("type", "") or ""
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            format_type
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_type, (str)
                        )
                        redundant_implementation_manager.throw_if_not_collection_item(
                            format_type,
                            self._valid_checkpoint_log_formats
                        )

                        format_properties = (
                            internal_format_item.get(
                                "properties",
                                checkpoint_log_data.keys()
                            ) or checkpoint_log_data.keys()
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_properties, (tuple, list)
                        )

                        format_outputs = (
                            internal_format_item.get("outputs", tuple()) or tuple()
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            format_outputs
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_outputs, (tuple, list)
                        )

                        current_log = ""
                        match format_type:
                            case "text":                                                                        
                                internal_format = (
                                    internal_format_item.get("format", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    internal_format
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    internal_format, (str)
                                )
                    
                                current_log_filtered = internal_format
                                for key in format_properties:
                                    current_log_filtered = current_log_filtered.replace(
                                        f"${{{{ {key} }}}}", str(checkpoint_log_data.get(key, ""))
                                    )

                                current_log = (
                                    current_log_filtered
                                )

                            case "json":
                                current_log_filtered = {}
                                for key in format_properties:
                                    current_log_filtered[key] = value

                                current_log = (
                                    current_log_filtered
                                )

                            case _:
                                redundant_implementation_manager.throw_if_not_collection_item(
                                    format_type,
                                    self._valid_checkpoint_log_formats
                                )

                        if format_outputs:
                            for format_output in format_outputs:
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output, (dict)
                                )

                                format_output_is_enabled = (
                                    format_output.get("is_enabled", True)
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_is_enabled, (bool)
                                )
                                if not format_output_is_enabled:
                                    continue

                                format_output_macros_name = (
                                    format_output.get("macros_name", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_macros_name
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_macros_name, (str)
                                )

                                format_output_macros_value = (
                                    self._macros.get(format_output_macros_name, "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_macros_value
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_macros_value, (str)
                                )

                                format_output_file_extension = (
                                    format_output.get("file_extension", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_file_extension
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_file_extension, (str)
                                )                                

                                format_folder_paths = (
                                    internals_configuration_manager
                                        .read_debug_file_internal_format_folder_paths()
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_folder_paths, (tuple, list)
                                )

                                for format_foler_path in format_folder_paths:
                                    redundant_implementation_manager.throw_if_undefined(
                                        format_foler_path
                                    )
                                    redundant_implementation_manager.throw_if_invalid_instance(
                                        format_foler_path, (str)
                                    )

                                    full_filesystem_path = (
                                        entry_executing_script_filesystem_path /
                                        format_foler_path /
                                        f"{format_output_macros_value}.{format_output_file_extension}"
                                    )

                                    match format_type:
                                        case "text":                                                                        
                                            redundant_implementation_manager.append_text_file(
                                                full_filesystem_path,
                                                current_log,
                                            )

                                        case "json":
                                            redundant_implementation_manager.append_json_file(
                                                full_filesystem_path,
                                                current_log,
                                            )

                                        case _:
                                            redundant_implementation_manager.throw_if_not_collection_item(
                                                format_type,
                                                self._valid_checkpoint_log_formats
                                            )             

                if file_external_is_enabled:
                    external_formats = (
                        internals_configuration_manager
                            .read_debug_file_external_formats()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        external_formats, (tuple, list)
                    )                    
                    

                    for external_format_item in external_formats:
                        redundant_implementation_manager.throw_if_undefined(
                            external_format_item
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            external_format_item, (dict)
                        )

                        format_is_enabled = (
                            external_format_item.get("is_enabled", True)
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_is_enabled, (bool)
                        )
                        if not format_is_enabled:
                            continue

                        format_type = (
                            external_format_item.get("type", "") or ""
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            format_type
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_type, (str)
                        )
                        redundant_implementation_manager.throw_if_not_collection_item(
                            format_type,
                            self._valid_checkpoint_log_formats
                        )

                        format_properties = (
                            external_format_item.get(
                                "properties",
                                checkpoint_log_data.keys()
                            ) or checkpoint_log_data.keys()
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_properties, (tuple, list)
                        )

                        format_outputs = (
                            external_format_item.get("outputs", tuple()) or tuple()
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            format_outputs
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_outputs, (tuple, list)
                        )

                        current_log = ""
                        match format_type:
                            case "text":                                                                        
                                external_format = (
                                    external_format_item.get("format", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    external_format
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    external_format, (str)
                                )
                    
                                current_log_filtered = external_format
                                for key in format_properties:
                                    current_log_filtered = current_log_filtered.replace(
                                        f"${{{{ {key} }}}}", str(checkpoint_log_data.get(key, ""))
                                    )

                                current_log = (
                                    current_log_filtered
                                )

                            case "json":
                                current_log_filtered = {}
                                for key in format_properties:
                                    current_log_filtered[key] = value

                                current_log = (
                                    current_log_filtered
                                )

                            case _:
                                redundant_implementation_manager.throw_if_not_collection_item(
                                    format_type,
                                    self._valid_checkpoint_log_formats
                                )

                        if format_outputs:
                            for format_output in format_outputs:
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output, (dict)
                                )

                                format_output_is_enabled = (
                                    format_output.get("is_enabled", True)
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_is_enabled, (bool)
                                )
                                if not format_output_is_enabled:
                                    continue

                                format_output_macros_name = (
                                    format_output.get("macros_name", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_macros_name
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_macros_name, (str)
                                )

                                format_output_macros_value = (
                                    self._macros.get(format_output_macros_name, "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_macros_value
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_macros_value, (str)
                                )

                                format_output_file_extension = (
                                    format_output.get("file_extension", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_file_extension
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_file_extension, (str)
                                )

                                format_folder_paths = (
                                    internals_configuration_manager
                                        .read_debug_file_external_format_folder_paths()
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_folder_paths, (tuple, list)
                                )

                                for format_foler_path in format_folder_paths:
                                    redundant_implementation_manager.throw_if_undefined(
                                        format_foler_path
                                    )
                                    redundant_implementation_manager.throw_if_invalid_instance(
                                        format_foler_path, (str)
                                    )

                                    full_filesystem_path = (
                                        _pathlib().Path(format_foler_path) /
                                        f"{format_output_macros_value}.{format_output_file_extension}"
                                    )

                                    match format_type:
                                        case "text":                                                                        
                                            redundant_implementation_manager.append_text_file(
                                                full_filesystem_path,
                                                current_log,
                                            )

                                        case "json":
                                            redundant_implementation_manager.append_json_file(
                                                full_filesystem_path,
                                                current_log,
                                            )

                                        case _:
                                            redundant_implementation_manager.throw_if_not_collection_item(
                                                format_type,
                                                self._valid_checkpoint_log_formats
                                            )                                    


            if internals_configuration_manager.read_debug_pagination_is_enabled():
                self._current_pagination_count += 1
                maximum_pagination_count = (
                    internals_configuration_manager.read_debug_pagination_count()
                )
                if self._current_pagination_count >= maximum_pagination_count:
                    input_value = input("> 'debug.pagination.is_enabled' has been enabled, press 'Enter' to continue debugging")
                    self._current_pagination_count = 0

            if checkpoint_type == "start":
                timestamp_now = (
                    _time().time_ns()
                )

                checkpoint_state["raw_timestamp_start"] = (
                    timestamp_now
                )
                checkpoint_log_data["raw_timestamp_start"] = (
                    timestamp_now
                )

            return True

        def apply_file_logs(self):
            if not self._raw_checkpoint_logs:
                return True
                
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )   
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )
            file_is_immediate = (
                internals_configuration_manager
                    .read_debug_file_is_immediate()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                file_is_immediate, (bool)
            )
            if file_is_immediate:
                return True

            for checkpoint_log_data in self._raw_checkpoint_logs:            
                file_internal_is_enabled = (
                    internals_configuration_manager
                        .read_debug_file_internal_is_enabled()
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    file_internal_is_enabled, (bool)
                )
                
                file_external_is_enabled = (
                    internals_configuration_manager
                        .read_debug_file_external_is_enabled()
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    file_external_is_enabled, (bool)
                )

                entry_executing_script_filesystem_path = (
                    redundant_implementation_manager
                        .read_entry_executing_script_filesystem_path()
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    entry_executing_script_filesystem_path, (_pathlib().Path, str)
                )

                if file_internal_is_enabled:
                    internal_formats = (
                        internals_configuration_manager
                            .read_debug_file_internal_formats()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        internal_formats, (tuple, list)
                    )                    
                    
                    for internal_format_item in internal_formats:
                        redundant_implementation_manager.throw_if_undefined(
                            internal_format_item
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            internal_format_item, (dict)
                        )

                        format_is_enabled = (
                            internal_format_item.get("is_enabled", True)
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_is_enabled, (bool)
                        )
                        if not format_is_enabled:
                            continue

                        format_type = (
                            internal_format_item.get("type", "") or ""
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            format_type
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_type, (str)
                        )
                        redundant_implementation_manager.throw_if_not_collection_item(
                            format_type,
                            self._valid_checkpoint_log_formats
                        )

                        format_properties = (
                            internal_format_item.get(
                                "properties",
                                checkpoint_log_data.keys()
                            ) or checkpoint_log_data.keys()
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_properties, (tuple, list)
                        )

                        format_outputs = (
                            internal_format_item.get("outputs", tuple()) or tuple()
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            format_outputs
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_outputs, (tuple, list)
                        )

                        current_log = ""
                        match format_type:
                            case "text":                                                                        
                                internal_format = (
                                    internal_format_item.get("format", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    internal_format
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    internal_format, (str)
                                )
                    
                                current_log_filtered = internal_format
                                for key in format_properties:
                                    current_log_filtered = current_log_filtered.replace(
                                        f"${{{{ {key} }}}}", str(checkpoint_log_data.get(key, ""))
                                    )

                                current_log = (
                                    current_log_filtered
                                )

                            case "json":
                                current_log_filtered = {}
                                for key in format_properties:
                                    current_log_filtered[key] = value

                                current_log = (
                                    current_log_filtered
                                )

                            case _:
                                redundant_implementation_manager.throw_if_not_collection_item(
                                    format_type,
                                    self._valid_checkpoint_log_formats
                                )

                        if format_outputs:
                            for format_output in format_outputs:
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output, (dict)
                                )

                                format_output_is_enabled = (
                                    format_output.get("is_enabled", True)
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_is_enabled, (bool)
                                )
                                if not format_output_is_enabled:
                                    continue

                                format_output_macros_name = (
                                    format_output.get("macros_name", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_macros_name
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_macros_name, (str)
                                )

                                format_output_macros_value = (
                                    self._macros.get(format_output_macros_name, "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_macros_value
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_macros_value, (str)
                                )

                                format_output_file_extension = (
                                    format_output.get("file_extension", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_file_extension
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_file_extension, (str)
                                )                                

                                format_folder_paths = (
                                    internals_configuration_manager
                                        .read_debug_file_internal_format_folder_paths()
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_folder_paths, (tuple, list)
                                )

                                for format_foler_path in format_folder_paths:
                                    redundant_implementation_manager.throw_if_undefined(
                                        format_foler_path
                                    )
                                    redundant_implementation_manager.throw_if_invalid_instance(
                                        format_foler_path, (str)
                                    )

                                    full_filesystem_path = (
                                        entry_executing_script_filesystem_path /
                                        format_foler_path /
                                        f"{format_output_macros_value}.{format_output_file_extension}"
                                    )

                                    match format_type:
                                        case "text":                                                                        
                                            redundant_implementation_manager.append_text_file(
                                                full_filesystem_path,
                                                current_log,
                                            )

                                        case "json":
                                            redundant_implementation_manager.append_json_file(
                                                full_filesystem_path,
                                                current_log,
                                            )

                                        case _:
                                            redundant_implementation_manager.throw_if_not_collection_item(
                                                format_type,
                                                self._valid_checkpoint_log_formats
                                            )             

                if file_external_is_enabled:
                    external_formats = (
                        internals_configuration_manager
                            .read_debug_file_external_formats()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        external_formats, (tuple, list)
                    )                    
                    

                    for external_format_item in external_formats:
                        redundant_implementation_manager.throw_if_undefined(
                            external_format_item
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            external_format_item, (dict)
                        )

                        format_is_enabled = (
                            external_format_item.get("is_enabled", True)
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_is_enabled, (bool)
                        )
                        if not format_is_enabled:
                            continue

                        format_type = (
                            external_format_item.get("type", "") or ""
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            format_type
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_type, (str)
                        )
                        redundant_implementation_manager.throw_if_not_collection_item(
                            format_type,
                            self._valid_checkpoint_log_formats
                        )

                        format_properties = (
                            external_format_item.get(
                                "properties",
                                checkpoint_log_data.keys()
                            ) or checkpoint_log_data.keys()
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_properties, (tuple, list)
                        )

                        format_outputs = (
                            external_format_item.get("outputs", tuple()) or tuple()
                        )
                        redundant_implementation_manager.throw_if_undefined(
                            format_outputs
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_outputs, (tuple, list)
                        )

                        current_log = ""
                        match format_type:
                            case "text":                                                                        
                                external_format = (
                                    external_format_item.get("format", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    external_format
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    external_format, (str)
                                )
                    
                                current_log_filtered = external_format
                                for key in format_properties:
                                    current_log_filtered = current_log_filtered.replace(
                                        f"${{{{ {key} }}}}", str(checkpoint_log_data.get(key, ""))
                                    )

                                current_log = (
                                    current_log_filtered
                                )

                            case "json":
                                current_log_filtered = {}
                                for key in format_properties:
                                    current_log_filtered[key] = value

                                current_log = (
                                    current_log_filtered
                                )

                            case _:
                                redundant_implementation_manager.throw_if_not_collection_item(
                                    format_type,
                                    self._valid_checkpoint_log_formats
                                )

                        if format_outputs:
                            for format_output in format_outputs:
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output, (dict)
                                )

                                format_output_is_enabled = (
                                    format_output.get("is_enabled", True)
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_is_enabled, (bool)
                                )
                                if not format_output_is_enabled:
                                    continue

                                format_output_macros_name = (
                                    format_output.get("macros_name", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_macros_name
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_macros_name, (str)
                                )

                                format_output_macros_value = (
                                    self._macros.get(format_output_macros_name, "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_macros_value
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_macros_value, (str)
                                )

                                format_output_file_extension = (
                                    format_output.get("file_extension", "") or ""
                                )
                                redundant_implementation_manager.throw_if_undefined(
                                    format_output_file_extension
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_output_file_extension, (str)
                                )

                                format_folder_paths = (
                                    internals_configuration_manager
                                        .read_debug_file_external_format_folder_paths()
                                )
                                redundant_implementation_manager.throw_if_invalid_instance(
                                    format_folder_paths, (tuple, list)
                                )

                                for format_foler_path in format_folder_paths:
                                    redundant_implementation_manager.throw_if_undefined(
                                        format_foler_path
                                    )
                                    redundant_implementation_manager.throw_if_invalid_instance(
                                        format_foler_path, (str)
                                    )

                                    full_filesystem_path = (
                                        _pathlib().Path(format_foler_path) /
                                        f"{format_output_macros_value}.{format_output_file_extension}"
                                    )

                                    match format_type:
                                        case "text":                                                                        
                                            redundant_implementation_manager.append_text_file(
                                                full_filesystem_path,
                                                current_log,
                                            )

                                        case "json":
                                            redundant_implementation_manager.append_json_file(
                                                full_filesystem_path,
                                                current_log,
                                            )

                                        case _:
                                            redundant_implementation_manager.throw_if_not_collection_item(
                                                format_type,
                                                self._valid_checkpoint_log_formats
                                            )                                    

            return True

    _DebugManager = __DebugManager
    _allocate = lambda: None


def DebugManager():
    if _DebugManager is None:
        _allocate()

    return _DebugManager

                    
# DebugManager().read_singleton()
