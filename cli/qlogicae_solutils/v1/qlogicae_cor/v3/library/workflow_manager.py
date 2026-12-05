__all__ = (
    "WorkflowManager",
)

_WorkflowManager = None
_ImportManager = None

_MacrosManager = None
_KwargsManager = None
_MacrosPluginDataManager = None
_CommandPluginDataManager = None
_HardwarePluginDataManager = None
_WorkflowPluginDataManager = None
_ScriptProcessManager = None
_ScriptProcessDelayManager = None
_FilesystemNavigationManager = None

def _allocate():
    global _allocate
    global _WorkflowManager

    from .abstract_manager import AbstractManager

    class __WorkflowManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _MacrosManager
                global _KwargsManager
                global _MacrosPluginDataManager
                global _CommandPluginDataManager
                global _HardwarePluginDataManager
                global _WorkflowPluginDataManager
                global _ScriptProcessManager
                global _ScriptProcessDelayManager
                global _FilesystemNavigationManager

                _ImportManager = (
                    ImportManager()
                )
                _MacrosManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.macros_manager",
                            member="MacrosManager",
                            is_member_callable=True,
                        )
                )
                _MacrosPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.macros_plugin_data_manager",
                            member="MacrosPluginDataManager",
                            is_member_callable=True,
                        )
                )
                _HardwarePluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.hardware_plugin_data_manager",
                            member="HardwarePluginDataManager",
                            is_member_callable=True,
                        )
                )
                _ScriptProcessManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.script_process_manager",
                            member="ScriptProcessManager",
                            is_member_callable=True,
                        )
                )
                _ScriptProcessDelayManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.script_process_delay_manager",
                            member="ScriptProcessDelayManager",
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
                _CommandPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.command_plugin_data_manager",
                            member="CommandPluginDataManager",
                            is_member_callable=True,
                        )
                )
                _FilesystemNavigationManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_navigation_manager",
                            member="FilesystemNavigationManager",
                            is_member_callable=True,
                        )
                )

            return True

        def run_workflow_selections(self, kwargs):        
            self.throw_if_invalid_instance(kwargs, (dict))

            workflow_selections = (
                kwargs.get(
                    "targets",
                    ()
                ) or ()
            )
            
            workflow_macros = (
                kwargs.get(
                    "macros",
                    ()
                ) or ()
            )

            if not workflow_selections:
                return True

            workflow_plugin_data_manager = (
                _WorkflowPluginDataManager()
                    .read_singleton()
            )

            root_data = (
                kwargs.get(
                    "raw_data",
                    {}
                ) or {}
            )
            if not root_data:
                root_data = (
                    workflow_plugin_data_manager
                        .read_all_data()
                )

            root_data_workflow_selection = (
                workflow_plugin_data_manager
                    .read_property(
                        root_data,
                        "selection"
                    )
            )
            if not root_data_workflow_selection:
                return True

            macros_manager = (
                _MacrosManager()
                    .read_singleton()
            )

            if workflow_macros:
                macros_manager.resolve_values(
                    workflow_macros
                )

            root_data_workflow_macros = (
                workflow_plugin_data_manager
                    .read_property(
                        root_data,
                        "macros"
                    )
            )
            if root_data_workflow_macros:
                macros_manager.resolve_values(
                    root_data_workflow_macros
                )

            macros_plugin_data_manager = (
                _MacrosPluginDataManager()
                    .read_singleton()
            )

            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            filesystem_navigation_manager = (
                _FilesystemNavigationManager()
                    .read_singleton()
            )

            functions = (
                command_plugin_data_manager
                    .read_functions()
            )            

            def run_workflow_selection(workflow_selection_target):
                self.throw_if_invalid_instance(
                    workflow_selection_target,
                    (str)
                )
                self.throw_if_undefined(
                    workflow_selection_target,
                )
                self.throw_if_not_collection_item(
                    workflow_selection_target,
                    root_data_workflow_selection
                )

                workflow_selection = (
                    root_data_workflow_selection.get(
                        workflow_selection_target,
                        {}
                    ) or {}
                )
                if not workflow_selection:
                    return True

                workflow_selection_is_enabled = (
                    workflow_plugin_data_manager
                        .read_property(
                            workflow_selection,
                            "is_enabled"
                        )
                )
                if not workflow_selection_is_enabled:
                    return True

                workflow_selection_platforms_included = (
                    workflow_plugin_data_manager
                        .read_property(
                            workflow_selection,
                            "platforms_included"
                        )
                )
                workflow_selection_platforms_excluded = (
                    workflow_plugin_data_manager
                        .read_property(
                            workflow_selection,
                            "platforms_excluded"
                        )
                )
                if (
                    workflow_selection_platforms_included or
                    workflow_selection_platforms_excluded
                ):
                    hardware_plugin_data_manager = (
                        _HardwarePluginDataManager()
                            .read_singleton()
                    )
                    current_platform = (
                        hardware_plugin_data_manager.read_platform()
                    )

                    if (
                        workflow_selection_platforms_excluded and
                        current_platform in workflow_selection_platforms_excluded
                    ):
                        return True

                    if (
                        workflow_selection_platforms_included and
                        current_platform not in workflow_selection_platforms_included
                    ):
                        return True

                workflow_selection_jobs = (
                    workflow_plugin_data_manager
                        .read_property(
                            workflow_selection,
                            "jobs"
                        )
                )
                if not workflow_selection_jobs:
                    return True

                workflow_selection_macros = (
                    workflow_plugin_data_manager
                        .read_property(
                            workflow_selection,
                            "macros"
                        )
                )
                if workflow_selection_macros:
                    macros_manager.resolve_values(
                        workflow_selection_macros
                    )

                workflow_selection_filesystem_path = (
                    workflow_plugin_data_manager
                        .read_property(
                            workflow_selection,
                            "filesystem_path"
                        )
                )
                filesystem_navigation_manager.navigate(
                    workflow_selection_filesystem_path
                )

                workflow_selection_is_failure_optional = (
                    workflow_plugin_data_manager
                        .read_property(
                            workflow_selection,
                            "is_failure_optional"
                        )
                )

                workflow_selection_delay = (
                    workflow_plugin_data_manager
                        .read_property(
                            workflow_selection,
                            "delay"
                        )
                )
                if workflow_selection_delay:
                    script_process_delay_manager = (
                        _ScriptProcessDelayManager()
                            .read_singleton()
                    )

                    script_process_delay_manager.delay_process(
                        workflow_selection_delay
                    )

                workflow_result = True
                for workflow_selection_job in workflow_selection_jobs:
                    self.throw_if_invalid_instance(
                        workflow_selection_job, (dict)
                    )

                    workflow_selection_job_is_enabled = (
                        workflow_plugin_data_manager
                            .read_property(
                                workflow_selection_job,
                                "is_enabled"
                            )
                    )
                    if not workflow_selection_job_is_enabled:
                        continue

                    workflow_selection_job_platforms_included = (
                        workflow_plugin_data_manager
                            .read_property(
                                workflow_selection_job,
                                "platforms_included"
                            )
                    )
                    workflow_selection_job_platforms_excluded = (
                        workflow_plugin_data_manager
                            .read_property(
                                workflow_selection_job,
                                "platforms_excluded"
                            )
                    )
                    if (
                        workflow_selection_job_platforms_included or
                        workflow_selection_job_platforms_excluded
                    ):
                        hardware_plugin_data_manager = (
                            _HardwarePluginDataManager()
                                .read_singleton()
                        )
                        current_platform (
                            hardware_plugin_data_manager.read_platform()
                        )

                        if (
                            workflow_selection_job_platforms_excluded and
                            current_platform in (
                                workflow_selection_job_platforms_excluded
                            )
                        ):
                            continue

                        if (
                            workflow_selection_job_platforms_included and
                            current_platform not in (
                                workflow_selection_job_platforms_included
                            )
                        ):
                            continue

                    workflow_selection_job_macros = (
                        workflow_plugin_data_manager
                            .read_property(
                                workflow_selection_job,
                                "macros"
                            )
                    )
                    if workflow_selection_job_macros:
                        macros_manager.resolve_values(
                            workflow_selection_job_macros
                        )

                    workflow_selection_job_run = (
                        macros_manager.parse_value(
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "run"
                                )
                        )
                    )
                    if not workflow_selection_job_run:
                        continue

                    filesystem_navigation_manager.navigate(
                        workflow_selection_filesystem_path
                    )

                    workflow_selection_job_is_failure_optional = (
                        workflow_plugin_data_manager
                            .read_property(
                                workflow_selection_job,
                                "is_failure_optional"
                            )
                    )
                    workflow_selection_job_delay = (
                        workflow_plugin_data_manager
                            .read_property(
                                workflow_selection_job,
                                "delay"
                            )
                    )
                    if workflow_selection_job_delay:
                        script_process_delay_manager = (
                            _ScriptProcessDelayManager()
                                .read_singleton()
                        )

                        script_process_delay_manager.delay_process(
                            workflow_selection_job_delay
                        )

                    if workflow_selection_job_run in root_data_workflow_selection:
                        workflow_result = (
                            run_workflow_selection(workflow_selection_job_run)
                        ) and workflow_result

                    elif (
                        workflow_selection_job_run in functions or
                        callable(workflow_selection_job_run)
                    ):
                        workflow_selection_job_run_arguments = (
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "arguments"
                                )
                        )
                        workflow_selection_job_run_arguments_args = (
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job_run_arguments,
                                    "args"
                                )
                        )
                        workflow_selection_job_run_arguments_kwargs = (
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job_run_arguments,
                                    "kwargs"
                                )
                        )

                        if callable(workflow_selection_job_run):
                            workflow_result = (
                                workflow_selection_job_run(
                                    *workflow_selection_job_run_arguments_args,
                                    **workflow_selection_job_run_arguments_kwargs
                                ) and workflow_result
                            )
                        elif workflow_selection_job_run in functions:
                            command = (
                                functions.get(
                                    workflow_selection_job_run,
                                    None
                                ) or None
                            )
                            self.throw_if_invalid_callable(
                                command
                            )

                            workflow_result = (
                                command(
                                    workflow_selection_job_run_arguments_kwargs
                                ) and workflow_result
                            )

                    else:
                        script_process_manager = (
                            _ScriptProcessManager()
                                .read_singleton()
                        )
                        workflow_selection_job_process_type = (
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "process_type"
                                )
                        )
                        workflow_selection_job_encoding_type = (
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "encoding_type"
                                )
                        )
                        workflow_selection_job_is_output_visible = (
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "is_output_visible"
                                )
                        )
                        workflow_selection_job_is_output_capturable = (
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "is_output_capturable"
                                )
                        )
                        workflow_selection_job_successful_return_codes = (
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "successful_return_codes"
                                )
                        )
                        workflow_selection_job_unsuccessful_return_codes = (
                            workflow_plugin_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "unsuccessful_return_codes"
                                )
                        )

                        script_process_result = (
                            script_process_manager.run_subprocess({
                                "command": workflow_selection_job_run,
                                "process_type": workflow_selection_job_process_type,
                                "encoding_type": workflow_selection_job_encoding_type,
                                "is_output_visible": workflow_selection_job_is_output_visible,
                                "is_output_capturable": workflow_selection_job_is_output_capturable,
                            })
                        )

                        script_process_result_return_code = (
                            script_process_result.get(
                                "return_code"
                            )
                        )

                        if (
                            workflow_selection_job_successful_return_codes and
                            script_process_result_return_code not in
                                workflow_selection_job_successful_return_codes
                        ):
                            workflow_result = False

                        if (
                            workflow_selection_job_unsuccessful_return_codes and
                            script_process_result_return_code in
                                workflow_selection_job_unsuccessful_return_codes
                        ):
                            workflow_result = False

                    if (
                        not workflow_selection_is_failure_optional and
                        not workflow_selection_job_is_failure_optional and
                        not workflow_result
                    ):
                        return False

                return workflow_result


            result = True
            for workflow_selection_target in workflow_selections:
                self.throw_if_invalid_instance(
                    workflow_selection_target,
                    (str)
                )
                self.throw_if_undefined(
                    workflow_selection_target,
                )

                result = run_workflow_selection(
                    workflow_selection_target
                ) and result

            return result


    _WorkflowManager = __WorkflowManager
    _allocate = lambda: None


def WorkflowManager():
    if _WorkflowManager is None:
        _allocate()

    return _WorkflowManager

