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
            "_cached_logs",
            "_checkpoint_logs",
            "_checkpoint_states",            
            "_current_pagination_count",
            "_valid_checkpoint_log_formats",
            "_valid_format_item_property_names",
            "_valid_checkpoint_log_property_types",
            "_temporary_end_checkpoint_timestamp_raw",
            "_valid_format_item_output_property_names",
        )

        def __init__(self):
            self.construct()

        @property
        def temporary_end_checkpoint_timestamp_raw(self):
            return self._temporary_end_checkpoint_timestamp_raw

        @temporary_end_checkpoint_timestamp_raw.setter
        def temporary_end_checkpoint_timestamp_raw(self, value):
            self.throw_if_invalid_instance(value, (int))
            
            self._temporary_end_checkpoint_timestamp_raw = value

        @property
        def current_pagination_count(self):
            return self._current_pagination_count

        @current_pagination_count.setter
        def current_pagination_count(self, value):
            self.throw_if_invalid_instance(value, (int))
            
            self._current_pagination_count = value

        @property
        def raw_checkpoint_logs(self):
            return self._checkpoint_logs

        @raw_checkpoint_logs.setter
        def raw_checkpoint_logs(self, value):
            self.throw_if_invalid_instance(value, (tuple, list))
            
            self._checkpoint_logs = value

        @property
        def cached_logs(self):
            return self._cached_logs

        @cached_logs.setter
        def cached_logs(self, value):
            self.throw_if_invalid_instance(value, (dict))
            
            self._cached_logs = value

        @property
        def checkpoint_states(self):
            return self._checkpoint_states

        @checkpoint_states.setter
        def checkpoint_states(self, value):
            self.throw_if_invalid_instance(value, (dict))
            
            self._checkpoint_states = value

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

        @property
        def valid_format_item_property_names(self):
            return self._valid_format_item_property_names

        @valid_format_item_property_names.setter
        def valid_format_item_property_names(self, value):
            self.throw_if_invalid_instance(value, (set))
            
            self._valid_format_item_property_names = value

        @property
        def valid_format_item_output_property_names(self):
            return self._valid_format_item_output_property_names

        @valid_format_item_output_property_names.setter
        def valid_format_item_output_property_names(self, value):
            self.throw_if_invalid_instance(value, (set))
            
            self._valid_format_item_output_property_names = value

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

            self._cached_logs = {}
            self._checkpoint_logs = []
            self._checkpoint_states = {}
            self._current_pagination_count = 0
            self._valid_checkpoint_log_formats = {
                "text",
                "json",
            }            
            self._valid_checkpoint_log_property_types = {
                "name",
                "macros",
                "call_count",
                "class_name",
                "module_name",
                "rss_maxrss_raw",
                "runtime_duration",
                "checkpoint_type",
                "checkpoint_count",
                "checkpoint_level",
                "checkpoint_message",
                "checkpoint_reference",
                "timestamp_raw_end",
                "timestamp_datetime",
                "timestamp_raw_start",
                "rss_delta_statm_raw",
                "rss_delta_status_raw",
                "runtime_duration_raw",
            }
            self._valid_format_item_property_names = {
                "is_enabled",
                "macros_name",
                "macros_value",
                "file_extension"
            }
            self._valid_format_item_output_property_names = {
                "is_enabled",
                "type",
                "properties",
                "outputs",
                "color_raw"
            }
            self._temporary_end_checkpoint_timestamp_raw = 0            

            return True

        def setup_decorator_checkpoint_state(self, kwargs):
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                kwargs, (dict)
            )

            decorator_kwargs = (
                kwargs.get(
                    "decorator_kwargs", {}
                ) or {}
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                decorator_kwargs, (dict)
            )

            checkpoint_reference = (
                kwargs.get("checkpoint_reference", None) or None
            )
            redundant_implementation_manager.throw_if_invalid_callable(
                checkpoint_reference
            )

            if checkpoint_reference in self._checkpoint_states:
                return True

            file_reference = (
                (
                    _inspect().getfile(checkpoint_reference)
                    if checkpoint_reference
                    else ""
                )                
            )

            module_name = ""
            if checkpoint_reference:
                module_name = (
                    f"{checkpoint_reference.__module__}"
                )

            class_name = ""
            if checkpoint_reference:
                class_name = (
                    f"{checkpoint_reference.__qualname__.rsplit(".", 1)[0].split(".")[-1]}"
                )

            method_name = ""
            if checkpoint_reference:
                method_name = (
                    f"{checkpoint_reference.__name__}"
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
                    "timestamp_raw_start": (
                        0
                    ),
                    "timestamp_raw_end": (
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

            self._checkpoint_states[checkpoint_reference] = checkpoint_state

            return True
                
        def run_checkpoint(self, kwargs):
            self.handle_pre_setup_checkpoint_state()

            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )

            redundant_implementation_manager.throw_if_undefined(
                kwargs
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                kwargs, (dict)
            )

            checkpoint_state = (
                self.setup_initial_checkpoint_state(
                    kwargs,
                )
            )            
            checkpoint_log = (
                self.setup_checkpoint_log(
                    kwargs,
                    checkpoint_state
                )
            )
            is_checkpoint_log_filtered = (
                self.is_checkpoint_log_filtered(
                    checkpoint_log
                )
            )
            if is_checkpoint_log_filtered:
                self.handle_post_setup_checkpoint_state(
                    kwargs,
                    checkpoint_state
                )
                return True

            self._checkpoint_logs.append(
                checkpoint_log
            )

            self.handle_console_outputs(
                kwargs,
                checkpoint_log,
            )
            self.handle_on_checkpoint_file_logging(
                checkpoint_log
            )
            self.handle_checkpoint_pagination()
            self.handle_post_setup_checkpoint_state(
                kwargs,
                checkpoint_state
            )

            return True

        def handle_on_checkpoint_file_logging(self, checkpoint_log):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_log
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_log, (dict)
            )

            self.handle_file_outputs(
                checkpoint_log
            )

            return True
        
        def read_run_checkpoint_kwargs_property(self, property_name, kwargs):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                property_name
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                property_name, (str)
            )
            redundant_implementation_manager.throw_if_undefined(
                kwargs
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                kwargs, (dict)
            )

            value = ""
            match property_name:
                case "checkpoint_level":
                    value = (
                        kwargs.get(
                            property_name, None
                        )
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        value
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case "checkpoint_reference":
                    value = (
                        kwargs.get(
                            property_name, None
                        )
                    )
                    redundant_implementation_manager.throw_if_invalid_callable(
                        value
                    )
                    redundant_implementation_manager.throw_if_not_collection_item(
                        value,
                        self._checkpoint_states
                    )

                case "checkpoint_type":
                    value = (
                        kwargs.get(
                            property_name, None
                        )
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        value
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case "checkpoint_message":
                    value = (
                        kwargs.get(
                            property_name, ""
                        )
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

            return value

        def read_checkpoint_state(self, checkpoint_reference):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_invalid_callable(
                checkpoint_reference
            )
            
            checkpoint_state = (
                self._checkpoint_states.get(
                    checkpoint_reference,
                    {}
                ) or {}
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_state
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_state, (dict)
            )

            return checkpoint_state

        def setup_initial_checkpoint_state(self, checkpoint_kwargs):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_kwargs
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_kwargs, (dict)
            )

            checkpoint_reference = (
                self.read_run_checkpoint_kwargs_property(
                    "checkpoint_reference",
                    checkpoint_kwargs
                )
            )
            checkpoint_type = (
                self.read_run_checkpoint_kwargs_property(
                    "checkpoint_type",
                    checkpoint_kwargs
                )
            )

            redundant_implementation_manager.throw_if_undefined(
                checkpoint_reference
            )
            redundant_implementation_manager.throw_if_invalid_callable(
                checkpoint_reference
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_type
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_type, (str)
            )

            checkpoint_state = self.read_checkpoint_state(
                checkpoint_reference
            )
            match checkpoint_type:
                case "start":
                    checkpoint_state["call_count"] += 1

                case "end":
                    checkpoint_state["timestamp_raw_end"] = (
                        self._temporary_end_checkpoint_timestamp_raw
                    )

            checkpoint_state["checkpoint_count"] += 1

            return checkpoint_state

        def setup_checkpoint_log(self, checkpoint_kwargs, checkpoint_state):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_kwargs
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_kwargs, (dict)
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_state
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_state, (dict)
            )

            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )

            checkpoint_log = {}
            debug_property_items = (
                internals_configuration_manager
                    .read_debug_properties()
            )
            for debug_property_item in debug_property_items:
                redundant_implementation_manager.throw_if_undefined(
                    debug_property_item
                )
                redundant_implementation_manager.throw_if_invalid_instance(
                    debug_property_item, (dict)
                )

                item_is_enabled = (
                    self.read_debug_property_item_property(
                        "is_enabled",
                        debug_property_item, 
                    )
                )
                if not item_is_enabled:
                    continue

                debug_property_item_type = (
                    self.read_debug_property_item_property(
                        "type",
                        debug_property_item, 
                    )
                )
                debug_property_item_name = (
                    self.read_debug_property_item_property(
                        "name",
                        debug_property_item, 
                    )
                )
                value = (
                    self.read_debug_property_item_property_value(
                        checkpoint_kwargs,
                        checkpoint_state,
                        debug_property_item_type,
                        debug_property_item
                    )
                )                   
                checkpoint_log[debug_property_item_name] = (
                    value
                )

            return checkpoint_log

        def handle_pre_setup_checkpoint_state(self):
            self._temporary_end_checkpoint_timestamp_raw = (
                _time().time_ns()
            )

            return True

        def handle_post_setup_checkpoint_state(self, checkpoint_kwargs, checkpoint_state):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )

            redundant_implementation_manager.throw_if_undefined(
                checkpoint_kwargs
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_kwargs, (dict)
            )

            checkpoint_type = (
                self.read_run_checkpoint_kwargs_property(
                    "checkpoint_type",
                    checkpoint_kwargs
                )
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_state
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_state, (dict)
            )

            match checkpoint_type:
                case "start":
                    timestamp_now = (
                        _time().time_ns()
                    )
                    checkpoint_state["timestamp_raw_start"] = (
                        timestamp_now
                    )
                    checkpoint_state["timestamp_raw_end"] = (
                        0
                    )

                case "end":
                    checkpoint_state["timestamp_raw_start"] = (
                        0
                    )
                    checkpoint_state["timestamp_raw_end"] = (
                        0
                    )

            return checkpoint_state

        def read_debug_property_item_property_value(
            self,
            checkpoint_kwargs,
            checkpoint_state,
            debug_property_item_type,
            debug_property_item_item,
        ):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_kwargs
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_kwargs, (dict)
            )

            checkpoint_level = (
                self.read_run_checkpoint_kwargs_property(
                    "checkpoint_level",
                    checkpoint_kwargs
                )
            )
            checkpoint_reference = (
                self.read_run_checkpoint_kwargs_property(
                    "checkpoint_reference",
                    checkpoint_kwargs
                )
            )
            checkpoint_type = (
                self.read_run_checkpoint_kwargs_property(
                    "checkpoint_type",
                    checkpoint_kwargs
                )
            )
            checkpoint_message = (
                self.read_run_checkpoint_kwargs_property(
                    "checkpoint_message",
                    checkpoint_kwargs
                )
            )

            redundant_implementation_manager.throw_if_invalid_callable(
                checkpoint_reference
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_type
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_type, (str)
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_state
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_state, (dict)
            )
            redundant_implementation_manager.throw_if_undefined(
                debug_property_item_type
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                debug_property_item_type, (str)
            )
            redundant_implementation_manager.throw_if_undefined(
                debug_property_item_item
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                debug_property_item_item, (dict)
            )

            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )

            value = None
            match debug_property_item_type:
                case "name":
                    value = (
                        checkpoint_state.get("name")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )                        

                case "call_count":
                    value = (
                        checkpoint_state.get("call_count")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (int)
                    )

                case "checkpoint_count":
                    value = (
                        checkpoint_state.get("checkpoint_count")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (int)
                    )

                case "timestamp_raw_start":
                    value = (
                        checkpoint_state.get("timestamp_raw_start")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (int)
                    )

                case "timestamp_raw_end":
                    value = (
                        checkpoint_state.get("timestamp_raw_end")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (int)
                    )

                case "file_reference":
                    value = (
                        checkpoint_state.get("file_reference")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case "module_name":
                    value = (
                        checkpoint_state.get("module_name")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case "class_name":
                    value = (
                        checkpoint_state.get("class_name")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case "runtime_mode":
                    value = (
                        internals_configuration_manager
                            .read_internals_runtime_mode()
                    )     

                case "macros":
                    macros_name = (
                        checkpoint_state.get("macros_name")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        macros_name, (str)
                    )
                    macros_data = (
                        internals_configuration_manager
                            .read_macros_data()
                    )

                    value = (
                        macros.get(
                            mecros_name, ""
                        ) or ""
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        value
                    )

                case "method_name":
                    value = (
                        checkpoint_state.get("method_name")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )
                
                case "checkpoint_reference":
                    value = (
                        checkpoint_reference
                    )
    
                case "checkpoint_level":
                    value = (
                        checkpoint_level
                    )

                case "checkpoint_message":
                    value = (
                        checkpoint_message
                    )        

                case "checkpoint_type":
                    value = (
                        checkpoint_type
                    )                        

                case "runtime_duration":
                    timestamp_raw_end = (
                        checkpoint_state.get("timestamp_raw_end")
                    )
                    timestamp_raw_start = (
                        checkpoint_state.get("timestamp_raw_start")
                    )
                    time_unit = (
                        debug_property_item_item.get(
                            "time_unit",
                            redundant_implementation_manager.read_default_time_unit()
                        ) or redundant_implementation_manager.read_default_time_unit()
                    )

                    value = (
                        timestamp_raw_end - timestamp_raw_start
                        if timestamp_raw_end
                        else 0.0
                    )
                    value = (
                        redundant_implementation_manager
                            .convert_time_unit({
                                "value": value,
                                "input_time_unit": "ns",
                                "output_time_unit": time_unit,
                            })
                    )

                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (int, float)
                    )     

                case "runtime_duration_raw":
                    timestamp_raw_end = (
                        checkpoint_state.get("timestamp_raw_end")
                    )
                    timestamp_raw_start = (
                        checkpoint_state.get("timestamp_raw_start")
                    )

                    value = (
                        timestamp_raw_end - timestamp_raw_start
                        if timestamp_raw_end
                        else 0.0
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (int, float)
                    )                       

                case "rss_delta_status_raw":
                    value = (
                        redundant_implementation_manager.read_rss_via_status()                
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (int)
                    )                        

                case "rss_delta_statm_raw":
                    value = (
                        redundant_implementation_manager.read_rss_via_statm()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (int)
                    )                        

                case "rss_maxrss_raw":
                    value = (
                        redundant_implementation_manager.read_rss_maxrss()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (int)
                    )

                case "timestamp_datetime":
                    timezone_type = (
                        debug_property_item_item.get(
                            "timezone_type",
                            redundant_implementation_manager.read_default_timezone_type()
                        ) or redundant_implementation_manager.read_default_timezone_type()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        timezone_type, (str)
                    )                 
                    timezone_format = (
                        debug_property_item_item.get(
                            "timezone_format",
                            redundant_implementation_manager.read_default_timezone_format()
                        ) or redundant_implementation_manager.read_default_timezone_format()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        timezone_format, (str)
                    )
                    time_unit = (
                        debug_property_item_item.get(
                            "time_unit",
                            redundant_implementation_manager.read_default_time_unit()
                        ) or redundant_implementation_manager.read_default_time_unit()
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
                        debug_property_item_type,
                        self._valid_checkpoint_log_property_types
                    )

            return value

        def is_checkpoint_log_filtered(self, checkpoint_log):
            def is_found(checkpoint_log, filter_items):
                return (
                    any(
                        all(
                            _re().search(
                                value,
                                str(checkpoint_log.get(property_name, ""))
                            ) is not None
                            for property_name, value in filter_item.items()
                        )
                        for filter_item in filter_items
                    )
                )

            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_log
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_log, (dict)
            )

            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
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
                        is_found(
                            checkpoint_log,
                            filter_included_items
                        )
                    )
                    if not filter_result:
                        return True

                elif filter_excluded_items:
                    filter_result = (
                        is_found(
                            checkpoint_log,
                            filter_excluded_items
                        )
                    )
                    if filter_result:
                        return True   

            return False

        def read_debug_property_item_property(self, property_type, property_item):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                property_type
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                property_type, (str)
            )
            redundant_implementation_manager.throw_if_undefined(
                property_item
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                property_item, (dict)
            )

            value = ""
            match property_type:
                case "is_enabled":
                    value = (
                        property_item.get("is_enabled", True)
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (bool)
                    )

                case "type":
                    value = (
                        property_item.get("type", "") or ""
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case "name":
                    value = (
                        property_item.get(
                            "name",
                            property_item.get("type", "")
                        ) or property_item.get("type", "")
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

            return value

        def handle_console_outputs(self, checkpoint_kwargs, checkpoint_log):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_log
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_log, (dict)
            )

            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )

            is_enabled = (
                internals_configuration_manager
                    .read_debug_console_is_enabled()
            )
            if not is_enabled:
                return True
                
            checkpoint_type = (
                checkpoint_kwargs.get(
                    "checkpoint_type"
                )
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_type
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_type, (str)
            )

            format_item = (
                internals_configuration_manager
                    .read_debug_console_format(
                        checkpoint_type
                    )
            )   

            format_is_enabled = (
                self.read_format_item_value(
                    "is_enabled",
                    format_item
                )
            )
            if not format_is_enabled:
                return True

            format_type = (
                self.read_format_item_value(
                    "type",
                    format_item
                )
            )
            format_properties = (
                self.read_format_item_value(
                    "properties",
                    format_item,                        
                ) or checkpoint_log.keys()
            )
            current_log = (
                self.setup_checkpoint_output_log(
                    checkpoint_log,
                    format_type,
                    format_item,
                    format_properties
                )
            )

            print(current_log)

            return True

        def read_format_item_value(self, property_name, format_item):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                property_name
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                property_name, (str)
            )
            redundant_implementation_manager.throw_if_undefined(
                format_item
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                format_item, (dict)
            )

            value = ""
            match property_name:
                case "is_enabled":                            
                    value = (
                        format_item.get(
                            property_name, True
                        )
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (bool)
                    )

                case "type":
                    value = (
                        format_item.get(
                            property_name, ""
                        ) or ""
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        value
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )
                    redundant_implementation_manager.throw_if_not_collection_item(
                        value,
                        self._valid_checkpoint_log_formats
                    )

                case "properties":
                    value = (
                        format_item.get(
                            property_name,
                            tuple()
                        ) or tuple()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (tuple, list)
                    )

                case "outputs":
                    value = (
                        format_item.get(
                            property_name,
                            tuple()
                        ) or tuple()
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (tuple, list)
                    )

                case "color_raw":                            
                    value = (
                        format_item.get(
                            property_name
                        )
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case _:
                    redundant_implementation_manager.throw_if_not_collection_item(
                        property_name,
                        self._valid_format_item_property_names
                    )                    

            return value

        def read_format_output_item_value(self, property_name, format_output_item):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                property_name
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                property_name, (str)
            )
            redundant_implementation_manager.throw_if_undefined(
                format_output_item
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                format_output_item, (dict)
            )

            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )

            value = ""
            match property_name:
                case "is_enabled":                            
                    value = (
                        format_output_item.get(
                            property_name, True
                        )
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (bool)
                    )

                case "is_overridden":                            
                    value = (
                        format_output_item.get(
                            property_name, False
                        )
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (bool)
                    )

                case "macros_name":
                    value = (
                        format_output_item.get(
                            property_name, ""
                        ) or ""
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        value
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case "macros_value":
                    macros_name = (
                        format_output_item.get(
                            "macros_name", ""
                        ) or ""
                    )
                    macros_data = (
                        internals_configuration_manager
                            .read_macros_data()
                    )
                    value = (
                        macros_data.get(
                            macros_name, ""
                        ) or ""
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        value
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case "file_extension":
                    value = (
                        format_output_item.get(
                            property_name, ""
                        ) or ""
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        value
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        value, (str)
                    )

                case _:
                    redundant_implementation_manager.throw_if_not_collection_item(
                        property_name,
                        self._valid_format_item_output_property_names
                    )                    

            return value

        def setup_checkpoint_output_log(self, checkpoint_log, format_type, format_item, format_properties):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                format_item
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                format_item, (dict)
            )

            format_color_raw = (
                format_item.get(
                    "color_raw", ""
                ) or ""
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                format_color_raw, (str)
            )
            if not redundant_implementation_manager.is_styling_supported():
                format_color_raw = ""

            current_log = ""
            match format_type:
                case "text":                            
                    format_value = (
                        format_item.get(
                            "format", ""
                        ) or ""
                    )                            
                    redundant_implementation_manager.throw_if_invalid_instance(
                        format_value, (str)
                    )
                    redundant_implementation_manager.throw_if_undefined(
                        format_value
                    )                            

                    filtered = format_value
                    for format_property in format_properties:
                        filtered = filtered.replace(
                            f"${{{{ {format_property} }}}}",
                            str(checkpoint_log.get(format_property, ""))
                        )

                    current_log = (
                        filtered
                    )

                case "json":
                    filtered = {}
                    for format_property in format_properties:
                        filtered[format_property] = (
                            checkpoint_log.get(format_property, "")
                        )

                    current_log = (
                        filtered
                    )

                case _:
                    redundant_implementation_manager.throw_if_not_collection_item(
                        format_type,
                        self._valid_checkpoint_log_formats
                    )      

            if format_color_raw:
                current_log = (
                    f"{format_color_raw}{current_log}\033[0m"
                )

            return current_log

        def handle_file_outputs(self, checkpoint_log):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )
            redundant_implementation_manager.throw_if_undefined(
                checkpoint_log
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                checkpoint_log, (dict)
            )

            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )
            is_enabled = (
                internals_configuration_manager
                    .read_debug_file_is_enabled()
            )
            if not is_enabled:
                return True

            file_internal_is_enabled = (
                internals_configuration_manager
                    .read_debug_file_internal_is_enabled()
            )
            file_external_is_enabled = (
                internals_configuration_manager
                    .read_debug_file_external_is_enabled()
            )

            if file_internal_is_enabled:
                entry_executing_script_filesystem_path = (
                    redundant_implementation_manager
                        .read_entry_executing_script_filesystem_path()
                )
                internal_formats = (
                    internals_configuration_manager
                        .read_debug_file_internal_formats()
                )                
                format_folder_paths = (
                    internals_configuration_manager
                        .read_debug_file_internal_format_folder_paths()
                )

                for format_item in internal_formats:
                    redundant_implementation_manager.throw_if_undefined(
                        format_item
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        format_item, (dict)
                    )

                    format_is_enabled = (
                        self.read_format_item_value(
                            "is_enabled",
                            format_item
                        )
                    )
                    if not format_is_enabled:
                        continue

                    format_type = (
                        self.read_format_item_value(
                            "type",
                            format_item
                        )
                    )

                    format_properties = (
                        self.read_format_item_value(
                            "properties",
                            format_item
                        ) or checkpoint_log.keys()
                    )

                    format_output_items = (
                        self.read_format_item_value(
                            "outputs",
                            format_item
                        )
                    )

                    current_log = (
                        self.setup_checkpoint_output_log(
                            checkpoint_log,
                            format_type,
                            format_item,
                            format_properties
                        )
                    )

                    if not format_output_items:
                        continue

                    for format_output_item in format_output_items:
                        redundant_implementation_manager.throw_if_undefined(
                            format_output_item
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_output_item, (dict)
                        )

                        format_output_is_enabled = (
                            self.read_format_output_item_value(
                                "is_enabled",
                                format_output_item
                            )
                        )                       
                        if not format_output_is_enabled:
                            continue

                        format_output_macros_value = (
                            self.read_format_output_item_value(
                                "macros_value",
                                format_output_item
                            )
                        )
                        format_output_file_extension = (
                            self.read_format_output_item_value(
                                "file_extension",
                                format_output_item
                            )
                        )
                        
                        for format_foler_path in format_folder_paths:
                            full_filesystem_path = (
                                entry_executing_script_filesystem_path /
                                self.setup_full_filesystem_path(
                                    format_foler_path,
                                    format_output_macros_value,
                                    format_output_file_extension
                                )
                            )

                            self.handle_cached_logs_setup(
                                format_type,
                                current_log,
                                full_filesystem_path
                            )
                            self.handle_immediate_file_output(
                                format_type,
                                current_log,
                                full_filesystem_path
                            )                    

            if file_external_is_enabled:
                external_formats = (
                    internals_configuration_manager
                        .read_debug_file_external_formats()
                )
                format_folder_paths = (
                    internals_configuration_manager
                        .read_debug_file_external_format_folder_paths()
                )

                for format_item in external_formats:
                    redundant_implementation_manager.throw_if_undefined(
                        format_item
                    )
                    redundant_implementation_manager.throw_if_invalid_instance(
                        format_item, (dict)
                    )

                    format_is_enabled = (
                        self.read_format_item_value(
                            "is_enabled",
                            format_item
                        )
                    )
                    if not format_is_enabled:
                        continue

                    format_type = (
                        self.read_format_item_value(
                            "type",
                            format_item
                        )
                    )

                    format_properties = (
                        self.read_format_item_value(
                            "properties",
                            format_item
                        ) or checkpoint_log.keys()
                    )

                    format_output_items = (
                        self.read_format_item_value(
                            "outputs",
                            format_item
                        )
                    )

                    current_log = (
                        self.setup_checkpoint_output_log(
                            checkpoint_log,
                            format_type,
                            format_item,
                            format_properties
                        )
                    )

                    if not format_output_items:
                        continue

                    for format_output_item in format_output_items:
                        redundant_implementation_manager.throw_if_undefined(
                            format_output_item
                        )
                        redundant_implementation_manager.throw_if_invalid_instance(
                            format_output_item, (dict)
                        )

                        format_output_is_enabled = (
                            self.read_format_output_item_value(
                                "is_enabled",
                                format_output_item
                            )
                        )                        
                        if not format_output_is_enabled:
                            continue

                        format_output_macros_value = (
                            self.read_format_output_item_value(
                                "macros_value",
                                format_output_item
                            )
                        )
                        format_output_file_extension = (
                            self.read_format_output_item_value(
                                "file_extension",
                                format_output_item
                            )
                        )                                            

                        for format_foler_path in format_folder_paths:
                            full_filesystem_path = (
                                self.setup_full_filesystem_path(
                                    format_foler_path,
                                    format_output_macros_value,
                                    format_output_file_extension
                                )
                            )

                            self.handle_cached_logs_setup(
                                format_type,
                                current_log,
                                full_filesystem_path
                            )
                            self.handle_immediate_file_output(
                                format_type,
                                current_log,
                                full_filesystem_path
                            )                         

            return True

        def handle_cached_checkpoint_logs(self):
            if not self._cached_logs or not self._checkpoint_logs:
                return True
                
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )

            is_enabled = (
                internals_configuration_manager
                    .read_debug_file_is_enabled()
            )
            if not is_enabled:
                return True

            is_immediate = (
                internals_configuration_manager
                    .read_debug_file_is_immediate()
            )
            if is_immediate:
                return True

            for full_filesystem_path, batch_log in self._cached_logs.items():
                self.handle_batch_file_output(
                    full_filesystem_path,
                    batch_log
                )

            return True

        def setup_full_filesystem_path(self, folder_path, file_name, file_extension):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )   

            redundant_implementation_manager.throw_if_undefined(
                folder_path
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                folder_path, (_pathlib().Path, str)
            )
            redundant_implementation_manager.throw_if_undefined(
                file_name
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                file_name, (_pathlib().Path, str)
            )
            redundant_implementation_manager.throw_if_undefined(
                file_extension
            )

            full_filesystem_path = (
                _pathlib().Path(folder_path) /
                f"{file_name}.{file_extension}"
            )

            return full_filesystem_path

        def handle_immediate_file_output(self, format_type, current_log, full_filesystem_path):
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )
            is_immediate = (
                internals_configuration_manager
                    .read_debug_file_is_immediate()
            )
            if not is_immediate:
                return True

            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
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

            redundant_implementation_manager.throw_if_undefined(
                current_log
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                current_log, (dict)
            )
            
            redundant_implementation_manager.throw_if_undefined(
                full_filesystem_path
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                full_filesystem_path, (_pathlib().Path, str)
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

        def handle_checkpoint_pagination(self):
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )

            is_pagination_enabled = (
                internals_configuration_manager
                    .read_debug_pagination_is_enabled()
            )
            if is_pagination_enabled:
                self._current_pagination_count += 1
                maximum_pagination_count = (
                    internals_configuration_manager.read_debug_pagination_count()
                )
                if self._current_pagination_count >= maximum_pagination_count:
                    input_value = input(
                        "> 'debug.log.pagination.is_enabled' has been set to 'true'. To continue debugging, press 'Enter'"
                    )
                    self._current_pagination_count = 0

            return True

        def handle_batch_file_output(self, full_filesystem_path, batch_log):
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )   

            redundant_implementation_manager.throw_if_undefined(
                full_filesystem_path
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                full_filesystem_path, (_pathlib().Path, str)
            )

            redundant_implementation_manager.throw_if_undefined(
                batch_log
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                batch_log, (dict)
            )

            format_type = batch_log.get("format_type")
            log_raw = batch_log.get("log_raw")

            match format_type:
                case "json":
                    redundant_implementation_manager.write_json_file(
                        full_filesystem_path,
                        log_raw,
                    )

                case "text":
                    redundant_implementation_manager.write_text_file(
                        full_filesystem_path,
                        log_raw,
                    )

            return True

        def handle_cached_logs_setup(self, format_type, current_log, full_filesystem_path):
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )
            is_immediate = (
                internals_configuration_manager
                    .read_debug_file_is_immediate()
            )
            if is_immediate:
                return True

            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )   

            redundant_implementation_manager.throw_if_undefined(
                full_filesystem_path
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                full_filesystem_path, (_pathlib().Path, str)
            )

            redundant_implementation_manager.throw_if_undefined(
                current_log
            )
            redundant_implementation_manager.throw_if_invalid_instance(
                current_log, (dict)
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

            if full_filesystem_path not in self._cached_logs:
                value = ""
                self._cached_logs[full_filesystem_path] = {
                    "format_type": format_type,
                    "log_raw": ""
                }
                match format_type:
                    case "json":
                        value = []

                    case "text":
                        value = ""

                self._cached_logs[full_filesystem_path]["log_raw"] = value

            match format_type:
                case "json":
                    self._cached_logs[full_filesystem_path]["log_raw"].append(
                        current_log
                    )

                case "text":
                    self._cached_logs[full_filesystem_path]["log_raw"] += (
                        f"{current_log}\n"
                    )

            return True


    _DebugManager = __DebugManager
    _allocate = lambda: None


def DebugManager():
    if _DebugManager is None:
        _allocate()

    return _DebugManager

                    
# DebugManager().read_singleton()
