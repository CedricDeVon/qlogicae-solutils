__all__ = (
    "DebugManager",
)

_DebugManager = None

_os = None
_time = None
_inspect = None
_InternalsConfigurationManager = None
_RedundantImplementationManager = None


def _allocate():
    global _allocate
    global _DebugManager

    class __DebugManager:
        __slots__ = (
            "_checkpoint_logs",
            "_checkpoint_states",
            "_valid_checkpoint_types",
            "_current_pagination_count",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        @property
        def current_pagination_count(self):
            return self._current_pagination_count

        @current_pagination_count.setter
        def current_pagination_count(self, value):
            self.throw_if_invalid_instance(value, (int))
            
            self._current_pagination_count = value

        @property
        def checkpoint_logs(self):
            return self._checkpoint_logs

        @checkpoint_logs.setter
        def checkpoint_logs(self, value):
            self.throw_if_invalid_instance(value, (tuple, list))
            
            self._checkpoint_logs = value

        @property
        def checkpoint_states(self):
            return self._checkpoint_states

        @checkpoint_states.setter
        def checkpoint_states(self, value):
            self.throw_if_invalid_instance(value, (dict))
            
            self._checkpoint_states = value

        @property
        def valid_checkpoint_types(self):
            return self._valid_checkpoint_types

        @valid_checkpoint_types.setter
        def valid_checkpoint_types(self, value):
            self.throw_if_invalid_instance(value, (set))
            
            self._valid_checkpoint_types = value

        @classmethod
        def read_singleton(cls):
            if cls.__dict__.get("_singleton") is None:
                cls._singleton = cls()

            return cls._singleton

        def construct(self):
            global _InternalsConfigurationManager

            if not _InternalsConfigurationManager:
                from .internals_configuration_manager import InternalsConfigurationManager
                from .redundant_implementation_manager import RedundantImplementationManager

                global _os
                global _time
                global _inspect
                global _RedundantImplementationManager

                import os
                import time
                import inspect

                _os = (
                    os
                )
                _time = (
                    time
                )
                _inspect = (
                    inspect
                )
                _InternalsConfigurationManager = (
                    InternalsConfigurationManager
                )
                _RedundantImplementationManager = (
                    RedundantImplementationManager
                )

            self._checkpoint_logs = []
            self._checkpoint_states = {}
            self._current_pagination_count = 0
            self._valid_checkpoint_types = { "start", "end" }

            return True

        def setup_decorator_checkpoint_state(self, decorator_kwargs, **kwargs):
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
                    _inspect.getfile(method_reference)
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
            raw_timestamp_end = _time.time_ns()
            
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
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
            checkpoint_log_data = {
                **checkpoint_state,
                "checkpoint_type": checkpoint_type,
                "level": "debug",
                "message": f"'{checkpoint_type}' checkpoint reached",
                "raw_runtime_duration": (
                    checkpoint_state["raw_timestamp_end"] - checkpoint_state["raw_timestamp_start"]
                    if checkpoint_state["raw_timestamp_end"]
                    else 0.0
                ),
                "raw_rss_delta_status": (
                    redundant_implementation_manager.read_rss_via_status()
                ),
                "raw_rss_delta_statm": (
                    redundant_implementation_manager.read_rss_via_statm()
                ),
                "raw_rss_maxrss": (
                    redundant_implementation_manager.read_rss_maxrss()
                ),
            }
            self._checkpoint_logs.append(
                checkpoint_log_data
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
                    _time.time_ns()
                )

                checkpoint_state["raw_timestamp_start"] = (
                    timestamp_now
                )
                checkpoint_log_data["raw_timestamp_start"] = (
                    timestamp_now
                )

            return True

        def display_all_logs(self):
            if not self._checkpoint_logs:
                return True
                
            redundant_implementation_manager = (
                _RedundantImplementationManager().read_singleton()
            )   
            
            for checkpoint_log in self._checkpoint_logs:
                redundant_implementation_manager.throw_if_invalid_instance(
                    checkpoint_log, (dict)
                )

                print(checkpoint_log)

            return True

    _DebugManager = __DebugManager
    _allocate = lambda: None


def DebugManager():
    if _DebugManager is None:
        _allocate()

    return _DebugManager

                    
# DebugManager().read_singleton()

#     f"{.__module__.split("._allocate")[0]}"
# )
# f"{method.__name__}"
