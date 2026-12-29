__all__ = (
    "TimestampManager",
)

_TimestampManager = None
_ImportManager = None

_time = None
_datetime = None
_TimeUnit = None
_Timestamp = None
_TimeZoneEnumManager = None
_EnumConversionValue = None
_TimeZonePluginDataManager = None
_TimestampPluginDataManager = None

def _allocate():
    global _allocate
    global _TimestampManager

    from .abstract_manager import AbstractManager

    class __TimestampManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _time
                global _datetime
                global _TimeUnit
                global _Timestamp
                global _TimeZoneEnumManager
                global _EnumConversionValue
                global _TimeZonePluginDataManager
                global _TimestampPluginDataManager

                _ImportManager = (
                    ImportManager
                )

                _time = (
                    _ImportManager().read_singleton().import_module(
                        path="time"
                    )
                )
                _datetime = (
                    _ImportManager().read_singleton().import_module(
                        path="datetime",
                    )
                )
                _TimeUnit = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.time_unit",
                        member="TimeUnit",
                        is_member_callable=True,
                    )
                )
                _TimeZoneEnumManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.time_zone_enum_manager",
                        member="TimeZoneEnumManager",
                        is_member_callable=True,
                    )
                )
                _EnumConversionValue = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.enum_conversion_value",
                        member="EnumConversionValue",
                        is_member_callable=True,
                    )
                )
                _TimeZonePluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.time_zone_plugin_data_manager",
                        member="TimeZonePluginDataManager",
                        is_member_callable=True,
                    )
                )
                _TimestampPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.timestamp_plugin_data_manager",
                        member="TimestampPluginDataManager",
                        is_member_callable=True,
                    )
                )
                _Timestamp = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.timestamp",
                        member="Timestamp",
                        is_member_callable=True,
                    )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def generate_current_timestamp(
            self,
            timestamp=None,
            time_unit=None,
        ):
            Timestamp = (
                _Timestamp()
            )
            TimeUnit = (
                _TimeUnit()
            )

            if timestamp is None:
                timestamp = Timestamp.ISO_DATE_STRING

            if time_unit is None:
                time_unit = TimeUnit.NANOSECOND

            timestamp_nanoseconds = _time().time_ns()

            time_zone_type_string = (
                _TimeZonePluginDataManager()
                    .read_singleton()
                    .read_selected_time_zone_type()
            )
            time_zone_type = (
                _TimeZoneEnumManager()
                    .read_singleton()
                    .convert_value(
                        time_zone_type_string,
                        _EnumConversionValue().CUSTOM
                    )
            )

            current = _datetime().datetime.fromtimestamp(
                timestamp_nanoseconds / 1_000_000_000,
                time_zone_type,
            )

            timestamp_data_manager = (
                _TimestampPluginDataManager()
                    .read_singleton()
            )

            match time_unit:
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

            match timestamp:
                case Timestamp.ISO_DATE_STRING:
                    prefix = current.strftime(
                        timestamp_data_manager
                            .read_date_timestamp_format()
                    )

                case Timestamp.ISO_FILESYSTEM_STRING:
                    prefix = current.strftime(
                        timestamp_data_manager
                            .read_filesystem_timestamp_format()
                    )
                    suffix = suffix.replace(":", "-")

                case _:
                    return ""

            return "".join(
                (
                    prefix,
                    fraction,
                    suffix,
                )
            )

    _TimestampManager = __TimestampManager
    _allocate = lambda: None


def TimestampManager():
    if _TimestampManager is None:
        _allocate()

    return _TimestampManager


# TimestampManager()


