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

        def write_text_file(self, target_filesystem_path, content):
            path = _pathlib().Path(target_filesystem_path)

            path.parent.mkdir(parents=True, exist_ok=True)

            with path.open("w", encoding=self.read_default_text_encoding()) as file:
                file.write(f"{content}")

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
                data, (dict, tuple, list)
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
                        default=self.normalize_json_value,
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

