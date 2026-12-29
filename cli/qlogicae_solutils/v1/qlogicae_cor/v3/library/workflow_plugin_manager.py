__all__ = (
    "WorkflowPluginManager",
)

_WorkflowPluginManager = None
_ImportManager = None

_WorkflowManager = None
_WorkflowPluginDataManager = None


def _allocate():
    global _allocate
    global _WorkflowPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __WorkflowPluginManager(AbstractPluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _WorkflowManager
                global _WorkflowPluginDataManager

                _ImportManager = (
                    ImportManager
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
                _WorkflowManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.workflow_manager",
                            member="WorkflowManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _WorkflowPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_text_encoding",
                    "qlogicae_cor_v3_macros",
                    "qlogicae_cor_v3_filesystem_navigation",
                    "qlogicae_cor_v3_script_process",
                    "qlogicae_cor_v3_command",
                    "qlogicae_cor_v3_console_log_display",
                },
            })

            return True

        @AbstractPluginManager().apply_method_decorator()
        def run_workflows(self, targets):
            workflow_manager = (
                _WorkflowManager()
                    .read_singleton()
            )

            result = True
            result = (
                workflow_manager.run_workflows({
                    "targets": targets,
                }) and result
            )

            return result


    _WorkflowPluginManager = __WorkflowPluginManager
    _allocate = lambda: None


def WorkflowPluginManager():
    if _WorkflowPluginManager is None:
        _allocate()

    return _WorkflowPluginManager



