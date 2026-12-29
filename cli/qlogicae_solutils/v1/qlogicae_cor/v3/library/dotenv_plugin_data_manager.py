__all__ = (
    "DotenvPluginDataManager",
)

_DotenvPluginDataManager = None


def _allocate():
    global _allocate
    global _DotenvPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __DotenvPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "dotenv"
            })

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "options": {
                            "target_filesystem_paths": [".env"],
                            "is_override_enabled": True,
                        },
                        "environment_variables": {}
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_environment_variables(self):
            value = (
                self.read_one_data(
                    ("environment_variables",),
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_environment_variable(self, variable_name):
            self.throw_if_invalid_instance(variable_name, (str))

            value = (
                self.read_one_data(
                    ("environment_variables", variable_name),
                ) or None
            )
            self.throw_if_invalid_instance(value, (str))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_environment_variables(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("environment_variables",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_environment_variable(self, key, value):
            self.throw_if_invalid_instance(key, (str))
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("environment_variables", key,),
                    value,
                )
            )


    _DotenvPluginDataManager = __DotenvPluginDataManager
    _allocate = lambda: None


def DotenvPluginDataManager():
    if _DotenvPluginDataManager is None:
        _allocate()

    return _DotenvPluginDataManager
