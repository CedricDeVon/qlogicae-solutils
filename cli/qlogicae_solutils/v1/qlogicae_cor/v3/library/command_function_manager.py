__all__ = (
    "CommandFunctionManager",
)

_CommandFunctionManager = None
_ImportManager = None

_CommandPluginDataManager = None


def _allocate():
    global _allocate
    global _CommandFunctionManager

    from .abstract_manager import AbstractManager

    class __CommandFunctionManager(AbstractManager()):
        def __init__(self):
            self.construct()

        def construct(self):
            global _ImportManager
            global _CommandPluginDataManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager()
                )
                _CommandPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.command_plugin_data_manager",
                            member="CommandPluginDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        def is_function_found(self, target):
            if not isinstance(target, (str)) or not target:
                raise TypeError("")

            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            collection = (
                command_plugin_data_manager
                    .read_one_data(
                        ("functions",)
                    )
            )

            return (
                target in collection
            )

        def read_all_functions(self):
            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            return (
                command_plugin_data_manager
                    .read_one_data(
                        ("functions",)
                    )
            )

        def read_one_function(self, target):
            if not isinstance(target, (str)) or not target:
                raise TypeError("")

            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            command = (
                command_plugin_data_manager
                    .read_one_data(
                        ("functions", target,)
                    )
            )
            if not callable(command):
                raise TypeError("")

            return command

        def write_one_function(self, target, callable):
            if not isinstance(target, (str)) or not target:
                raise TypeError("")

            if not callable(callable) or not callable:
                raise TypeError("")

            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            command_plugin_data_manager.write_one_data(
                ("functions", target),
                target
            )

            return True

        def remove_one_function(self, target):
            if not isinstance(target, (str)) or not target:
                raise TypeError("")

            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            command_plugin_data_manager.remove_one_data(
                ("functions", target),
            )

            return True

        def run_one_function(self, target, *args, **kwargs):
            if not isinstance(target, (str)) or not target:
                raise TypeError("")

            if not isinstance(args, (tuple, list)):
                raise TypeError("")

            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            command = (
                command_plugin_data_manager
                    .read_one_data(
                        ("functions", target,)
                    )
            )
            if not callable(command):
                raise TypeError("")

            result = True
            result = (
                command(
                    *args,
                    **kwargs,
                ) and result
            )

            return result

        def setup_functions(self):
            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )
            commands = (
                command_plugin_data_manager.read_one_data(
                    ("parser_options", "commands",)
                )
            )

            result = {}
            stack = [
                (command, "")
                for command in reversed(commands)
            ]

            while stack:
                command, prefix = stack.pop()

                if not command:
                    continue

                name = command["name"]

                combination = (
                    f"{prefix}-{name}"
                    if prefix
                    else name
                )

                command_handler = command.get("command_handler")

                if callable(command_handler):
                    result[combination] = command_handler

                subcommands = command.get("subcommands") or ()

                if subcommands:
                    stack.extend(
                        (subcommand, combination)
                        for subcommand in reversed(subcommands)
                    )

            command_plugin_data_manager.write_one_data(
                ("functions", ),
                result
            )

            return True


    _CommandFunctionManager = __CommandFunctionManager
    _allocate = lambda: None


def CommandFunctionManager():
    if _CommandFunctionManager is None:
        _allocate()

    return _CommandFunctionManager
