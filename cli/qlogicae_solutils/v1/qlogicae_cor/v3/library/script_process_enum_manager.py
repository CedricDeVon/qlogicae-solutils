__all__ = (
    "ScriptProcessEnumManager",
)

_ScriptProcessEnumManager = None
_ImportManager = None

_ScriptProcess = None
_EnumConversionValue = None


def _allocate():
    global _allocate
    global _ScriptProcessEnumManager

    from .abstract_manager import AbstractManager

    class __ScriptProcessEnumManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _ScriptProcess
                global _EnumConversionValue

                _ImportManager = (
                    ImportManager
                )

                _EnumConversionValue = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.enum_conversion_value",
                        member="EnumConversionValueScriptProcess",
                        is_member_callable=True,
                    )
                )
                _ScriptProcess = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.script_process",
                        member="ScriptProcess",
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
            ScriptProcess = (
                _ScriptProcess()
            )

            if output_type is None:
                output_type = EnumConversionValue.STRING

            match output_type:
                case EnumConversionValue.STRING:
                    match input_type:
                        case ScriptProcess.SHELL:
                            return "shell"

                        case ScriptProcess.SUBPROCESS:
                            return "subprocess"

                        case _:
                            return "none"

                case EnumConversionValue.ENUM:
                    match str(input_type).lower():
                        case "shell":
                            return ScriptProcess.SHELL

                        case "subprocess":
                            return ScriptProcess.SUBPROCESS

                        case _:
                            return ScriptProcess.SUBPROCESS

                case _:
                    return EnumConversionValue.NONE


    _ScriptProcessEnumManager = __ScriptProcessEnumManager
    _allocate = lambda: None


def ScriptProcessEnumManager():
    if _ScriptProcessEnumManager is None:
        _allocate()

    return _ScriptProcessEnumManager


# ScriptProcessEnumManager()


