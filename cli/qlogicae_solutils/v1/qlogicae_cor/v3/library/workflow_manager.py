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
_ConsoleLogDisplayManager = None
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

        @AbstractManager().apply_method_decorator()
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
                global _ConsoleLogDisplayManager
                global _FilesystemNavigationManager

                _ImportManager = (
                    ImportManager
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
                _ConsoleLogDisplayManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_log_display_manager",
                            member="ConsoleLogDisplayManager",
                            is_member_callable=True,
                        )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def run_workflow_selections(self, kwargs): 
            @AbstractManager().apply_method_decorator()
            def handle_pre_execution(kwargs, workflow_name="", job_name=""):
                workflow_selection_delay = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "delay",
                            workflow_name,
                            job_name,
                        )
                )
                if workflow_selection_delay:                    
                    script_process_delay_manager.delay_process(
                        workflow_selection_delay
                    )

                callbacks = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "callbacks",
                            workflow_name,
                            job_name,
                        )
                )
                callback = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            callbacks,
                            "on_pre_run",
                            workflow_name,
                            job_name,
                        )
                )

                if callback:
                    callback()

                return True

            @AbstractManager().apply_method_decorator()
            def handle_warnings(kwargs, workflow_name="", job_name=""):
                callbacks = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "callbacks",
                            workflow_name,
                            job_name,
                        )
                )
                callback = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            callbacks,
                            "on_warning",
                            workflow_name,
                            job_name,
                        )
                )

                if callback:
                    callback()

                return True

            @AbstractManager().apply_method_decorator()
            def handle_post_execution(kwargs, result, workflow_name="", job_name=""):        
                callbacks = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "callbacks",
                            workflow_name,
                            job_name,
                        )
                )    
                callback_on_success = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            callbacks,
                            "on_success",
                            workflow_name,
                            job_name,
                        )
                )
                callback_on_failure = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            callbacks,
                            "on_failure",
                            workflow_name,
                            job_name,
                        )
                )
                callback_on_post_run = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            callbacks,
                            "on_post_run",
                            workflow_name,
                            job_name,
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

                return True

            @AbstractManager().apply_method_decorator()
            def handle_platform_support_evaluation(
                kwargs,                
                workflow_name="",
                job_name="",
            ):
                current_platform = (
                    hardware_plugin_data_manager
                        .read_platform()
                )
                included_platforms = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "platforms_included",
                        )
                )
                excluded_platforms = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "platforms_excluded",
                        )
                )            

                if (
                    not included_platforms and
                    not excluded_platforms
                ):  
                    return True

                if (
                    excluded_platforms and
                    current_platform in excluded_platforms
                ):              
                    console_log_display_manager.display_log({
                        "message": (
                            f"operation skipped. "
                            f"platform '{current_platform}' "
                            f"{f"of '{job_name}' job, " if job_name else ""}"
                            f"{f"within '{workflow_name}' workflow, " if workflow_name else ""}"
                            f"is excluded together with '{excluded_platforms}'"
                        ),
                        "log_level": "warning",
                    })                    
                    handle_warnings(
                        kwargs,
                        workflow_name,
                        job_name,
                    )
                    return False

                if (
                    included_platforms and
                    current_platform not in included_platforms
                ):
                    console_log_display_manager.display_log({
                        "message": (
                            f"operation skipped. "
                            f"platform '{current_platform}' "
                            f"{f"of '{job_name}' job, " if job_name else ""}"
                            f"{f"within '{workflow_name}' workflow, " if workflow_name else ""}"
                            f"is not included in '{included_platforms}'"
                        ),
                        "log_level": "warning",
                    })  

                    handle_warnings(
                        kwargs,
                        workflow_name,
                        job_name,
                    )
                    return False   

                return True

            @AbstractManager().apply_method_decorator()
            def handle_is_enabled_evaluation(
                kwargs,
                workflow_name="",
                job_name="",
            ):
                is_enabled = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "is_enabled",
                        )
                )
                if not is_enabled:
                    console_log_display_manager.display_log({
                        "message": (
                            f"operation skipped. "
                            "value within 'is_enabled' property "
                            f"{f"of '{job_name}' job, " if job_name else ""}"
                            f"{f"within '{workflow_name}' workflow, " if workflow_name else ""}"
                            "is set to 'false'"
                        ),
                        "log_level": "warning",
                    })  

                    handle_warnings(
                        kwargs,
                        workflow_name,
                        job_name,
                    )
                    return False
                
                return True

            @AbstractManager().apply_method_decorator()
            def handle_targets_kwargs(
                kwargs,
            ):
                selections = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "targets",
                        )
                )
                if not selections:
                    console_log_display_manager.display_log({
                        "message": (
                            f"operation skipped. "
                            "no workflows have been selected"
                        ),
                        "log_level": "warning",
                    })  
                
                return selections

            @AbstractManager().apply_method_decorator()
            def handle_macros_kwargs(
                kwargs,
            ):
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

                return workflow_macros

            @AbstractManager().apply_method_decorator()
            def handle_root_data(
                kwargs,
            ):
                root_data = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "raw_data",
                        )
                )
                if not root_data:
                    root_data = (
                        workflow_plugin_data_manager
                            .read_all_data()
                    )

                return root_data

            @AbstractManager().apply_method_decorator()
            def handle_selection(
                kwargs,
            ):
                selections = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "selection",
                        )
                )
                if not selections:
                    console_log_display_manager.display_log({
                        "message": (
                            f"operation skipped. "
                            "no workflows have been found"
                        ),
                        "log_level": "warning",
                    })  
                    handle_warnings(
                        kwargs,
                    )

                return selections

            @AbstractManager().apply_method_decorator()
            def handle_filesystem_path(
                kwargs,
            ):
                filesystem_path = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "filesystem_path",
                        )
                )
                if filesystem_path:
                    filesystem_navigation_manager.navigate(
                        filesystem_path
                    )

                return True

            @AbstractManager().apply_method_decorator()
            def handle_macros(
                kwargs,
            ):
                macros = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "macros",
                        )
                )
                if macros:
                    macros_manager.resolve_values(
                        macros
                    )

                return True

            @AbstractManager().apply_method_decorator()
            def handle_workflow_selection(
                target,
            ):
                workflow_selection = (
                    root_data_workflow_selection.get(
                        target,
                        {}
                    ) or {}
                )
                if not workflow_selection:
                    console_log_display_manager.display_log({
                        "message": (
                            f"operation skipped. "
                            f"workflow '{target}' "
                            "does not exist or must contain at least 1 job(s) to run"
                        ),
                        "log_level": "warning",
                    })  

                    handle_warnings(
                        root_data_workflow_selection,
                        target
                    )
                
                return workflow_selection

            @AbstractManager().apply_method_decorator()
            def handle_workflow_selection_jobs(
                kwargs,
                workflow_name="",
            ):
                workflow_selection_jobs = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "jobs",
                            workflow_name,
                        )
                )
                if not workflow_selection_jobs:
                    console_log_display_manager.display_log({
                        "message": (
                            f"operation skipped. "
                            f"workflow '{workflow_name}' "
                            "must contain at least 1 job(s) to run"
                        ),
                        "log_level": "warning",
                    })  

                    handle_warnings(
                        kwargs,
                        workflow_name
                    )
                
                return workflow_selection_jobs

            @AbstractManager().apply_method_decorator()
            def handle_workflow_selection_job_name(
                kwargs,
                current_job_count,
                workflow_name="",
            ):
                workflow_selection_job_name = (
                    workflow_plugin_data_manager
                        .read_workflow_property(
                            kwargs,
                            "name",
                            workflow_name,
                        )
                )
                if not workflow_selection_job_name:
                    workflow_selection_job_name = (
                        f"{workflow_name}-{current_job_count}"
                    )

                return workflow_selection_job_name

            @AbstractManager().apply_method_decorator()
            def handle_workflow_selection_job_run(
                kwargs,
                workflow_name="",
                job_name="",
            ):
                workflow_selection_job_run = (
                    macros_manager.parse_value(
                        workflow_plugin_data_manager
                            .read_workflow_property(
                                kwargs,
                                "run",
                                workflow_name,
                                job_name,
                            )
                    )
                )

                return workflow_selection_job_run

            @AbstractManager().apply_method_decorator()
            def handle_workflow_selection_target_evaluation(
                kwargs
            ):
                self.throw_if_invalid_instance(
                    kwargs,
                    (str)
                )
                self.throw_if_undefined(
                    kwargs,
                )

                return True


            self.throw_if_invalid_instance(kwargs, (dict))

            workflow_plugin_data_manager = (
                _WorkflowPluginDataManager()
                    .read_singleton()
            )
            console_log_display_manager = (
                _ConsoleLogDisplayManager()
                    .read_singleton()
            )            

            workflow_selections = (
                handle_targets_kwargs(
                    kwargs
                )
            )
            if not workflow_selections:                
                return True
            
            root_data = (
                handle_root_data(
                    kwargs
                )
            )
            if not root_data:
                root_data = (
                    workflow_plugin_data_manager
                        .read_all_data()
                )

            root_data_is_enabled = (
                handle_is_enabled_evaluation(
                    root_data
                )
            )
            if not root_data_is_enabled:                
                return True

            root_data_workflow_selection = (
                handle_selection(
                    root_data
                )                
            )
            if not root_data_workflow_selection:                
                return True

            hardware_plugin_data_manager = (
                _HardwarePluginDataManager()
                    .read_singleton()
            )            

            root_data_is_current_platform_supported = (
                handle_platform_support_evaluation(
                    root_data,
                )
            )
            if not root_data_is_current_platform_supported:                
                return True

            filesystem_navigation_manager = (
                _FilesystemNavigationManager()
                    .read_singleton()
            )         
              
            handle_filesystem_path(
                root_data
            )

            workflow_macros = (
                handle_macros_kwargs(
                    kwargs
                )
            )

            macros_manager = (
                _MacrosManager()
                    .read_singleton()
            )            

            if workflow_macros:
                macros_manager.resolve_values(
                    workflow_macros
                )

            handle_macros(
                root_data
            )

            macros_plugin_data_manager = (
                _MacrosPluginDataManager()
                    .read_singleton()
            )

            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )

            script_process_delay_manager = (
                _ScriptProcessDelayManager()
                    .read_singleton()
            )
 
            functions = (
                command_plugin_data_manager
                    .read_functions()
            )

            def run_workflow_selection(workflow_selection_target):
                handle_workflow_selection_target_evaluation(
                    workflow_selection_target
                )

                workflow_selection = (
                    handle_workflow_selection(
                        workflow_selection_target
                    )
                )
                if not workflow_selection:
                    return True

                workflow_selection_is_enabled = (
                    handle_is_enabled_evaluation(
                        workflow_selection,
                        workflow_selection_target,
                    )
                )
                if not workflow_selection_is_enabled:
                    return True

                workflow_selection_is_current_platform_supported = (
                    handle_platform_support_evaluation(
                        workflow_selection,
                        workflow_selection_target,
                    )
                )
                if not workflow_selection_is_current_platform_supported:
                    return True

                workflow_selection_jobs = (
                    handle_workflow_selection_jobs(
                        workflow_selection,
                        workflow_selection_target,
                    )
                )
                if not workflow_selection_jobs:
                    return True

                handle_macros(
                    workflow_selection
                )

                handle_filesystem_path(
                    workflow_selection
                )

                workflow_result = True
                handle_pre_execution(
                    workflow_selection,
                    workflow_selection_target,
                )

                current_job_count = 1
                for workflow_selection_job in workflow_selection_jobs:
                    self.throw_if_invalid_instance(
                        workflow_selection_job, (dict)
                    )

                    workflow_selection_job_name = (
                        handle_workflow_selection_job_name(
                            workflow_selection_job,
                            current_job_count,
                            workflow_selection_target,
                        )                        
                    )

                    workflow_selection_job_is_enabled = (
                        handle_is_enabled_evaluation(
                            workflow_selection_job,
                            workflow_selection_target,
                            workflow_selection_job_name,
                        )
                    )
                    if not workflow_selection_job_is_enabled:
                        continue

                    workflow_selection_job_is_current_platform_supported = (
                        handle_platform_support_evaluation(
                            workflow_selection_job,
                            workflow_selection_target,
                            workflow_selection_job_name,
                        )
                    )
                    if not workflow_selection_job_is_current_platform_supported:   
                        continue

                    handle_macros(
                        workflow_selection_job
                    )

                    handle_filesystem_path(
                        workflow_selection_job
                    )

                    workflow_selection_job_run = (
                        handle_workflow_selection_job_run(
                            workflow_selection_job,
                            workflow_selection_target,
                            workflow_selection_job_name,
                        )                        
                    )

                    handle_pre_execution(
                        workflow_selection_job,
                        workflow_selection_target,
                        workflow_selection_job_name,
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
                                    workflow_selection_job,
                                    "arguments",
                                    workflow_selection_target,
                                    workflow_selection_job_name,
                                )
                        )
                        workflow_selection_job_run_arguments_args = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_job_run_arguments,
                                    "args",
                                    workflow_selection_target,
                                    workflow_selection_job_name,
                                )
                        )
                        workflow_selection_job_run_arguments_kwargs = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_job_run_arguments,
                                    "kwargs",
                                    workflow_selection_target,
                                    workflow_selection_job_name,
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
                                    workflow_selection_job,
                                    "process_type",
                                    workflow_selection_target,
                                    workflow_selection_job_name,
                                )
                        )
                        workflow_selection_job_encoding_type = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_job,
                                    "encoding_type",
                                    workflow_selection_target,
                                    workflow_selection_job_name,
                                )
                        )
                        workflow_selection_job_is_output_visible = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_job,
                                    "is_output_visible",
                                    workflow_selection_target,
                                    workflow_selection_job_name,
                                )
                        )
                        workflow_selection_job_is_output_captured = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_job,
                                    "is_output_captured",
                                    workflow_selection_target,
                                    workflow_selection_job_name,
                                )
                        )
                        workflow_selection_job_successful_return_codes = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_job,
                                    "successful_return_codes",
                                    workflow_selection_target,
                                    workflow_selection_job_name,
                                )
                        )
                        workflow_selection_job_unsuccessful_return_codes = (
                            workflow_plugin_data_manager
                                .read_workflow_property(
                                    workflow_selection_job,
                                    "unsuccessful_return_codes",
                                    workflow_selection_target,
                                    workflow_selection_job_name,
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
                        ) or (
                            workflow_selection_job_unsuccessful_return_codes and
                            script_process_result_return_code in
                                workflow_selection_job_unsuccessful_return_codes
                        ):
                            workflow_result = False

                    current_job_count += 1         

                    handle_post_execution(
                        workflow_selection_job,
                        workflow_result,
                        workflow_selection_target,
                        workflow_selection_job_name,
                    )

                    if not workflow_result:
                        return False         

                handle_post_execution(
                    workflow_selection,
                    workflow_result,
                    workflow_selection_target,
                )

                return workflow_result


            handle_pre_execution(
                root_data
            )

            root_result = True
            for workflow_selection_target in workflow_selections:
                handle_workflow_selection_target_evaluation(
                    workflow_selection_target
                )

                root_result = run_workflow_selection(
                    workflow_selection_target
                ) and root_result

                if not root_result:
                    handle_post_execution(
                        root_data,
                        root_result,
                    )
                    return False

            handle_post_execution(
                root_data,
                root_result,
            )

            return root_result


    _WorkflowManager = __WorkflowManager
    _allocate = lambda: None


def WorkflowManager():
    if _WorkflowManager is None:
        _allocate()

    return _WorkflowManager

