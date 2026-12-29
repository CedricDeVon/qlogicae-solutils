__all__ = (
    "TimeUnitEnumManager",
)

_TimeUnitEnumManager = None
_ImportManager = None

_TimeUnit = None
_EnumConversionValue = None


def _allocate():
    global _allocate
    global _TimeUnitEnumManager

    from .abstract_manager import AbstractManager

    class __TimeUnitEnumManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _TimeUnit
                global _EnumConversionValue

                _ImportManager = (
                    ImportManager
                )

                _EnumConversionValue = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.enum_conversion_value",
                        member="EnumConversionValue",
                        is_member_callable=True
                    )
                )
                _TimeUnit = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.time_unit",
                        member="TimeUnit",
                        is_member_callable=True
                    )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def convert_value(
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

    _TimeUnitEnumManager = __TimeUnitEnumManager
    _allocate = lambda: None


def TimeUnitEnumManager():
    if _TimeUnitEnumManager is None:
        _allocate()

    return _TimeUnitEnumManager


# TimeUnitEnumManager()


