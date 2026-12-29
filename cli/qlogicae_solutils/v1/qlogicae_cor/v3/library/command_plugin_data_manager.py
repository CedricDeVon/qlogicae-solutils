__all__ = (
    "CommandPluginDataManager",
)

_CommandPluginDataManager = None


def _allocate():
    global _allocate
    global _CommandPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __CommandPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "command"
            })
        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "is_parser_enabled": False,
                        "parser_options": {
                            "args": (),
                            "kwargs": {
                                "prog": "name",
                                "description": "description",
                                "add_help": True,
                                "allow_abbrev": True,
                            },
                            "commands": [],
                            "subparsers": {
                                "args": (),
                                "kwargs": {
                                    "dest": "command",
                                    "required": True,
                                    "title": "commands",
                                    "description": None,
                                    "metavar": "",
                                },
                            },
                        },
                        "functions": {},
                    }
                })
            )
        @AbstractPluginDataManager().apply_method_decorator()
        def read_functions(self):
            value =  (
                self.read_one_data(
                    ("functions",)
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value
        @AbstractPluginDataManager().apply_method_decorator()
        def read_parser_options(self):
            value =  (
                self.read_one_data(
                    ("parser_options",)
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value
        @AbstractPluginDataManager().apply_method_decorator()
        def write_functions(self, value):
            self.throw_if_invalid_instance(value, (dict))

            return (
                self.write_one_data(
                    ("functions",),
                    value
                )
            )
        @AbstractPluginDataManager().apply_method_decorator()
        def write_parser_options(self, value):
            self.throw_if_invalid_instance(value, (dict))

            return (
                self.write_one_data(
                    ("parser_options",),
                    value
                )
            )


    _CommandPluginDataManager = __CommandPluginDataManager
    _allocate = lambda: None


def CommandPluginDataManager():
    if _CommandPluginDataManager is None:
        _allocate()

    return _CommandPluginDataManager


