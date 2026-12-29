__all__ = (
    "MacrosPluginManager",
)

_MacrosPluginManager = None
_ImportManager = None

_MacrosPluginDataManager = None


def _allocate():
    global _allocate
    global _MacrosPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __MacrosPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _MacrosPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _MacrosPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.macros_plugin_data_manager",
                            member="MacrosPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _MacrosPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_text_encoding"
                },
            })

            return True


    _MacrosPluginManager = __MacrosPluginManager
    _allocate = lambda: None


def MacrosPluginManager():
    if _MacrosPluginManager is None:
        _allocate()

    return _MacrosPluginManager



