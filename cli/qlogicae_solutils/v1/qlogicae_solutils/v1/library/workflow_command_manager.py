__all__ = (
    "WorkflowCommandManager",
)

_ExternalDependencyManager = None
_WorkflowCommandManager = None

_KwargsManager = None
_WorkflowManager = None
_WorkflowDataManager = None


def _allocate():
    global _allocate
    global _WorkflowCommandManager

    from qlogicae_cor.v3.library.abstract_manager import (
        AbstractManager
    )
    from qlogicae_cor.v3.library.method_wrapper_manager import (
        MethodWrapperManager
    )

    class __WorkflowCommandManager(AbstractManager()):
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

                global _KwargsManager
                global _WorkflowManager
                global _WorkflowDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _WorkflowManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.workflow_manager",
                            member="WorkflowManager",
                            is_member_callable=True,
                        )
                )
                _WorkflowDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.workflow_data_manager",
                            member="WorkflowDataManager",
                            is_member_callable=True,
                        )
                )
                _KwargsManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.kwargs_manager",
                            member="KwargsManager",
                            is_member_callable=True,
                        )
                )

            return True

        @MethodWrapperManager().standard_method_wrapper
        def run_workflow_show_selections_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            workflow_data_manager = (
                _WorkflowDataManager()
                    .read_singleton()
            )

            selections = (
                workflow_data_manager
                    .read_selection()
            )
            if not selections:
                return True
                
            for selection in selections:
                if not selection:
                    continue

                print(selection)

            return True

        @MethodWrapperManager().standard_method_wrapper
        def run_workflow_run_selections_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        { "targets": tuple() },
                    )
            )

            workflow_manager = (
                _WorkflowManager()
                    .read_singleton()
            )

            result = True
            result = (
                workflow_manager.run_workflow_selections(
                    kwargs
                )
            )

            return result


    _WorkflowCommandManager = __WorkflowCommandManager
    _allocate = lambda: None


def WorkflowCommandManager():
    if _WorkflowCommandManager is None:
        _allocate()

    return _WorkflowCommandManager
