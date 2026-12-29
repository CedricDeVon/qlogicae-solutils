__all__ = (
    "HardwarePluginManager",
)

_HardwarePluginManager = None

_HardwarePluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _HardwarePluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __HardwarePluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _HardwarePluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _HardwarePluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.hardware_plugin_data_manager",
                            member="HardwarePluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _HardwarePluginDataManager
            })

            return True


    _HardwarePluginManager = __HardwarePluginManager
    _allocate = lambda: None


def HardwarePluginManager():
    if _HardwarePluginManager is None:
        _allocate()

    return _HardwarePluginManager




