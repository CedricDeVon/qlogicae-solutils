__all__ = (
    "ConsoleDisplayPluginManager",
)

_ConsoleDisplayPluginManager = None
_ExternalDependencyManager = None

_ConsoleLogManager = None
_ConsoleDisplayPluginDataManager = None


def _allocate():
    global _allocate
    global _ConsoleDisplayPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __ConsoleDisplayPluginManager(AbstractPluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ExternalDependencyManager
            global _ConsoleDisplayPluginDataManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _ConsoleLogManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager
                )
                _ConsoleLogManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_log_manager",
                            member="ConsoleLogManager",
                            is_member_callable=True,
                        )
                )
                _ConsoleDisplayPluginDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_display_plugin_data_manager",
                            member="ConsoleDisplayPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _ConsoleDisplayPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_timestamp",
                    "qlogicae_cor_v3_text_encoding",
                },
            })

            return True


    _ConsoleDisplayPluginManager = __ConsoleDisplayPluginManager
    _allocate = lambda: None


def ConsoleDisplayPluginManager():
    if _ConsoleDisplayPluginManager is None:
        _allocate()

    return _ConsoleDisplayPluginManager
