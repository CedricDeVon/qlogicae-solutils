__all__ = (
    "ConsoleLogDisplayPluginManager",
)

_ConsoleLogDisplayPluginManager = None
_ImportManager = None

_ConsoleLogDisplayPluginDataManager = None


def _allocate():
    global _allocate
    global _ConsoleLogDisplayPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __ConsoleLogDisplayPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager
            global _ConsoleLogDisplayPluginDataManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )
                _ConsoleLogDisplayPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_log_display_plugin_data_manager",
                            member="ConsoleLogDisplayPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _ConsoleLogDisplayPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_ansi",
                    "qlogicae_cor_v3_timestamp",
                    "qlogicae_cor_v3_console_theme",
                },
            })

            return True


    _ConsoleLogDisplayPluginManager = __ConsoleLogDisplayPluginManager
    _allocate = lambda: None


def ConsoleLogDisplayPluginManager():
    if _ConsoleLogDisplayPluginManager is None:
        _allocate()

    return _ConsoleLogDisplayPluginManager
