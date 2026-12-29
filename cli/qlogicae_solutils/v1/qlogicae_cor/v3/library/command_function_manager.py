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
        __slots__ = ()
        
        def __init__(self):
            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager
            global _CommandPluginDataManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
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

        @AbstractManager().apply_method_decorator()
        def is_function_found(self, target):            
            self.throw_if_invalid_instance(target, (str))
            self.throw_if_undefined(target)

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

        @AbstractManager().apply_method_decorator()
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

        @AbstractManager().apply_method_decorator()
        def read_one_function(self, target):
            self.throw_if_invalid_instance(target, (str))
            self.throw_if_undefined(target)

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
            self.throw_if_invalid_callable(command)

            return command

        @AbstractManager().apply_method_decorator()
        def write_one_function(self, target, callback):
            self.throw_if_invalid_instance(target, (str))
            self.throw_if_undefined(target)
            self.throw_if_invalid_callable(callback)

            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            command_plugin_data_manager.write_one_data(
                ("functions", target),
                target
            )

            return True

        @AbstractManager().apply_method_decorator()
        def remove_one_function(self, target):
            self.throw_if_invalid_instance(target, (str))
            self.throw_if_undefined(target)

            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            command_plugin_data_manager.remove_one_data(
                ("functions", target),
            )

            return True

        @AbstractManager().apply_method_decorator()
        def run_one_function(self, target, *args, **kwargs):
            self.throw_if_invalid_instance(target, (str))
            self.throw_if_undefined(target)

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
            self.throw_if_invalid_callable(command)

            result = True
            result = (
                command(
                    *args,
                    **kwargs,
                ) and result
            )

            return result

        @AbstractManager().apply_method_decorator()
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
