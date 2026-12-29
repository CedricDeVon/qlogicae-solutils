__all__ = (
    "ConsoleClearDisplayPluginManager",
)

_ConsoleClearDisplayPluginManager = None
_ImportManager = None

_ConsoleClearDisplayPluginDataManager = None


def _allocate():
    global _allocate
    global _ConsoleClearDisplayPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __ConsoleClearDisplayPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager
            global _ConsoleClearDisplayPluginDataManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )
                _ConsoleClearDisplayPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_clear_display_plugin_data_manager",
                            member="ConsoleClearDisplayPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _ConsoleClearDisplayPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_ansi",
                },
            })

            return True


    _ConsoleClearDisplayPluginManager = __ConsoleClearDisplayPluginManager
    _allocate = lambda: None


def ConsoleClearDisplayPluginManager():
    if _ConsoleClearDisplayPluginManager is None:
        _allocate()

    return _ConsoleClearDisplayPluginManager
