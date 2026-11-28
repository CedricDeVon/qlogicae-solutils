__all__ = (
    "DotenvPluginManager",
)

_DotenvPluginManager = None

_DotenvManager = None
_DotenvDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _DotenvPluginManager

    from .base_plugin_manager import BasePluginManager

    class __DotenvPluginManager(BasePluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()        

        def construct(self):
            global _ExternalDependencyManager   
            global _DotenvDataManager
            global _DotenvManager

            if not _ExternalDependencyManager:                
                from .external_dependency_manager import ExternalDependencyManager    

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _DotenvDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.dotenv_data_manager",
                            member="DotenvDataManager",
                            is_member_callable=True,
                        )
                )
                _DotenvManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.dotenv_manager",
                            member="DotenvManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _DotenvDataManager
            })        

            return True

        def on_setup_plugin(self):
            dotenv_data_manager = (
                _DotenvDataManager()
                    .read_singleton()
            )
            dotenv_manager = (
                _DotenvManager()
                    .read_singleton()
            )

            result = True
            result = (
                dotenv_manager
                    .setup() and result
            )

            return result


    _DotenvPluginManager = __DotenvPluginManager
    _allocate = lambda: None


def DotenvPluginManager():
    if _DotenvPluginManager is None:
        _allocate()

    return _DotenvPluginManager

