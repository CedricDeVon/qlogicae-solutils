__all__ = (
    "ConsoleTreeDisplayPluginManager",
)

_ConsoleTreeDisplayPluginManager = None
_ImportManager = None

_ConsoleTreeDisplayPluginDataManager = None


def _allocate():
    global _allocate
    global _ConsoleTreeDisplayPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __ConsoleTreeDisplayPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager
            global _ConsoleTreeDisplayPluginDataManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )
                _ConsoleTreeDisplayPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_tree_display_plugin_data_manager",
                            member="ConsoleTreeDisplayPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _ConsoleTreeDisplayPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_ansi",
                    "qlogicae_cor_v3_console_theme",
                },
            })

            return True


    _ConsoleTreeDisplayPluginManager = __ConsoleTreeDisplayPluginManager
    _allocate = lambda: None


def ConsoleTreeDisplayPluginManager():
    if _ConsoleTreeDisplayPluginManager is None:
        _allocate()

    return _ConsoleTreeDisplayPluginManager
