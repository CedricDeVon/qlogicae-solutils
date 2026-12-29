__all__ = (
    "LogLevelEnumManager",
)

_LogLevelEnumManager = None
_ImportManager = None

_logging = None
_EnumConversionValue = None


def _allocate():
    global _allocate
    global _LogLevelEnumManager

    from .abstract_manager import AbstractManager

    class __LogLevelEnumManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .external_dependency_manager import ImportManager

                global _logging
                global _EnumConversionValue

                _ImportManager = (
                    ImportManager
                )

                _logging = (
                    _ImportManager().read_singleton().import_module(
                        path="logging",
                    )
                )
                _EnumConversionValue = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.enum_conversion_value",
                        member="EnumConversionValue",
                        is_member_callable=True,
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
            logging = (
                _logging()
            )

            if output_type is None:
                output_type = EnumConversionValue.STRING

            match output_type:
                case EnumConversionValue.STRING:
                    match input_type:
                        case logging.DEBUG:
                            return "debug"

                        case logging.INFO:
                            return "info"

                        case logging.WARNING:
                            return "warning"

                        case logging.ERROR:
                            return "error"

                        case logging.CRITICAL:
                            return "critical"

                        case _:
                            return "info"

                case EnumConversionValue.CUSTOM:
                    match str(input_type).lower():
                        case "debug":
                            return logging.DEBUG

                        case "info":
                            return logging.INFO

                        case "warning":
                            return logging.WARNING

                        case "error":
                            return logging.ERROR

                        case "critical":
                            return logging.CRITICAL

                        case _:
                            return logging.INFO

                case _:
                    return EnumConversionValue.NONE


    _LogLevelEnumManager = __LogLevelEnumManager
    _allocate = lambda: None


def LogLevelEnumManager():
    if _LogLevelEnumManager is None:
        _allocate()

    return _LogLevelEnumManager


# LogLevelEnumManager()
