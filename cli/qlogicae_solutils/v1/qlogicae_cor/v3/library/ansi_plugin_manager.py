__all__ = (
    "AnsiPluginManager",
)

_AnsiPluginManager = None
_ExternalDependencyManager = None

_AnsiPluginDataManager = None


def _allocate():
    global _allocate
    global _AnsiPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __AnsiPluginManager(AbstractPluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ExternalDependencyManager
            global _AnsiPluginDataManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager
                )
                _AnsiPluginDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.ansi_plugin_data_manager",
                            member="AnsiPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _AnsiPluginDataManager,
            })

            return True


    _AnsiPluginManager = __AnsiPluginManager
    _allocate = lambda: None


def AnsiPluginManager():
    if _AnsiPluginManager is None:
        _allocate()

    return _AnsiPluginManager
