__all__ = (
    "AboutCommandPluginManager",
)

_AboutCommandPluginManager = None

_AboutCommandDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _AboutCommandPluginManager

    from qlogicae_cor.v3.library.base_plugin_manager import (
        BasePluginManager
    )
    from qlogicae_cor.v3.library.method_wrapper_manager import (
        MethodWrapperManager
    )

    class __AboutCommandPluginManager(BasePluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()        

        @MethodWrapperManager().standard_method_wrapper
        def construct(self):
            global _ExternalDependencyManager   

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )
                global _AboutCommandDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _AboutCommandDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.about_command_data_manager",
                            member="AboutCommandDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _AboutCommandDataManager
            })        

            return True


    _AboutCommandPluginManager = __AboutCommandPluginManager
    _allocate = lambda: None


def AboutCommandPluginManager():
    if _AboutCommandPluginManager is None:
        _allocate()

    return _AboutCommandPluginManager
