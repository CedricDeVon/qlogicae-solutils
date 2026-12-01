__all__ = (
    "ConsoleDisplayPluginManager",
)

_ConsoleDisplayPluginManager = None
_ExternalDependencyManager = None

_ConsoleDisplayDataManager = None


def _allocate():
    global _allocate
    global _ConsoleDisplayPluginManager

    from .base_plugin_manager import BasePluginManager

    class __ConsoleDisplayPluginManager(BasePluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager
            global _ConsoleDisplayDataManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _CommandManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _ConsoleDisplayDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_display_data_manager",
                            member="ConsoleDisplayDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _ConsoleDisplayDataManager
            })

            return True


    _ConsoleDisplayPluginManager = __ConsoleDisplayPluginManager
    _allocate = lambda: None


def ConsoleDisplayPluginManager():
    if _ConsoleDisplayPluginManager is None:
        _allocate()

    return _ConsoleDisplayPluginManager

