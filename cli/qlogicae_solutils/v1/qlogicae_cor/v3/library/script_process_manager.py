__all__ = (
    "ScriptProcessManager",
)

_ScriptProcessManager = None
_ExternalDependencyManager = None

_shlex = None
_subprocess = None
_TextEncodingDataManager = None
_ScriptProcessDataManager = None


def _allocate():
    global _allocate
    global _ScriptProcessManager

    from .abstract_manager import AbstractManager

    class __ScriptProcessManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _shlex
                global _subprocess
                global _TextEncodingDataManager
                global _ScriptProcessDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _shlex = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="shlex",
                    )
                )
                _subprocess = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="subprocess",
                    )
                )
                _TextEncodingDataManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.text_encoding_data_manager",
                        member="TextEncodingDataManager",
                        is_member_callable=True,
                    )
                )
                _ScriptProcessDataManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.script_process_data_manager",
                        member="ScriptProcessDataManager",
                        is_member_callable=True,
                    )
                )

            return True

        def execute_command(
            self,
            command,
            process_type=None,
            encoding=None,
        ):
            if not command:
                raise ValueError("")

            script_process_data_manager = (
                _ScriptProcessDataManager()
                    .read_singleton()
            )

            if not process_type:
                process_type = (
                    script_process_data_manager
                        .read_script_process_type()
                )

            valid_script_process_types = (
                script_process_data_manager
                    .read_valid_script_process_types()
            )

            if process_type not in valid_script_process_types:
                raise ValueError("")

            if not encoding:
                encoding = (
                    _TextEncodingDataManager()
                        .read_singleton()
                        .read_selected_encoding_type()
                )

            match process_type.lower():
                case "subprocess":
                    value = _subprocess().run(
                        _shlex().split(command),
                        encoding=encoding,
                        text=True,
                    )

                case "shell":
                    value = _subprocess().run(  # nosec B604
                        command,
                        encoding=encoding,
                        text=True,
                        shell=True,
                    )

                case _:
                    raise ValueError("")

            return value


    _ScriptProcessManager = __ScriptProcessManager
    _allocate = lambda: None


def ScriptProcessManager():
    if _ScriptProcessManager is None:
        _allocate()

    return _ScriptProcessManager


# ScriptProcessManager()
