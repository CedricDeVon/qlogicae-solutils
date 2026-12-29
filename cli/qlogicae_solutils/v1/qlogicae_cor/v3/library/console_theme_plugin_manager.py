__all__ = (
    "ConsoleThemePluginManager",
)

_ConsoleThemePluginManager = None
_ImportManager = None

_ConsoleThemePluginDataManager = None


def _allocate():
    global _allocate
    global _ConsoleThemePluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __ConsoleThemePluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager
            global _ConsoleThemePluginDataManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )
                _ConsoleThemePluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_theme_plugin_data_manager",
                            member="ConsoleThemePluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _ConsoleThemePluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_ansi",
                },
            })

            return True


    _ConsoleThemePluginManager = __ConsoleThemePluginManager
    _allocate = lambda: None


def ConsoleThemePluginManager():
    if _ConsoleThemePluginManager is None:
        _allocate()

    return _ConsoleThemePluginManager


