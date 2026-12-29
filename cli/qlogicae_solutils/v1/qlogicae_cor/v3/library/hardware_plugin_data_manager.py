__all__ = (
    "HardwarePluginDataManager",
)

_HardwarePluginDataManager = None
_ImportManager = None

_platform = None


def _allocate():
    global _allocate
    global _HardwarePluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __HardwarePluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "hardware"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _platform

                _ImportManager = (
                    ImportManager
                )
                _platform = (
                    _ImportManager().read_singleton().import_module(
                        path="platform",
                    )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "options": {
                            "operating_system_type": (
                                _platform().system()
                            ),
                            "instruction_architecture_type": (
                                _platform().machine()
                            ),
                        }
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_platform(self):
            operating_system_type = (
                self.read_operating_system_type()
            )
            instruction_architecture_type = (
                self.read_instruction_architecture_type()
            )

            return (
                f"{operating_system_type}_{instruction_architecture_type}"
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_operating_system_type(self):
            value = (
                self.read_one_data(
                    ("options", "operating_system_type",),
                ) or _platform().system()
            )
            self.throw_if_invalid_instance(value, (str))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_instruction_architecture_type(self):
            value = (
                self.read_one_data(
                    ("options", "instruction_architecture_type",),
                ) or _platform().machine()
            )
            self.throw_if_invalid_instance(value, (str))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_operating_system_type(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("options", "operating_system_type",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_instruction_architecture_type(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("options", "instruction_architecture_type",),
                    value
                )
            )


    _HardwarePluginDataManager = __HardwarePluginDataManager
    _allocate = lambda: None


def HardwarePluginDataManager():
    if _HardwarePluginDataManager is None:
        _allocate()

    return _HardwarePluginDataManager
