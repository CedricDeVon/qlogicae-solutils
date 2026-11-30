__all__ = (
    "FooterCommandPluginManager",
)

_FooterCommandPluginManager = None

_FooterCommandDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _FooterCommandPluginManager

    from qlogicae_cor.v3.library.base_plugin_manager import (
        BasePluginManager
    )

    class __FooterCommandPluginManager(BasePluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()        

        def construct(self):
            global _ExternalDependencyManager   

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )
                global _FooterCommandDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _FooterCommandDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.footer_command_data_manager",
                            member="FooterCommandDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _FooterCommandDataManager
            })        

            return True


    _FooterCommandPluginManager = __FooterCommandPluginManager
    _allocate = lambda: None


def FooterCommandPluginManager():
    if _FooterCommandPluginManager is None:
        _allocate()

    return _FooterCommandPluginManager
