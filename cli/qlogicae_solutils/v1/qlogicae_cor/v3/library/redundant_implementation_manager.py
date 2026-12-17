__all__ = (
    "RedundantImplementationManager",
)

_ImportManager = None
_RedundantImplementationManager = None

_os = None
_sys = None
_time = None
_json = None
_pathlib = None
_TimeUnit = None
_TimeZone = None
_datetime = None
_resource = None
_EnumConversionValue = None


def _allocate():
    global _allocate
    global _RedundantImplementationManager

    class __RedundantImplementationManager:
        __slots__ = (
            "_TIME_UNIT_TO_NANOSECONDS"
        )

        @classmethod
        def read_singleton(cls):
            if cls.__dict__.get("_singleton") is None:
                cls._singleton = cls()

            return cls._singleton

        def __init__(self):
            self.construct()

        def construct(self):
            global _ImportManager

            self._TIME_UNIT_TO_NANOSECONDS = {}

            if not _ImportManager:
                from .import_manager import ImportManager

                global _os
                global _sys
                global _time
                global _json
                global _pathlib
                global _TimeUnit
                global _TimeZone
                global _datetime
                global _resource
                global _EnumConversionValue

                _ImportManager = (
                    ImportManager
                )
                                
                _os = (
                    _ImportManager().read_singleton().import_module(
                        path="os"
                    )       
                )
                _sys = (
                    _ImportManager().read_singleton().import_module(
                        path="sys"
                    )       
                )
                _time = (
                    _ImportManager().read_singleton().import_module(
                        path="time"
                    )       
                )
                _json = (
                    _ImportManager().read_singleton().import_module(
                        path="json"
                    )       
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib"
                    )       
                )
                _datetime = (
                    _ImportManager().read_singleton().import_module(
                        path="datetime"
                    )       
                )
                _resource = (
                    _ImportManager().read_singleton().import_module(
                        path="resource"
                    )       
                )
                _TimeUnit = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.time_unit",
                        member="TimeUnit",
                        is_member_callable=True
                    )       
                )
                _TimeZone = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.time_zone",
                        member="TimeZone",
                        is_member_callable=True
                    )       
                )
                _EnumConversionValue = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.enum_conversion_value",
                        member="EnumConversionValue",
                        is_member_callable=True
                    )       
                )            

                self._TIME_UNIT_TO_NANOSECONDS = {
                    _TimeUnit().NANOSECOND: 1.0,
                    _TimeUnit().MICROSECOND: 1e3,
                    _TimeUnit().MILLISECOND: 1e6,
                    _TimeUnit().SECOND: 1e9,
                    _TimeUnit().MINUTE: 60e9,
                    _TimeUnit().HOUR: 3600e9,
                    _TimeUnit().DAY: 86400e9,
                    _TimeUnit().WEEK: 604800e9,
                    _TimeUnit().MONTH: 2629746e9,
                    _TimeUnit().YEAR: 31556952e9,
                    _TimeUnit().DECADE: 315569520e9,
                    _TimeUnit().CENTURY: 3155695200e9,
                    _TimeUnit().MILLENNIUM: 31556952000e9,
                }

        def is_styling_supported(self):
            if "NO_COLOR" in _os().environ:
                return False

            if _os().environ.get("TERM") == "dumb":
                return False

            if not _sys().stdout.isatty() and not _os().environ.get("FORCE_COLOR"):
                return False

            return True

        def throw_if_not_collection_item(
            self,
            value,
            types,
        ):
            if value not in types:
                raise AttributeError(
                    f"'{types}' options(s) required"
                )

            return False

        def throw_if_invalid_instance(
            self,
            value,
            types,
        ):
            if not isinstance(value, types):
                raise TypeError(
                    f"'{type(value)}' type must match with '{types}' type(s)"
                )

            return False

        def throw_if_invalid_callable(
            self,
            value,
        ):
            if not callable(value):
                raise TypeError(
                    "'function' type required"
                )

            return False

        def throw_if_undefined(
            self,
            value,
        ):
            if not value:
                raise ValueError("'defined' type required")

            return False

        def append_text_file(self, target_filesystem_path, content):
            path = _pathlib().Path(target_filesystem_path)

            path.parent.mkdir(parents=True, exist_ok=True)

            with path.open("a", encoding=self.read_default_text_encoding()) as file:
                file.write(f"{content}\n")

            return True

        def read_json_file(self, target_filesystem_path):            
            self.throw_if_invalid_instance(
                target_filesystem_path, (str, _pathlib().Path)
            )


            data = {}
            with target_filesystem_path.open(
                    mode="r",
                    encoding=self.read_default_text_encoding(),
                ) as file:
                    data = (
                        _json().load(file) or {}
                    )

            return data

        def normalize_json_value(self, value):
            global _datetime

            if callable(value):
                return repr(value)

            if not _datetime:
                import datetime
                _datetime = datetime

            if isinstance(value, _datetime.datetime):
                return value.isoformat()

            if isinstance(value, _datetime.date):
                return value.isoformat()

            if isinstance(value, _datetime.time):
                return value.isoformat()

            return repr(value)

        def append_json_file(self, target_filesystem_path, content):
            path = _pathlib().Path(target_filesystem_path)

            path.parent.mkdir(parents=True, exist_ok=True)

            if not path.exists() or path.stat().st_size == 0:
                data = []
            else:
                with path.open(
                    'r',
                    encoding=self.read_default_text_encoding(),
                ) as file:
                    data = _json().load(file)

                if not isinstance(data, list):
                    raise ValueError(
                        f'Expected JSON array in {path}'
                    )

            data.append(content)

            with path.open(
                'w',
                encoding=self.read_default_text_encoding(),
            ) as file:
                _json().dump(
                    data,
                    file,
                    indent=4,
                    default=self.normalize_json_value,
                )

                file.write('\n')

            return True

        def write_json_file(self, target_filesystem_path, data):
            self.throw_if_invalid_instance(
                target_filesystem_path, (str, _pathlib().Path)
            )
            self.throw_if_invalid_instance(
                data, (dict)
            )


            with target_filesystem_path.open(
                    mode="w",
                    encoding=self.read_default_text_encoding(),
                ) as file:
                    _json().dump(
                        data,
                        file,
                        indent=4,
                        ensure_ascii=False,
                        sort_keys=False,
                    )

            return True

        def write_json_file_property(self, target_filesystem_path, key, value):
            self.throw_if_invalid_instance(
                target_filesystem_path, (str, _pathlib().Path)
            )
            self.throw_if_invalid_instance(
                key, (str)
            )

            data = (
                self.read_json_file(
                    target_filesystem_path
                )
            )
            data[key] = value

            self.write_json_file(
                target_filesystem_path,
                data
            )

            return True

        def read_default_timezone_type(self):
            return "utc"

        def read_default_timezone_format(self):
            return "%Y-%m-%dT%H-%M-%S"

        def read_default_time_unit(self):
            return "ns"

        def read_default_text_encoding(self):
            return "utf-8"

        def convert_time_unit(
            self,
            kwargs,
        ):
            self.throw_if_invalid_instance(kwargs, (dict))

            value = (
                kwargs.get(
                    "value",
                    0.0
                ) or 0.0
            )
            self.throw_if_invalid_instance(
                value, (int, float)
            )

            EnumConversionValue = (
                _EnumConversionValue()
            )
            input_time_unit = (
                kwargs.get(
                    "input_time_unit",
                    "ns"
                ) or "ns"
            )
            self.throw_if_invalid_instance(
                input_time_unit, (str)
            )
            input_time_unit_value = (
                self.convert_time_unit_enum_value(
                    input_time_unit,
                    EnumConversionValue.ENUM
                ) or _TimeUnit().NANOSECOND
            )

            output_time_unit = (
                kwargs.get(
                    "output_time_unit",
                    "ms"
                ) or "ms"
            )
            self.throw_if_invalid_instance(
                output_time_unit, (str)
            )
            output_time_unit_value = (
                self.convert_time_unit_enum_value(
                    output_time_unit,
                    EnumConversionValue.ENUM
                ) or _TimeUnit().MILLISECOND
            )

            if input_time_unit_value is output_time_unit_value:
                return float(value)

            nanoseconds = (
                value
                * self._TIME_UNIT_TO_NANOSECONDS[input_time_unit_value]
            )

            return (
                nanoseconds
                / self._TIME_UNIT_TO_NANOSECONDS[output_time_unit_value]
            )

        def generate_current_timestamp(
            self,
            kwargs,
        ):
            self.throw_if_invalid_instance(kwargs, (dict))

            timestamp_nanoseconds = _time().time_ns()

            timezone_type = (
                kwargs.get(
                    "timezone_type",
                    self.read_default_timezone_type()
                ) or self.read_default_timezone_type()
            )
            self.throw_if_invalid_instance(
                timezone_type, (str)
            )

            timestamp_format = (
                kwargs.get(
                    "timestamp_format",
                    self.read_default_timezone_format()
                ) or self.read_default_timezone_format()
            )
            self.throw_if_invalid_instance(
                timestamp_format, (str)
            )

            raw_timestamp = (
                kwargs.get(
                    "raw_timestamp",
                    0
                ) or 0
            )
            self.throw_if_invalid_instance(
                raw_timestamp, (int)
            )

            if raw_timestamp:
                timestamp_nanoseconds = (
                    raw_timestamp
                )

            time_unit = (
                kwargs.get(
                    "time_unit",
                    self.read_default_time_unit()
                ) or self.read_default_time_unit()
            )
            self.throw_if_invalid_instance(
                time_unit, (str)
            )


            EnumConversionValue = (
                _EnumConversionValue()
            )

            time_zone_value = (
                self.convert_time_zone_enum_value(
                    timezone_type,
                    EnumConversionValue.CUSTOM
                )
            )
            time_unit_value = (
                self.convert_time_unit_enum_value(
                    time_unit,
                    EnumConversionValue.ENUM
                )
            )

            current = _datetime().datetime.fromtimestamp(
                timestamp_nanoseconds / 1_000_000_000,
                time_zone_value,
            )

            prefix = current.strftime(
                timestamp_format
            )

            TimeUnit = (
                _TimeUnit()
            )

            fraction = ""
            match time_unit_value:
                case (
                    TimeUnit.NONE
                    | TimeUnit.SECOND
                ):
                    fraction = ""

                case TimeUnit.MILLISECOND:
                    fraction = (
                        f".{timestamp_nanoseconds // 1_000_000 % 1_000:03d}"
                    )

                case TimeUnit.MICROSECOND:
                    fraction = (
                        f".{timestamp_nanoseconds // 1_000 % 1_000_000:06d}"
                    )

                case TimeUnit.NANOSECOND:
                    fraction = (
                        f".{timestamp_nanoseconds % 1_000_000_000:09d}"
                    )

                case _:
                    fraction = ""

            if current.tzinfo is _datetime().UTC:
                suffix = "Z"

            else:
                suffix = current.strftime("%z")

                if suffix:
                    suffix = f"{suffix[:-2]}:{suffix[-2:]}"

            return "".join(
                (
                    prefix,
                    fraction,
                    suffix,
                )
            )

        def convert_time_zone_enum_value(
            self,
            input_type,
            output_type=None,
        ):
            TimeZone = (
                _TimeZone()
            )
            EnumConversionValue = (
                _EnumConversionValue()
            )

            if output_type is None:
                output_type = EnumConversionValue.STRING

            match output_type:
                case EnumConversionValue.STRING:
                    match input_type:
                        case TimeZone.LOCAL:
                            return "local"

                        case TimeZone.UTC:
                            return "utc"

                        case TimeZone.CUSTOM:
                            return "custom"

                        case _:
                            return "local"

                case EnumConversionValue.ENUM:
                    match str(input_type).lower():
                        case "local":
                            return TimeZone.LOCAL

                        case "utc":
                            return TimeZone.UTC

                        case "custom":
                            return TimeZone.CUSTOM

                        case _:
                            return TimeZone.LOCAL

                case EnumConversionValue.CUSTOM:
                    match str(input_type).lower():
                        case "local":
                            return _datetime().datetime.now().astimezone().tzinfo

                        case "utc":
                            return _datetime().UTC

                        case "custom":
                            return _datetime().datetime.now().astimezone().tzinfo

                        case _:
                            return _datetime().datetime.now().astimezone().tzinfo

                case _:
                    return EnumConversionValue.NONE

        def convert_time_unit_enum_value(
            self,
            input_type,
            output_type=None,
        ):
            EnumConversionValue = (
                _EnumConversionValue()
            )
            TimeUnit = (
                _TimeUnit()
            )

            if output_type is None:
                output_type = EnumConversionValue.STRING

            match output_type:
                case EnumConversionValue.STRING:
                    match input_type:
                        case TimeUnit.NANOSECOND:
                            return "nanosecond"

                        case TimeUnit.MICROSECOND:
                            return "microsecond"

                        case TimeUnit.MILLISECOND:
                            return "millisecond"

                        case TimeUnit.SECOND:
                            return "second"

                        case TimeUnit.MINUTE:
                            return "minute"

                        case TimeUnit.HOUR:
                            return "hour"

                        case TimeUnit.DAY:
                            return "day"

                        case TimeUnit.WEEK:
                            return "week"

                        case TimeUnit.MONTH:
                            return "month"

                        case TimeUnit.YEAR:
                            return "year"

                        case TimeUnit.DECADE:
                            return "decade"

                        case TimeUnit.CENTURY:
                            return "century"

                        case TimeUnit.MILLENNIUM:
                            return "millennium"

                        case _:
                            return "none"

                case EnumConversionValue.ENUM:
                    match str(input_type).lower():
                        case "nanosecond" | "ns":
                            return TimeUnit.NANOSECOND

                        case "microsecond" | "us":
                            return TimeUnit.MICROSECOND

                        case "millisecond" | "ms":
                            return TimeUnit.MILLISECOND

                        case "second" | "sec":
                            return TimeUnit.SECOND

                        case "minute" | "min":
                            return TimeUnit.MINUTE

                        case "hour" | "hr":
                            return TimeUnit.HOUR

                        case "day" | "d":
                            return TimeUnit.DAY

                        case "week" | "wk":
                            return TimeUnit.WEEK

                        case "month" | "mon":
                            return TimeUnit.MONTH

                        case "year" | "yr":
                            return TimeUnit.YEAR

                        case "decade" | "deca":
                            return TimeUnit.DECADE

                        case "century" | "cen":
                            return TimeUnit.CENTURY

                        case "millennium" | "mil":
                            return TimeUnit.MILLENNIUM

                        case _:
                            return TimeUnit.NONE

                case _:
                    return EnumConversionValue.NONE

        def read_entry_executing_script_filesystem_path(self):
            return (
                _pathlib().Path(__file__).parent.parent.parent.parent.resolve()
            )

        def read_rss_via_status(self):            
            with open("/proc/self/status", "r") as file:
                for line in file:
                    if line.startswith("VmRSS:"):
                        return int(line.split()[1]) * 1024

            return 0

        def read_rss_via_statm(self):
            with open("/proc/self/statm", "r") as file:
                resident_pages = int(file.read().split()[1])

            return resident_pages * _os().sysconf("SC_PAGE_SIZE")

        def read_rss_maxrss(self):
            usage = _resource().getrusage(_resource().RUSAGE_SELF)

            return usage.ru_maxrss

        
    _RedundantImplementationManager = __RedundantImplementationManager
    _allocate = lambda: None


def RedundantImplementationManager():
    if _RedundantImplementationManager is None:
        _allocate()

    return _RedundantImplementationManager

# RedundantImplementationManager().read_singleton()




# def run_end_checkpoint(self, **kwargs):
#     raw_timestamp_end = _time().time_ns()

#     redundant_implementation_manager = (
#         _RedundantImplementationManager().read_singleton()
#     )
#     redundant_implementation_manager.throw_if_undefined(
#         kwargs
#     )
#     redundant_implementation_manager.throw_if_invalid_instance(
#         kwargs, (dict)
#     )

#     internals_configuration_manager = (
#         _InternalsConfigurationManager().read_singleton()
#     )
#     method_reference = (
#         self.read_kwargs_method_reference(
#             kwargs
#         )
#     )
#     checkpoint_state = (
#         self.read_checkpoint_state(
#             method_reference
#         )
#     )
#     checkpoint_state = (
#         self.setup_initial_checkpoint_state(
#             checkpoint_state
#         )
#     )
#     checkpoint_log = (
#         self.setup_checkpoint_log(
#             "end",
#             checkpoint_state
#         )
#     )
#     is_checkpoint_log_filtered = (
#         self.is_checkpoint_log_filtered(
#             checkpoint_log
#         )
#     )
#     if is_checkpoint_log_filtered:
#         return True

#     self.handle_console_outputs(
#         checkpoint_log
#     )
#     self.handle_file_outputs(
#         checkpoint_log
#     )

#     self.handle_checkpoint_pagination()

#     return True


# def run_checkpoint(self, **kwargs):  
#     raw_timestamp_end = _time().time_ns()
#     redundant_implementation_manager = (
#         _RedundantImplementationManager().read_singleton()
#     )
#     raw_rss_delta_status = (
#         redundant_implementation_manager.read_rss_via_status()
#     )
#     raw_rss_delta_statm = (
#         redundant_implementation_manager.read_rss_via_statm()
#     )
#     raw_rss_maxrss = (
#         redundant_implementation_manager.read_rss_maxrss()
#     )
    
#     internals_configuration_manager = (
#         _InternalsConfigurationManager().read_singleton()
#     )
#     redundant_implementation_manager.throw_if_invalid_instance(
#         kwargs, (dict)
#     )
#     macros = (
#         internals_configuration_manager
#             .read_macros()
#     )
#     checkpoint_type = (
#         kwargs.get(
#             "checkpoint_type", ""
#         ) or ""
#     )
#     redundant_implementation_manager.throw_if_invalid_instance(
#         checkpoint_type, (str)
#     )
#     redundant_implementation_manager.throw_if_not_collection_item(
#         checkpoint_type, self._valid_checkpoint_types
#     )

#     method_reference = (
#         kwargs.get(
#             "method_reference", None
#         )
#     )
#     redundant_implementation_manager.throw_if_invalid_callable(
#         method_reference
#     )
#     redundant_implementation_manager.throw_if_not_collection_item(
#         method_reference, self._checkpoint_states
#     )

#     checkpoint_state = (
#         self._checkpoint_states.get(method_reference) or {}
#     )
#     redundant_implementation_manager.throw_if_undefined(
#         checkpoint_state
#     )
#     redundant_implementation_manager.throw_if_invalid_instance(
#         checkpoint_state, (dict)
#     )

#     match checkpoint_type:
#         case "start":
#             checkpoint_state["call_count"] += 1

#         case "end":
#             checkpoint_state["raw_timestamp_end"] = (
#                 raw_timestamp_end
#             )

#         case _:
            # redundant_implementation_manager.throw_if_not_collection_item(
            #     checkpoint_type, self._valid_checkpoint_types
            # )

#     checkpoint_state["checkpoint_count"] += 1
#     debug_properties = (
#         internals_configuration_manager
#             .read_debug_properties()
#     )

#     checkpoint_log_data = {}
#     for log_property in debug_properties:
#         if not log_property:
#             continue

#         redundant_implementation_manager.throw_if_invalid_instance(
#             log_property, (dict)
#         )

#         log_property_is_enabled = (
#             log_property.get("is_enabled", True)
#         )
#         redundant_implementation_manager.throw_if_invalid_instance(
#             log_property_is_enabled, (bool)
#         )
#         if not log_property_is_enabled:
#             continue

#         log_property_type = (
#             log_property.get("type", "") or ""
#         )
#         redundant_implementation_manager.throw_if_invalid_instance(
#             log_property_type, (str)
#         )
#         redundant_implementation_manager.throw_if_undefined(
#             log_property_type
#         )

#         log_property_name = (
#             log_property.get("name", log_property_type) or log_property_type
#         )
#         redundant_implementation_manager.throw_if_invalid_instance(
#             log_property_name, (str)
#         )
#         redundant_implementation_manager.throw_if_undefined(
#             log_property_name
#         )

#         value = None
#         match log_property_type:
#             case "name":
#                 value = (
#                     checkpoint_state["name"]
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (str)
#                 )                        

#             case "call_count":
#                 value = (
#                     checkpoint_state["call_count"]
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (int)
#                 )

#             case "checkpoint_count":
#                 value = (
#                     checkpoint_state["checkpoint_count"]
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (int)
#                 )

#             case "raw_timestamp_start":
#                 value = (
#                     checkpoint_state["raw_timestamp_start"]
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (int)
#                 )

#             case "raw_timestamp_end":
#                 value = (
#                     checkpoint_state["raw_timestamp_end"]
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (int)
#                 )

#             case "file_reference":
#                 value = (
#                     checkpoint_state["file_reference"]
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (str)
#                 )

#             case "module_name":
#                 value = (
#                     checkpoint_state["module_name"]
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (str)
#                 )

#             case "class_name":
#                 value = (
#                     checkpoint_state["class_name"]
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (str)
#                 )

#             case "method_name":
#                 value = (
#                     checkpoint_state["method_name"]
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (str)
#                 )
            
#             case "method_reference":
#                 value = (
#                     method_reference
#                 )

#             case "level":
#                 value = (
#                     log_property.get("value", "debug") or "debug"
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (str)
#                 )

#             case "message":
#                 value = (
#                     f"'{checkpoint_type}' checkpoint reached"
#                 )                        

#             case "checkpoint_type":
#                 value = (
#                     checkpoint_type
#                 )                        

#             case "raw_runtime_duration":
#                 value = (
#                     checkpoint_state["raw_timestamp_end"] - checkpoint_state["raw_timestamp_start"]
#                     if checkpoint_state["raw_timestamp_end"]
#                     else 0.0
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (int, float)
#                 )                        

#             case "raw_rss_delta_status":
#                 value = (
#                     raw_rss_delta_status
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (int)
#                 )                        

#             case "raw_rss_delta_statm":
#                 value = (
#                     raw_rss_delta_statm
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (int)
#                 )                        

#             case "raw_rss_maxrss":
#                 value = (
#                     raw_rss_maxrss
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (int)
#                 )

#             case "timestamp_datetime":
#                 timezone_type = (
#                     log_property.get(
#                         "timezone_type",
#                         "utc"
#                     ) or "utc"
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     timezone_type, (str)
#                 )                 
#                 timezone_format = (
#                     log_property.get(
#                         "timezone_format",
#                         "%Y-%m-%dT%H-%M-%S"
#                     ) or "%Y-%m-%dT%H-%M-%S"
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     timezone_format, (str)
#                 )
#                 time_unit = (
#                     log_property.get(
#                         "time_unit",
#                         "ns"
#                     ) or "ns"
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     time_unit, (str)
#                 )

#                 value = (
#                     redundant_implementation_manager
#                         .generate_current_timestamp({
#                             "timezone_format": timezone_format,
#                             "timezone_type": timezone_type,
#                             "time_unit": time_unit,
#                         })
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     value, (str)
#                 )

#             case _:
#                 redundant_implementation_manager.throw_if_not_collection_item(
#                     log_property_type,
#                     self._valid_checkpoint_log_property_types
#                 )                        

#         checkpoint_log_data[log_property_name] = (
#             value
#         )

#     filter_is_enabled = (
#         internals_configuration_manager
#             .read_debug_filter_is_enabled()
#     )
#     if filter_is_enabled:
#         filter_included_items = (
#             internals_configuration_manager
#                 .read_debug_filter_included()
#         )
#         filter_excluded_items = (
#             internals_configuration_manager
#                 .read_debug_filter_excluded()
#         )
#         if filter_included_items:
#             filter_result = (
#                 any(
#                     all(
#                         _re().search(
#                             value,
#                             str(checkpoint_log_data.get(property_name, ""))
#                         ) is not None
#                         for property_name, value in filter_item.items()
#                     )
#                     for filter_item in filter_included_items
#                 )
#             )
#             if not filter_result:
#                 return True

#         elif filter_excluded_items:
#             filter_result = (
#                 any(
#                     all(
#                         _re().search(
#                             value,
#                             str(checkpoint_log_data.get(property_name, ""))
#                         ) is not None
#                         for property_name, value in filter_item.items()
#                     )
#                     for filter_item in filter_excluded_items
#                 )
#             )
#             if filter_result:
#                 return True        
    
#     console_is_enabled = (
#         internals_configuration_manager
#             .read_debug_console_is_enabled()
#     )
#     file_is_enabled = (
#         internals_configuration_manager
#             .read_debug_file_is_enabled()
#     )
#     file_is_immediate = (
#         internals_configuration_manager
#             .read_debug_file_is_immediate()
#     )
#     if console_is_enabled:
#         console_formats = (
#             internals_configuration_manager
#                 .read_debug_console_formats()
#         )
        
#         current_logs = []
#         for console_format_data in console_formats:
#             if not console_format_data:
#                 continue
                
#             redundant_implementation_manager.throw_if_invalid_instance(
#                 console_format_data, (dict)
#             )

#             console_format_data_is_enabled = (
#                 console_format_data.get(
#                     "is_enabled", True
#                 )
#             )
#             redundant_implementation_manager.throw_if_invalid_instance(
#                 console_format_data_is_enabled, (bool)
#             )

#             if not console_format_data_is_enabled:
#                 continue

#             console_format_data_type = (
#                 console_format_data.get(
#                     "type", ""
#                 ) or ""
#             )
#             redundant_implementation_manager.throw_if_invalid_instance(
#                 console_format_data_type, (str)
#             )
#             redundant_implementation_manager.throw_if_undefined(
#                 console_format_data_type
#             )
#             redundant_implementation_manager.throw_if_not_collection_item(
#                 console_format_data_type,
#                 self._valid_checkpoint_log_formats
#             )

#             console_properties = (
#                 console_format_data.get(
#                     "properties",
#                     checkpoint_log_data.keys()
#                 ) or checkpoint_log_data.keys()
#             )
#             redundant_implementation_manager.throw_if_invalid_instance(
#                 console_properties, (tuple, list)
#             )

#             console_format_data_raw_color = (
#                 console_format_data.get(
#                     "raw_color", "\u001b[35m"
#                 ) or "\u001b[35m"
#             )
#             redundant_implementation_manager.throw_if_invalid_instance(
#                 console_format_data_raw_color, (str)
#             )
#             if not redundant_implementation_manager.is_styling_supported():
#                 console_format_data_raw_color = ""

#             current_log = ""
#             match console_format_data_type:
#                 case "text":                            
#                     console_format_data_format = (
#                         console_format_data.get(
#                             "format", ""
#                         ) or ""
#                     )                            
#                     redundant_implementation_manager.throw_if_invalid_instance(
#                         console_format_data_format, (str)
#                     )
#                     redundant_implementation_manager.throw_if_undefined(
#                         console_format_data_format
#                     )                            

#                     current_log_filtered = console_format_data_format
#                     for key in console_properties:
#                         current_log_filtered = current_log_filtered.replace(
#                             f"${{{{ {key} }}}}", str(checkpoint_log_data.get(key, ""))
#                         )

#                     current_log = (
#                         current_log_filtered
#                     )

#                 case "json":
#                     current_log_filtered = {}
#                     for key in console_properties:
#                         current_log_filtered[key] = value

#                     current_log = (
#                         current_log_filtered
#                     )

#                 case _:
#                     redundant_implementation_manager.throw_if_not_collection_item(
#                         console_format_data_type,
#                         self._valid_checkpoint_log_formats
#                     )      

#             if console_format_data_raw_color:
#                 current_log = (
#                     f"{console_format_data_raw_color}{current_log}\033[0m"
#                 )

#             current_logs.append(
#                 current_log
#             )

#         for current_log in current_logs:
#             redundant_implementation_manager.throw_if_undefined(
#                 current_log
#             )

#             print(current_log)


#     file_is_immediate = (
#         internals_configuration_manager
#             .read_debug_file_is_immediate()
#     )
#     redundant_implementation_manager.throw_if_invalid_instance(
#         file_is_immediate, (bool)
#     )

#     if file_is_enabled and not file_is_immediate:
#         self._checkpoint_logs.append(
#             checkpoint_log_data
#         )

#     elif file_is_enabled and file_is_immediate:
#         file_internal_is_enabled = (
#             internals_configuration_manager
#                 .read_debug_file_internal_is_enabled()
#         )
#         redundant_implementation_manager.throw_if_invalid_instance(
#             file_internal_is_enabled, (bool)
#         )
        
#         file_external_is_enabled = (
#             internals_configuration_manager
#                 .read_debug_file_external_is_enabled()
#         )
#         redundant_implementation_manager.throw_if_invalid_instance(
#             file_external_is_enabled, (bool)
#         )

#         entry_executing_script_filesystem_path = (
#             redundant_implementation_manager
#                 .read_entry_executing_script_filesystem_path()
#         )
#         redundant_implementation_manager.throw_if_invalid_instance(
#             entry_executing_script_filesystem_path, (_pathlib().Path, str)
#         )

#         if file_internal_is_enabled:
#             internal_formats = (
#                 internals_configuration_manager
#                     .read_debug_file_internal_formats()
#             )
#             redundant_implementation_manager.throw_if_invalid_instance(
#                 internal_formats, (tuple, list)
#             )                    
            
#             for internal_format_item in internal_formats:
#                 redundant_implementation_manager.throw_if_undefined(
#                     internal_format_item
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     internal_format_item, (dict)
#                 )

#                 format_is_enabled = (
#                     internal_format_item.get("is_enabled", True)
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     format_is_enabled, (bool)
#                 )
#                 if not format_is_enabled:
#                     continue

#                 format_type = (
#                     internal_format_item.get("type", "") or ""
#                 )
#                 redundant_implementation_manager.throw_if_undefined(
#                     format_type
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     format_type, (str)
#                 )
#                 redundant_implementation_manager.throw_if_not_collection_item(
#                     format_type,
#                     self._valid_checkpoint_log_formats
#                 )

#                 format_properties = (
#                     internal_format_item.get(
#                         "properties",
#                         checkpoint_log_data.keys()
#                     ) or checkpoint_log_data.keys()
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     format_properties, (tuple, list)
#                 )

#                 format_outputs = (
#                     internal_format_item.get("outputs", tuple()) or tuple()
#                 )
#                 redundant_implementation_manager.throw_if_undefined(
#                     format_outputs
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     format_outputs, (tuple, list)
#                 )

#                 current_log = ""
#                 match format_type:
#                     case "text":                                                                        
#                         internal_format = (
#                             internal_format_item.get("format", "") or ""
#                         )
#                         redundant_implementation_manager.throw_if_undefined(
#                             internal_format
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             internal_format, (str)
#                         )
            
#                         current_log_filtered = internal_format
#                         for key in format_properties:
#                             current_log_filtered = current_log_filtered.replace(
#                                 f"${{{{ {key} }}}}", str(checkpoint_log_data.get(key, ""))
#                             )

#                         current_log = (
#                             current_log_filtered
#                         )

#                     case "json":
#                         current_log_filtered = {}
#                         for key in format_properties:
#                             current_log_filtered[key] = value

#                         current_log = (
#                             current_log_filtered
#                         )

#                     case _:
#                         redundant_implementation_manager.throw_if_not_collection_item(
#                             format_type,
#                             self._valid_checkpoint_log_formats
#                         )

#                 if format_outputs:
#                     for format_output in format_outputs:
#                         redundant_implementation_manager.throw_if_undefined(
#                             format_output
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output, (dict)
#                         )

#                         format_output_is_enabled = (
#                             format_output.get("is_enabled", True)
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output_is_enabled, (bool)
#                         )
#                         if not format_output_is_enabled:
#                             continue

#                         format_output_macros_name = (
#                             format_output.get("macros_name", "") or ""
#                         )
#                         redundant_implementation_manager.throw_if_undefined(
#                             format_output_macros_name
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output_macros_name, (str)
#                         )

#                         format_output_macros_value = (
#                             macros.get(format_output_macros_name, "") or ""
#                         )
#                         redundant_implementation_manager.throw_if_undefined(
#                             format_output_macros_value
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output_macros_value, (str)
#                         )

#                         format_output_file_extension = (
#                             format_output.get("file_extension", "") or ""
#                         )
#                         redundant_implementation_manager.throw_if_undefined(
#                             format_output_file_extension
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output_file_extension, (str)
#                         )                                

#                         format_folder_paths = (
#                             internals_configuration_manager
#                                 .read_debug_file_internal_format_folder_paths()
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_folder_paths, (tuple, list)
#                         )

#                         for format_foler_path in format_folder_paths:
#                             redundant_implementation_manager.throw_if_undefined(
#                                 format_foler_path
#                             )
#                             redundant_implementation_manager.throw_if_invalid_instance(
#                                 format_foler_path, (str)
#                             )

#                             full_filesystem_path = (
#                                 entry_executing_script_filesystem_path /
#                                 format_foler_path /
#                                 f"{format_output_macros_value}.{format_output_file_extension}"
#                             )

#                             match format_type:
#                                 case "text":                                                                        
#                                     redundant_implementation_manager.append_text_file(
#                                         full_filesystem_path,
#                                         current_log,
#                                     )

#                                 case "json":
#                                     redundant_implementation_manager.append_json_file(
#                                         full_filesystem_path,
#                                         current_log,
#                                     )

#                                 case _:
#                                     redundant_implementation_manager.throw_if_not_collection_item(
#                                         format_type,
#                                         self._valid_checkpoint_log_formats
#                                     )             

#         if file_external_is_enabled:
#             external_formats = (
#                 internals_configuration_manager
#                     .read_debug_file_external_formats()
#             )
#             redundant_implementation_manager.throw_if_invalid_instance(
#                 external_formats, (tuple, list)
#             )                    
            

#             for external_format_item in external_formats:
#                 redundant_implementation_manager.throw_if_undefined(
#                     external_format_item
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     external_format_item, (dict)
#                 )

#                 format_is_enabled = (
#                     external_format_item.get("is_enabled", True)
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     format_is_enabled, (bool)
#                 )
#                 if not format_is_enabled:
#                     continue

#                 format_type = (
#                     external_format_item.get("type", "") or ""
#                 )
#                 redundant_implementation_manager.throw_if_undefined(
#                     format_type
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     format_type, (str)
#                 )
#                 redundant_implementation_manager.throw_if_not_collection_item(
#                     format_type,
#                     self._valid_checkpoint_log_formats
#                 )

#                 format_properties = (
#                     external_format_item.get(
#                         "properties",
#                         checkpoint_log_data.keys()
#                     ) or checkpoint_log_data.keys()
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     format_properties, (tuple, list)
#                 )

#                 format_outputs = (
#                     external_format_item.get("outputs", tuple()) or tuple()
#                 )
#                 redundant_implementation_manager.throw_if_undefined(
#                     format_outputs
#                 )
#                 redundant_implementation_manager.throw_if_invalid_instance(
#                     format_outputs, (tuple, list)
#                 )

#                 current_log = ""
#                 match format_type:
#                     case "text":                                                                        
#                         external_format = (
#                             external_format_item.get("format", "") or ""
#                         )
#                         redundant_implementation_manager.throw_if_undefined(
#                             external_format
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             external_format, (str)
#                         )
            
#                         current_log_filtered = external_format
#                         for key in format_properties:
#                             current_log_filtered = current_log_filtered.replace(
#                                 f"${{{{ {key} }}}}", str(checkpoint_log_data.get(key, ""))
#                             )

#                         current_log = (
#                             current_log_filtered
#                         )

#                     case "json":
#                         current_log_filtered = {}
#                         for key in format_properties:
#                             current_log_filtered[key] = value

#                         current_log = (
#                             current_log_filtered
#                         )

#                     case _:
#                         redundant_implementation_manager.throw_if_not_collection_item(
#                             format_type,
#                             self._valid_checkpoint_log_formats
#                         )

#                 if format_outputs:
#                     for format_output in format_outputs:
#                         redundant_implementation_manager.throw_if_undefined(
#                             format_output
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output, (dict)
#                         )

#                         format_output_is_enabled = (
#                             format_output.get("is_enabled", True)
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output_is_enabled, (bool)
#                         )
#                         if not format_output_is_enabled:
#                             continue

#                         format_output_macros_name = (
#                             format_output.get("macros_name", "") or ""
#                         )
#                         redundant_implementation_manager.throw_if_undefined(
#                             format_output_macros_name
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output_macros_name, (str)
#                         )

#                         format_output_macros_value = (
#                             macros.get(format_output_macros_name, "") or ""
#                         )
#                         redundant_implementation_manager.throw_if_undefined(
#                             format_output_macros_value
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output_macros_value, (str)
#                         )

#                         format_output_file_extension = (
#                             format_output.get("file_extension", "") or ""
#                         )
#                         redundant_implementation_manager.throw_if_undefined(
#                             format_output_file_extension
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_output_file_extension, (str)
#                         )

#                         format_folder_paths = (
#                             internals_configuration_manager
#                                 .read_debug_file_external_format_folder_paths()
#                         )
#                         redundant_implementation_manager.throw_if_invalid_instance(
#                             format_folder_paths, (tuple, list)
#                         )

#                         for format_foler_path in format_folder_paths:
#                             redundant_implementation_manager.throw_if_undefined(
#                                 format_foler_path
#                             )
#                             redundant_implementation_manager.throw_if_invalid_instance(
#                                 format_foler_path, (str)
#                             )

#                             full_filesystem_path = (
#                                 _pathlib().Path(format_foler_path) /
#                                 f"{format_output_macros_value}.{format_output_file_extension}"
#                             )

#                             match format_type:
#                                 case "text":                                                                        
#                                     redundant_implementation_manager.append_text_file(
#                                         full_filesystem_path,
#                                         current_log,
#                                     )

#                                 case "json":
#                                     redundant_implementation_manager.append_json_file(
#                                         full_filesystem_path,
#                                         current_log,
#                                     )

#                                 case _:
#                                     redundant_implementation_manager.throw_if_not_collection_item(
#                                         format_type,
#                                         self._valid_checkpoint_log_formats
#                                     )                                    


#     if internals_configuration_manager.read_debug_pagination_is_enabled():
#         self._current_pagination_count += 1
#         maximum_pagination_count = (
#             internals_configuration_manager.read_debug_pagination_count()
#         )
#         if self._current_pagination_count >= maximum_pagination_count:
#             input_value = input("> 'debug.pagination.is_enabled' has been enabled, press 'Enter' to continue debugging")
#             self._current_pagination_count = 0

#     if checkpoint_type == "start":
#         timestamp_now = (
#             _time().time_ns()
#         )

#         checkpoint_state["raw_timestamp_start"] = (
#             timestamp_now
#         )
#         checkpoint_log_data["raw_timestamp_start"] = (
#             timestamp_now
#         )

#     return True
