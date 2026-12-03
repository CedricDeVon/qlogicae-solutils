__all__ = (
    "DotenvPluginDataManager",
)

_DotenvPluginDataManager = None


def _allocate():
    global _allocate
    global _DotenvPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __DotenvPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "dotenv"
            })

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

        def read_environment_variables(self):
            return (
                self.read_one_data(
                    ("environment_variables",),
                ) or {}
            )

        def read_environment_variable(self, variable_name):
            return (
                self.read_one_data(
                    ("environment_variables", variable_name),
                ) or None
            )

        def write_environment_variables(self, value):
            return (
                self.write_one_data(
                    ("environment_variables",),
                    value,
                )
            )

        def write_environment_variable(self, key, value):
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
