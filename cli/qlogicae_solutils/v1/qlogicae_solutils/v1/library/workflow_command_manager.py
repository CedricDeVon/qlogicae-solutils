__all__ = (
    "WorkflowCommandManager",
)

_ImportManager = None
_WorkflowCommandManager = None

_KwargsManager = None
_WorkflowManager = None
_WorkflowPluginDataManager = None


def _allocate():
    global _allocate
    global _WorkflowCommandManager

    from qlogicae_cor.v3.library.abstract_manager import AbstractManager
    from qlogicae_cor.v3.library.decorator_manager import DecoratorManager

    class __WorkflowCommandManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from qlogicae_cor.v3.library.import_manager import (
                    ImportManager,
                )

                global _KwargsManager
                global _WorkflowManager
                global _WorkflowPluginDataManager

                _ImportManager = (
                    ImportManager()
                )
                _WorkflowManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.workflow_manager",
                            member="WorkflowManager",
                            is_member_callable=True,
                        )
                )
                _WorkflowPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.workflow_plugin_data_manager",
                            member="WorkflowPluginDataManager",
                            is_member_callable=True,
                        )
                )
                _KwargsManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.kwargs_manager",
                            member="KwargsManager",
                            is_member_callable=True,
                        )
                )

            return True

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_workflow_show_selections_command(self, arguments):
            self.throw_if_invalid_instance(arguments, (dict, object))
            self.throw_if_undefined(arguments)

            workflow_plugin_data_manager = (
                _WorkflowPluginDataManager()
                    .read_singleton()
            )

            selections = (
                workflow_plugin_data_manager
                    .read_selection()
            )
            if not selections:
                return True

            for selection in selections:
                if not selection:
                    continue

                print(selection)

            return True

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_workflow_run_selections_command(self, arguments):
            self.throw_if_invalid_instance(arguments, (dict, object))
            self.throw_if_undefined(arguments)

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        { "targets": tuple(), "macros": tuple() },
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
                ) and result
            )

            return result


    _WorkflowCommandManager = __WorkflowCommandManager
    _allocate = lambda: None


def WorkflowCommandManager():
    if _WorkflowCommandManager is None:
        _allocate()

    return _WorkflowCommandManager
