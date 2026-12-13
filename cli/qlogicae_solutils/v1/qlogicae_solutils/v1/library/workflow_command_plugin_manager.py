__all__ = (
    "WorkflowCommandPluginManager",
)

_WorkflowCommandPluginManager = None

_WorkflowCommandPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _WorkflowCommandPluginManager

    from qlogicae_cor.v3.library.abstract_plugin_manager import AbstractPluginManager

    class __WorkflowCommandPluginManager(AbstractPluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from qlogicae_cor.v3.library.import_manager import (
                    ImportManager,
                )
                global _WorkflowCommandPluginDataManager

                _ImportManager = (
                    ImportManager()
                )
                _WorkflowCommandPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_solutils.v1.library.workflow_command_plugin_data_manager",
                            member="WorkflowCommandPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _WorkflowCommandPluginDataManager
            })

            return True


    _WorkflowCommandPluginManager = __WorkflowCommandPluginManager
    _allocate = lambda: None


def WorkflowCommandPluginManager():
    if _WorkflowCommandPluginManager is None:
        _allocate()

    return _WorkflowCommandPluginManager



