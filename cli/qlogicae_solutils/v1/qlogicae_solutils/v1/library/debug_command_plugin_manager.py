__all__ = (
    "DebugCommandPluginManager",
)

_DebugCommandPluginManager = None

_DebugCommandDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _DebugCommandPluginManager

    from qlogicae_cor.v3.library.base_plugin_manager import (
        BasePluginManager
    )

    class __DebugCommandPluginManager(BasePluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()        

        def construct(self):
            global _ExternalDependencyManager   

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )
                global _DebugCommandDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _DebugCommandDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.debug_command_data_manager",
                            member="DebugCommandDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _DebugCommandDataManager
            })        

            return True


    _DebugCommandPluginManager = __DebugCommandPluginManager
    _allocate = lambda: None


def DebugCommandPluginManager():
    if _DebugCommandPluginManager is None:
        _allocate()

    return _DebugCommandPluginManager
