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
            self.throw_if_invalid_instance(
                workflow_selections,
                (tuple, list)
            )
            
            workflow_macros = (
                kwargs.get(
                    "macros",
                    ()
                ) or ()
            )
            self.throw_if_invalid_instance(
                workflow_macros,
                (tuple, list)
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
            self.throw_if_invalid_instance(
                root_data,
                (dict)
            )

            if not root_data:
                root_data = (
                    workflow_plugin_data_manager
                        .read_all_data()
                )

            root_data_workflow_selection = (
                workflow_plugin_data_manager
                    .read_workflow_property(
                        "root",
                        "selection",
                        root_data,
                    )
            )
            if not root_data_workflow_selection:
                return True

            root_data_is_enabled = (
                workflow_plugin_data_manager
                    .read_workflow_property(
                        "root",
                        "is_enabled",
                        root_data,
                    )
            )
            if not root_data_is_enabled:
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
                    .read_workflow_property(
                        "root",
                        "macros",
                        root_data,
                    )
            )
            if root_data_workflow_macros:
                macros_manager.resolve_values(
                    root_data_workflow_macros
                )

            root_data_workflow_callbacks = (
                workflow_plugin_data_manager
                    .read_workflow_property(
                        "root",
                        "callbacks",
                        root_data,
                    )
            )

            root_data_workflow_is_failure_optional = (
                workflow_plugin_data_manager
                    .read_workflow_property(
                        "root",
                        "is_failure_optional",
                        root_data,
                    )
            )

            hardware_plugin_data_manager = (
                _HardwarePluginDataManager()
                    .read_singleton()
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
                        .read_workflow_property(
                            workflow_selection_target,
                            "is_enabled",
                            workflow_selection,
                        )
                )
                if not workflow_selection_is_enabled:
                    return True

                workflow_selection_platforms_included = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_selection_target,
                            "platforms_included",
                            workflow_selection,
                        )
                )
                workflow_selection_platforms_excluded = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_selection_target,
                            "platforms_excluded",
                            workflow_selection,
                        )
                )
                if (
                    workflow_selection_platforms_included or
                    workflow_selection_platforms_excluded
                ):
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
                        .read_workflow_property(
                            workflow_selection_target,
                            "jobs",
                            workflow_selection,
                        )
                )
                if not workflow_selection_jobs:
                    return True

                workflow_selection_macros = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_selection_target,
                            "macros",
                            workflow_selection,
                        )
                )
                if workflow_selection_macros:
                    macros_manager.resolve_values(
                        workflow_selection_macros
                    )

                workflow_selection_filesystem_path = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_selection_target,
                            "filesystem_path",
                            workflow_selection,
                        )
                )
                filesystem_navigation_manager.navigate(
                    workflow_selection_filesystem_path
                )

                workflow_selection_is_failure_optional = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_selection_target,
                            "is_failure_optional",
                            workflow_selection,
                        )
                )

                workflow_selection_callbacks = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_selection_target,
                            "callbacks",
                            workflow_selection,
                        )
                )

                workflow_selection_delay = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_selection_target,
                            "delay",
                            workflow_selection,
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
                run_start_callbacks(
                    workflow_selection_target,
                    workflow_selection_callbacks
                )

                for workflow_selection_job in workflow_selection_jobs:
                    self.throw_if_invalid_instance(
                        workflow_selection_job, (dict)
                    )

                    workflow_selection_job_is_enabled = (
                        workflow_plugin_data_manager
                            .read_workflow_property(
                                workflow_selection_target,
                                "is_enabled",
                                workflow_selection_job,
                            )
                    )
                    if not workflow_selection_job_is_enabled:
                        continue

                    workflow_selection_job_platforms_included = (
                        workflow_plugin_data_manager
                            .read_workflow_property(
                                workflow_selection_target,
                                "platforms_included",
                                workflow_selection_job,
                            )
                    )
                    workflow_selection_job_platforms_excluded = (
                        workflow_plugin_data_manager
                            .read_workflow_property(
                                workflow_selection_target,
                                "platforms_excluded",
                                workflow_selection_job,
                            )
                    )
                    if (
                        workflow_selection_job_platforms_included or
                        workflow_selection_job_platforms_excluded
                    ):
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
                            .read_workflow_property(
                                workflow_selection_target,
                                "macros",
                                workflow_selection_job,
                            )
                    )
                    if workflow_selection_job_macros:
                        macros_manager.resolve_values(
                            workflow_selection_job_macros
                        )

                    workflow_selection_job_run = (
                        macros_manager.parse_value(
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "run",
                                    workflow_selection_job,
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
                            .read_workflow_property(
                                workflow_selection_target,
                                "is_failure_optional",
                                workflow_selection_job,
                            )
                    )

                    workflow_selection_job_callbacks = (
                        workflow_plugin_data_manager
                            .read_workflow_property(
                                workflow_selection_target,
                                "callbacks",
                                workflow_selection_job,
                            )
                    )

                    workflow_selection_job_delay = (
                        workflow_plugin_data_manager
                            .read_workflow_property(
                                workflow_selection_target,
                                "delay",
                                workflow_selection_job,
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

                    run_start_callbacks(
                        workflow_selection_target,
                        workflow_selection_job_callbacks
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
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "arguments",
                                    workflow_selection_job,
                                )
                        )
                        workflow_selection_job_run_arguments_args = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "args",
                                    workflow_selection_job_run_arguments,
                                )
                        )
                        workflow_selection_job_run_arguments_kwargs = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "kwargs",
                                    workflow_selection_job_run_arguments,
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
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "process_type",
                                    workflow_selection_job,
                                )
                        )
                        workflow_selection_job_encoding_type = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "encoding_type",
                                    workflow_selection_job,
                                )
                        )
                        workflow_selection_job_is_output_visible = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "is_output_visible",
                                    workflow_selection_job,
                                )
                        )
                        workflow_selection_job_is_output_captured = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "is_output_captured",
                                    workflow_selection_job,
                                )
                        )
                        workflow_selection_job_successful_return_codes = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "successful_return_codes",
                                    workflow_selection_job,
                                )
                        )
                        workflow_selection_job_unsuccessful_return_codes = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_target,
                                    "unsuccessful_return_codes",
                                    workflow_selection_job,
                                )
                        )

                        script_process_result = (
                            script_process_manager.run_subprocess({
                                "command": workflow_selection_job_run,
                                "process_type": workflow_selection_job_process_type,
                                "encoding_type": workflow_selection_job_encoding_type,
                                "is_output_visible": workflow_selection_job_is_output_visible,
                                "is_output_captured": workflow_selection_job_is_output_captured,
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

                    workflow_result = not (
                        not workflow_selection_job_is_failure_optional and
                        not workflow_result
                    )

                    run_end_callbacks(
                        workflow_selection_target,
                        workflow_selection_job_callbacks,
                        workflow_result,
                    )

                    if not workflow_result:
                        return False                        

                workflow_result = not (
                    not workflow_selection_is_failure_optional and
                    not workflow_result
                )

                run_end_callbacks(
                    workflow_selection_target,
                    workflow_selection_callbacks,
                    workflow_result,
                )

                return workflow_result

            def run_start_callbacks(workflow_name, callbacks):
                callback_on_pre_run = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_name,
                            "on_pre_run",
                            callbacks,
                        )
                )

                if callback_on_pre_run:
                    callback_on_pre_run()

                return True

            def run_end_callbacks(workflow_name, callbacks, result):            
                callback_on_success = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_name,
                            "on_success",
                            callbacks,
                        )
                )
                callback_on_failure = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_name,
                            "on_failure",
                            callbacks,
                        )
                )
                callback_on_post_run = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            workflow_name,
                            "on_post_run",
                            callbacks,
                        )
                )

                if result:
                    if callback_on_success:
                        callback_on_success()
                else:
                    if callback_on_failure:
                        callback_on_failure()

                if callback_on_post_run:
                    callback_on_post_run()

                return result


            root_data_delay = (
                workflow_plugin_data_manager
                    .read_workflow_property(
                        "root",
                        "delay",
                        root_data,
                    )
            )
            if root_data_delay:
                script_process_delay_manager = (
                    _ScriptProcessDelayManager()
                        .read_singleton()
                )
                script_process_delay_manager.delay_process(
                    root_data_delay
                )

            run_start_callbacks(
                "root",
                root_data_workflow_callbacks
            )

            root_result = True
            for workflow_selection_target in workflow_selections:
                self.throw_if_invalid_instance(
                    workflow_selection_target,
                    (str)
                )
                self.throw_if_undefined(
                    workflow_selection_target,
                )

                root_result = run_workflow_selection(
                    workflow_selection_target
                ) and root_result

                root_result = not (
                    not root_data_workflow_is_failure_optional and
                    not root_result
                )

                if not root_result:
                    run_end_callbacks(
                        "root",
                        root_data_workflow_callbacks,
                        root_result,
                    )
                    return False

            run_end_callbacks(
                "root",
                root_data_workflow_callbacks,
                root_result,
            )

            return root_result



    _WorkflowManager = __WorkflowManager
    _allocate = lambda: None


def WorkflowManager():
    if _WorkflowManager is None:
        _allocate()

    return _WorkflowManager

