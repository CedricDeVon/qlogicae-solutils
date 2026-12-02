__all__ = (
    "WorkflowManager",
)

_WorkflowManager = None
_ExternalDependencyManager = None

_KwargsManager = None
_CommandDataManager = None
_HardwareDataManager = None
_WorkflowDataManager = None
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
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _KwargsManager
                global _CommandDataManager
                global _HardwareDataManager
                global _WorkflowDataManager
                global _ScriptProcessManager
                global _ScriptProcessDelayManager
                global _FilesystemNavigationManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _HardwareDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.hardware_data_manager",
                            member="HardwareDataManager",
                            is_member_callable=True,
                        )
                )
                _ScriptProcessManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.script_process_manager",
                            member="ScriptProcessManager",
                            is_member_callable=True,
                        )
                )
                _ScriptProcessDelayManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.script_process_delay_manager",
                            member="ScriptProcessDelayManager",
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
                _CommandDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.command_data_manager",
                            member="CommandDataManager",
                            is_member_callable=True,
                        )
                )
                _FilesystemNavigationManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_navigation_manager",
                            member="FilesystemNavigationManager",
                            is_member_callable=True,
                        )
                )

            return True

        def run_workflow_selections(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            workflow_selections = (
                kwargs.get(
                    "targets",
                    ()
                ) or ()
            )

            if not workflow_selections:
                return True

            workflow_data_manager = (
                _WorkflowDataManager()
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
                    workflow_data_manager
                        .read_all_data()
                )

            root_data_workflow_selection = (
                workflow_data_manager
                    .read_property(
                        root_data,
                        "selection"
                    )
            )
            if not root_data_workflow_selection:
                return True

            command_data_manager = (
                _CommandDataManager()
                    .read_singleton()
            )

            filesystem_navigation_manager = (
                _FilesystemNavigationManager()
                    .read_singleton()
            )

            functions = (
                command_data_manager
                    .read_functions()
            )

            def run_workflow_selection(workflow_selection_target):
                if (
                    not isinstance(workflow_selection_target, (str))
                    or not workflow_selection_target
                ):
                    raise ValueError("")

                if workflow_selection_target not in root_data_workflow_selection:
                    raise ValueError("")

                workflow_selection = (
                    root_data_workflow_selection.get(
                        workflow_selection_target,
                        {}
                    ) or {}
                )
                if not workflow_selection:
                    return True

                workflow_selection_is_enabled = (
                    workflow_data_manager
                        .read_property(
                            workflow_selection,
                            "is_enabled"
                        )
                )
                if not workflow_selection_is_enabled:
                    return True

                workflow_selection_platforms_included = (
                    workflow_data_manager
                        .read_property(
                            workflow_selection,
                            "platforms_included"
                        )
                )
                workflow_selection_platforms_excluded = (
                    workflow_data_manager
                        .read_property(
                            workflow_selection,
                            "platforms_excluded"
                        )
                )
                if (
                    workflow_selection_platforms_included or
                    workflow_selection_platforms_excluded
                ):
                    hardware_data_manager = (
                        _HardwareDataManager()
                            .read_singleton()
                    )
                    current_platform = (
                        hardware_data_manager.read_platform()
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
                    workflow_data_manager
                        .read_property(
                            workflow_selection,
                            "jobs"
                        )
                )
                if not workflow_selection_jobs:
                    return True

                workflow_selection_filesystem_path = (
                    workflow_data_manager
                        .read_property(
                            workflow_selection,
                            "filesystem_path"
                        )
                )
                filesystem_navigation_manager.navigate(
                    workflow_selection_filesystem_path
                )

                workflow_selection_is_failure_optional = (
                    workflow_data_manager
                        .read_property(
                            workflow_selection,
                            "is_failure_optional"
                        )
                )

                workflow_selection_delay = (
                    workflow_data_manager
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
                    if (not isinstance(workflow_selection_job, (dict))):
                        raise ValueError("")

                    workflow_selection_job_is_enabled = (
                        workflow_data_manager
                            .read_property(
                                workflow_selection_job,
                                "is_enabled"
                            )
                    )
                    if not workflow_selection_job_is_enabled:
                        continue

                    workflow_selection_job_platforms_included = (
                        workflow_data_manager
                            .read_property(
                                workflow_selection_job,
                                "platforms_included"
                            )
                    )
                    workflow_selection_job_platforms_excluded = (
                        workflow_data_manager
                            .read_property(
                                workflow_selection_job,
                                "platforms_excluded"
                            )
                    )
                    if (
                        workflow_selection_job_platforms_included or
                        workflow_selection_job_platforms_excluded
                    ):
                        hardware_data_manager = (
                            _HardwareDataManager()
                                .read_singleton()
                        )
                        current_platform (
                            hardware_data_manager.read_platform()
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

                    workflow_selection_job_run = (
                        workflow_data_manager
                            .read_property(
                                workflow_selection_job,
                                "run"
                            )
                    )
                    if not workflow_selection_job_run:
                        continue

                    filesystem_navigation_manager.navigate(
                        workflow_selection_filesystem_path
                    )

                    workflow_selection_job_is_failure_optional = (
                        workflow_data_manager
                            .read_property(
                                workflow_selection_job,
                                "is_failure_optional"
                            )
                    )
                    workflow_selection_job_delay = (
                        workflow_data_manager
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
                            workflow_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "arguments"
                                )
                        )
                        workflow_selection_job_run_arguments_args = (
                            workflow_data_manager
                                .read_property(
                                    workflow_selection_job_run_arguments,
                                    "args"
                                )
                        )
                        workflow_selection_job_run_arguments_kwargs = (
                            workflow_data_manager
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
                            if not callable(command) or not command:
                                raise ValueError("")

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
                            workflow_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "process_type"
                                )
                        )
                        workflow_selection_job_encoding_type = (
                            workflow_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "encoding_type"
                                )
                        )
                        workflow_selection_job_is_output_visible = (
                            workflow_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "is_output_visible"
                                )
                        )
                        workflow_selection_job_is_output_capturable = (
                            workflow_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "is_output_capturable"
                                )
                        )
                        workflow_selection_job_successful_return_codes = (
                            workflow_data_manager
                                .read_property(
                                    workflow_selection_job,
                                    "successful_return_codes"
                                )
                        )
                        workflow_selection_job_unsuccessful_return_codes = (
                            workflow_data_manager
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
                if (
                    not isinstance(workflow_selection_target, (str))
                    or not workflow_selection_target
                ):
                    raise ValueError(f"")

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

