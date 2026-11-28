__all__ = (
    "DotenvDataManager",
)

_DotenvDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _DotenvDataManager

    from .base_data_manager import (
        BaseDataManager
    )

    class __DotenvDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "dotenv"
            })

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "target_filesystem_paths": [".env"],
                        "is_override_enabled": True,
                        "environment_variables": {}                    
                    }
                })
            )

        def read_target_filesystem_paths(self):
            return (
                self.read_one_data(
                    ("target_filesystem_paths",),
                ) or []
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
                    value
                )
            )

        def read_is_override_enabled(self):
            return (
                self.read_one_data(
                    ("is_override_enabled",),
                ) or True
            )


    _DotenvDataManager = __DotenvDataManager
    _allocate = lambda: None


def DotenvDataManager():
    if _DotenvDataManager is None:
        _allocate()

    return _DotenvDataManager
