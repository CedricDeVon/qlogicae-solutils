__all__ = (
    "DebugPluginManager",
)

_DebugPluginManager = None

_DebugDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _DebugPluginManager

    from .base_plugin_manager import BasePluginManager

    class __DebugPluginManager(BasePluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager
            global _DebugDataManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _DebugDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.debug_data_manager",
                            member="DebugDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _DebugDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_file_log"
                },
                "required_plugins_before_on_run": {
                    "qlogicae_cor_v3_file_log"
                },
            })

            return True


    _DebugPluginManager = __DebugPluginManager
    _allocate = lambda: None


def DebugPluginManager():
    if _DebugPluginManager is None:
        _allocate()

    return _DebugPluginManager
