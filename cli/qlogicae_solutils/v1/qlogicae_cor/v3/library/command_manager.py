__all__ = (
    "CommandManager",
)

_CommandManager = None
_ImportManager = None

_argparse = None
_CommandFunctionManager = None


def _allocate():
    global _allocate
    global _CommandManager

    from .abstract_manager import AbstractManager

    class __CommandManager(AbstractManager()):
        __slots__ = (
            "_parser",
            "_commands",
            "_command_handler",
            "_parsed_arguments",
        )

        def __init__(self):
            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):            
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _argparse
                global _CommandFunctionManager

                _ImportManager = (
                    ImportManager
                )
                _argparse = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="argparse",
                        )
                )
                _CommandFunctionManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.command_function_manager",
                            member="CommandFunctionManager",
                            is_member_callable=True,
                        )
                )

            self._parser = None
            self._commands = None
            self._command_handler = None
            self._parsed_arguments = None

            return True

        @AbstractManager().apply_method_decorator()
        def setup(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            parser_options = (
                kwargs.get(
                    "parser_options",
                    {}
                ) or {}
            )
            if not isinstance(parser_options, (dict)):
                raise TypeError("")

            is_parser_enabled = (
                kwargs.get(
                    "is_parser_enabled",
                )
            )
            if not isinstance(is_parser_enabled, (bool)):
                raise TypeError("")

            command_function_manager = (
                _CommandFunctionManager()
                    .read_singleton()
            )

            result = True
            result = (
                command_function_manager
                    .setup_functions() and result
            )
            if is_parser_enabled:
                result = (
                    self.setup_parser(
                        parser_options
                    ) and result
                )

            return result

        @AbstractManager().apply_method_decorator()
        def run(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            is_parser_enabled = (
                kwargs.get(
                    "is_parser_enabled",
                )
            )
            if not isinstance(is_parser_enabled, (bool)):
                raise TypeError("")

            if not is_parser_enabled:
                return True

            result = True
            result = (
                self.setup_parsed_arguments() and result
            )
            result = (
                self.setup_command_handler() and result
            )
            result = (
                self.run_command_handler() and result
            )

            return (
                result
            )

        @AbstractManager().apply_method_decorator()
        def setup_parser(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            parser_args = kwargs.get("args") or ()
            parser_kwargs = kwargs.get("kwargs") or {}

            self._parser = _argparse().ArgumentParser(
                *parser_args,
                **parser_kwargs,
            )

            commands = kwargs.get("commands") or ()

            if not commands:
                return True

            subparser_configuration = kwargs.get("subparsers") or {}

            subparsers = self._parser.add_subparsers(
                *(subparser_configuration.get("args") or ()),
                **(subparser_configuration.get("kwargs") or {}),
            )

            stack = [
                (subparsers, command, "")
                for command in reversed(commands)
            ]

            while stack:
                parent_subparsers, command, prefix = stack.pop()

                if not command:
                    continue

                name = command["name"]

                combination = (
                    f"{prefix}-{name}"
                    if prefix
                    else name
                )

                command_parser = parent_subparsers.add_parser(
                    name,
                    *(command.get("args") or ()),
                    **(command.get("kwargs") or {}),
                )

                command_handler = command.get("command_handler")

                if callable(command_handler):
                    command_parser.set_defaults(
                        command_handler=command_handler,
                    )

                arguments = command.get("arguments") or ()

                for argument in arguments:
                    command_parser.add_argument(
                        *(argument.get("args") or ()),
                        **(argument.get("kwargs") or {}),
                    )

                subcommands = command.get("subcommands") or ()

                if subcommands:
                    subparser_configuration = (
                        command.get("subparsers") or {}
                    )

                    nested_subparsers = command_parser.add_subparsers(
                        *(subparser_configuration.get("args") or ()),
                        metavar=command.get("metavar") or "",
                        **(subparser_configuration.get("kwargs") or {}),
                    )

                    stack.extend(
                        (nested_subparsers, subcommand, combination)
                        for subcommand in reversed(subcommands)
                    )

            return True

        @AbstractManager().apply_method_decorator()
        def setup_parsed_arguments(self):
            arguments = self._parser.parse_args()

            self._parsed_arguments = (
                arguments
            )

            return True

        @AbstractManager().apply_method_decorator()
        def setup_command_handler(self):
            self._command_handler = getattr(
                self._parsed_arguments,
                "command_handler",
                None,
            )

            return True

        @AbstractManager().apply_method_decorator()
        def run_command_handler(self):
            result = True

            if self._command_handler is not None:
                result = self._command_handler(
                    self._parsed_arguments
                ) and result

            else:
                self._parser.print_help()

            return result

        @AbstractManager().apply_method_decorator()
        def convert_boolean_to_exit_code(self, value):
            return (
                0
                if value
                else -1
            )

        @AbstractManager().apply_method_decorator()
        def convert_exit_code_to_boolean(self, value):
            return (
                True
                if value == 0
                else False
            )


    _CommandManager = __CommandManager
    _allocate = lambda: None


def CommandManager():
    if _CommandManager is None:
        _allocate()

    return _CommandManager


# CommandManager()
