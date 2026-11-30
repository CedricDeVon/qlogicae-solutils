__all__ = (
    "WorkflowCommandPluginManager",
)

_WorkflowCommandPluginManager = None

_WorkflowCommandDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _WorkflowCommandPluginManager

    from qlogicae_cor.v3.library.base_plugin_manager import (
        BasePluginManager
    )
    from qlogicae_cor.v3.library.method_wrapper_manager import (
        MethodWrapperManager
    )

    class __WorkflowCommandPluginManager(BasePluginManager()):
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
                global _WorkflowCommandDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _WorkflowCommandDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.workflow_command_data_manager",
                            member="WorkflowCommandDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _WorkflowCommandDataManager
            })        

            return True


    _WorkflowCommandPluginManager = __WorkflowCommandPluginManager
    _allocate = lambda: None


def WorkflowCommandPluginManager():
    if _WorkflowCommandPluginManager is None:
        _allocate()

    return _WorkflowCommandPluginManager
