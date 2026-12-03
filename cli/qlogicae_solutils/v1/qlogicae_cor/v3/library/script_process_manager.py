__all__ = (
    "ScriptProcessManager",
)

_ScriptProcessManager = None
_ImportManager = None

_shlex = None
_subprocess = None
_TextEncodingPluginDataManager = None
_ScriptProcessPluginDataManager = None


def _allocate():
    global _allocate
    global _ScriptProcessManager

    from .abstract_manager import AbstractManager

    class __ScriptProcessManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _shlex
                global _subprocess
                global _TextEncodingPluginDataManager
                global _ScriptProcessPluginDataManager

                _ImportManager = (
                    ImportManager()
                )
                _shlex = (
                    _ImportManager().read_singleton().import_module(
                        path="shlex",
                    )
                )
                _subprocess = (
                    _ImportManager().read_singleton().import_module(
                        path="subprocess",
                    )
                )
                _TextEncodingPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.text_encoding_plugin_data_manager",
                        member="TextEncodingPluginDataManager",
                        is_member_callable=True,
                    )
                )
                _ScriptProcessPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.script_process_plugin_data_manager",
                        member="ScriptProcessPluginDataManager",
                        is_member_callable=True,
                    )
                )

            return True

        def write_execute_script_kwargs(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

            script_process_plugin_data_manager = (
                _ScriptProcessPluginDataManager()
                    .read_singleton()
            )
            text_encoding_plugin_data_manager = (
                _TextEncodingPluginDataManager()
                    .read_singleton()
            )

            if "command" not in kwargs:
                kwargs["command"] = ""

            if "process_type" not in kwargs:
                kwargs["process_type"] = (
                    script_process_plugin_data_manager
                        .read_selected_script_process_type()
                )

            if "encoding_type" not in kwargs:
                kwargs["encoding_type"] = (
                    text_encoding_plugin_data_manager
                        .read_selected_encoding_type()
                )

            if "is_output_visible" not in kwargs:
                kwargs["is_output_visible"] = True

            if "is_output_capturable" not in kwargs:
                kwargs["is_output_capturable"] = False

            self.throw_if_invalid_instance(kwargs.get("command"), (str))
            self.throw_if_invalid_instance(kwargs.get("process_type"), (str))
            valid_script_process_types = (
                script_process_plugin_data_manager
                    .read_valid_script_process_types()
            )
            self.throw_if_not_collection_item(
                kwargs.get("process_type"), valid_script_process_types,
            )

            self.throw_if_invalid_instance(kwargs.get("encoding_type"), (str))
            self.throw_if_invalid_instance(kwargs.get("is_output_visible"), (bool))
            self.throw_if_invalid_instance(kwargs.get("is_output_capturable"), (bool))

            return kwargs

        def run_subprocess(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

            kwargs = self.write_execute_script_kwargs(kwargs)

            command = kwargs.get("command")
            is_output_visible = kwargs.get("is_output_visible")
            is_output_capturable = kwargs.get("is_output_capturable")
            process_type = kwargs.get("process_type")
            encoding_type = kwargs.get("encoding_type")

            match process_type.lower():
                case "subprocess":
                    command = (
                        _shlex().split(command)
                        if isinstance(command, str)
                        else command
                    )

                    process = _subprocess().Popen( # nosec B604
                        command,
                        encoding=encoding_type,
                        stdout=_subprocess().PIPE,
                        stderr=_subprocess().STDOUT,
                        text=True,
                        bufsize=1
                    )

                case "shell":
                    process = _subprocess().Popen( # nosec B604
                        command,
                        encoding=encoding_type,
                        stdout=_subprocess().PIPE,
                        stderr=_subprocess().STDOUT,
                        text=True,
                        bufsize=1,
                        shell=True
                    )

                case _:
                    valid_script_process_types = (
                        script_process_plugin_data_manager
                            .read_valid_script_process_types()
                    )
                    self.throw_if_not_collection_item(
                        process_type, valid_script_process_types,
                    )

            output_lines = [] if is_output_capturable else None
            output_line_count = 0

            if process.stdout is not None:
                for line in process.stdout:
                    output_line_count += 1

                    if is_output_capturable:
                        output_lines.append(line)

                    if is_output_visible:
                        print(line, end="", flush=True)

                process.stdout.close()

            return_code = process.wait()

            return {
                "output_lines": output_lines,
                "output_line_count": output_line_count,
                "return_code": return_code,
                "process": process
            }

        def execute_command(
            self,
            command,
            process_type=None,
            encoding=None,

        ):
            self.throw_if_undefined(
                command,
            )

            script_process_plugin_data_manager = (
                _ScriptProcessPluginDataManager()
                    .read_singleton()
            )

            if not process_type:
                process_type = (
                    script_process_plugin_data_manager
                        .read_script_process_type()
                )

            valid_script_process_types = (
                script_process_plugin_data_manager
                    .read_valid_script_process_types()
            )

            self.throw_if_not_collection_item(
                process_type, valid_script_process_types,
            )

            if not encoding:
                encoding = (
                    _TextEncodingPluginDataManager()
                        .read_singleton()
                        .read_selected_encoding_type()
                )

            match process_type.lower():
                case "subprocess":
                    process = _subprocess().run( # nosec B604
                        _shlex().split(command),
                        encoding=encoding,
                        text=True,
                    )

                case "shell":
                    process = _subprocess().run(  # nosec B604
                        command,
                        encoding=encoding,
                        text=True,
                        shell=True,
                    )

                case _:
                    valid_script_process_types = (
                        script_process_plugin_data_manager
                            .read_valid_script_process_types()
                    )
                    self.throw_if_not_collection_item(
                        process_type, valid_script_process_types,
                    )

            return process




    _ScriptProcessManager = __ScriptProcessManager
    _allocate = lambda: None


def ScriptProcessManager():
    if _ScriptProcessManager is None:
        _allocate()

    return _ScriptProcessManager


# ScriptProcessManager()
