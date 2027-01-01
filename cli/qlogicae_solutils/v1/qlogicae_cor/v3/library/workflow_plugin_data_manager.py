__all__ = (
    "WorkflowPluginDataManager",
)

_WorkflowPluginDataManager = None
_pathlib = None
_ImportManager = None
_ScriptProcessPluginDataManager = None
_FilesystemNavigationPluginDataManager = None

_TextEncodingPluginDataManager = None


def _allocate():
    global _allocate
    global _WorkflowPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __WorkflowPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()

        def __init__(self):
            super().__init__({
                "sub_root_key_path": "workflow"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _pathlib
                global _ScriptProcessPluginDataManager
                global _TextEncodingPluginDataManager
                global _FilesystemNavigationPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib"
                    )
                )
                _FilesystemNavigationPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_navigation_plugin_data_manager",
                            member="FilesystemNavigationPluginDataManager",
                            is_member_callable=True,
                        )
                )
                _ScriptProcessPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.script_process_plugin_data_manager",
                            member="ScriptProcessPluginDataManager",
                            is_member_callable=True,
                        )
                )
                _TextEncodingPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.text_encoding_plugin_data_manager",
                            member="TextEncodingPluginDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "selection": {},
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_selection(self):
            value = (
                self.read_one_data(
                    ("selection",),
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_selection(self, value):
            self.throw_if_invalid_instance(value, (dict))

            return (
                self.write_one_data(
                    ("selection",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_workflow_property(
            self,
            data,
            property_name,
            workflow_name="",
            job_name=""
        ):
            self.throw_if_invalid_instance(workflow_name, (str))
            self.throw_if_invalid_instance(job_name, (str))
            self.throw_if_invalid_instance(property_name, (str))
            self.throw_if_invalid_instance(data, (dict))

            match property_name:
                case "targets":
                    value = (
                        data.get("targets", tuple()) or tuple()
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (tuple, list),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "macros":
                    value = (
                        data.get("macros", {}) or {}
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (dict),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "raw_data":
                    value = (
                        data.get("raw_data", {}) or {}
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (dict),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "workflow":
                    value = (
                        data.get("workflow", {}) or {}
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (dict),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "name":
                    value = (
                        data.get("name", "") or ""
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (str),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "is_enabled":
                    value = (
                        data.get("is_enabled", True) or False
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (bool),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "is_failure_optional":
                    value = (
                        data.get("is_failure_optional", False) or False
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (bool),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "platforms_included":
                    value = (
                        data.get("platforms_included", set()) or set()
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (set),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "platforms_excluded":
                    value = (
                        data.get("platforms_excluded", set()) or set()
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (set),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "successful_return_codes":
                    value = (
                        data.get("successful_return_codes", { 0 }) or { 0 }
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (set),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "unsuccessful_return_codes":
                    value = (
                        data.get("unsuccessful_return_codes", set()) or set()
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (set),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "process_type":
                    value = (
                        data.get("process_type", "") or ""
                    )
                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (str),
                        workflow_name,
                        job_name,
                    )

                    script_process_plugin_data_manager = (
                        _ScriptProcessPluginDataManager()
                            .read_singleton()
                    )
                    valid_script_process_types = (
                        script_process_plugin_data_manager
                            .read_valid_script_process_types()
                    )
                    if not value:
                        value = (
                            script_process_plugin_data_manager
                                .read_selected_script_process_type()
                        )

                    self.throw_if_not_collection_item_workflow_property(
                        property_name,
                        value,
                        valid_script_process_types,
                        workflow_name,
                        job_name,
                    )

                    return value

                case "encoding_type":
                    value = (
                        data.get("encoding_type", "") or ""
                    )
                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (str),
                        workflow_name,
                        job_name,
                    )

                    if not value:
                        text_encoding_plugin_data_manager = (
                            _TextEncodingPluginDataManager()
                                .read_singleton()
                        )
                        value = (
                            text_encoding_plugin_data_manager
                                .read_selected_encoding_type()
                        )

                    return value

                case "is_output_visible":
                    value = (
                        data.get("is_output_visible", True) or False
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (bool),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "is_output_captured":
                    value = (
                        data.get("is_output_captured", False) or False
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (bool),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "delay":
                    value = (
                        data.get("delay", 0) or 0
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (float, int),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "selection":
                    value = (
                        data.get("selection", {}) or {}
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (dict),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "filesystem_path":
                    value = (
                        data.get(
                            "filesystem_path",
                            ""
                        ) or ""
                    )
                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (_pathlib().Path, str),
                        workflow_name,
                        job_name,
                    )

                    if not value:
                        filesystem_navigation_plugin_data_manager = (
                            _FilesystemNavigationPluginDataManager()
                                .read_singleton()
                        )
                        value = (
                            filesystem_navigation_plugin_data_manager
                                .read_current_executing_filesystem_path()
                        )

                    return value

                case "jobs":
                    value = (
                        data.get("jobs", tuple()) or tuple()
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (tuple, list),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "run":
                    value = (
                        data.get("run", "") or ""
                    )

                    self.throw_if_undefined_workflow_property(
                        property_name,
                        value,
                        workflow_name,
                        job_name,
                    )

                    if not callable(value):
                        self.throw_if_invalid_workflow_property(
                            property_name,
                            value,
                            (str),
                            workflow_name,
                            job_name,
                        )

                    else:
                        self.throw_if_invalid_callable_workflow_property(
                            property_name,
                            value,
                            workflow_name,
                            job_name,
                        )

                    return value

                case "arguments":
                    value = (
                        data.get("arguments", {}) or {}
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (dict),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "args":
                    value = (
                        data.get("args", tuple()) or tuple()
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (tuple, list),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "kwargs":
                    value = (
                        data.get("kwargs", {}) or {}
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (dict),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "callbacks":
                    value = (
                        data.get("callbacks", {}) or {}
                    )

                    self.throw_if_invalid_workflow_property(
                        property_name,
                        value,
                        (dict),
                        workflow_name,
                        job_name,
                    )
                    return value

                case "on_pre_run":
                    value = (
                        data.get("on_pre_run", None)
                    )

                    if value:
                        self.throw_if_invalid_callable_workflow_property(
                            property_name,
                            value,
                            workflow_name,
                            job_name,
                        )

                    return value

                case "on_post_run":
                    value = (
                        data.get("on_post_run", None)
                    )

                    if value:
                        self.throw_if_invalid_callable_workflow_property(
                            property_name,
                            value,
                            workflow_name,
                            job_name,
                        )

                    return value

                case "on_success":
                    value = (
                        data.get("on_success", None)
                    )

                    if value:
                        self.throw_if_invalid_callable_workflow_property(
                            property_name,
                            value,
                            workflow_name,
                            job_name,
                        )

                    return value

                case "on_warning":
                    value = (
                        data.get("on_warning", None)
                    )

                    if value:
                        self.throw_if_invalid_callable_workflow_property(
                            property_name,
                            value,
                            workflow_name,
                            job_name,
                        )

                    return value

                case "on_failure":
                    value = (
                        data.get("on_failure", None)
                    )

                    if value:
                        self.throw_if_invalid_callable_workflow_property(
                            property_name,
                            value,
                            workflow_name,
                            job_name,
                        )

                    return value

                case _:
                    raise AttributeError(
                        f"property '{property_name}', "
                        f"{f"of '{job_name}' job, " if job_name else ""}"
                        f"{
                            f"within '{workflow_name}' workflow, "
                            if workflow_name
                            else ""
                        }"
                        f"does not exist"
                    )

        @AbstractPluginDataManager().apply_method_decorator()
        def throw_if_undefined_workflow_property(
            self,
            property_name,
            value,
            workflow_name="",
            job_name="",
        ):
            try:
                self.throw_if_undefined(
                    value,
                )

            except Exception:
                raise TypeError(
                    f"value(s) of '{property_name}' property, "
                    f"{f"of '{job_name}' job, " if job_name else ""}"
                    f"{
                        f"within '{workflow_name}' workflow, "
                        if workflow_name
                        else ""
                    }"
                    f"must not be undefined"
                ) from None

        @AbstractPluginDataManager().apply_method_decorator()
        def throw_if_invalid_workflow_property(
            self,
            property_name,
            value,
            types,
            workflow_name="",
            job_name="",
        ):
            try:
                self.throw_if_invalid_instance(
                    value,
                    types,
                )

            except Exception:
                raise TypeError(
                    f"value(s) of '{property_name}' property, "
                    f"{f"of '{job_name}' job, " if job_name else ""}"
                    f"{
                        f"within '{workflow_name}' workflow, "
                        if workflow_name
                        else ""
                    }"
                    f"must match with '{types}' type(s)"
                ) from None

        @AbstractPluginDataManager().apply_method_decorator()
        def throw_if_invalid_callable_workflow_property(
            self,
            property_name,
            value,
            workflow_name="",
            job_name="",
        ):
            try:
                self.throw_if_invalid_callable(
                    value,
                )

            except Exception:
                raise TypeError(
                    f"value(s) of '{property_name}' property, "
                    f"{f"of '{job_name}' job, " if job_name else ""}"
                    f"{
                        f"within '{workflow_name}' workflow, "
                        if workflow_name
                        else ""
                    }"
                    f"must match with 'funcntion' type(s)"
                ) from None

        @AbstractPluginDataManager().apply_method_decorator()
        def throw_if_not_collection_item_workflow_property(
            self,
            property_name,
            value,
            types,
            workflow_name="",
            job_name="",
        ):
            try:
                self.throw_if_not_collection_item(
                    value,
                    types,
                )

            except Exception:
                raise AttributeError(
                    f"value(s) within '{property_name}' property, "
                    f"{f"of '{job_name}' job, " if job_name else ""}"
                    f"{f"of '{workflow_name}' workflow, " if workflow_name else ""}"
                    f"must match with '{types}' option(s)"
                ) from None


    _WorkflowPluginDataManager = __WorkflowPluginDataManager
    _allocate = lambda: None


def WorkflowPluginDataManager():
    if _WorkflowPluginDataManager is None:
        _allocate()

    return _WorkflowPluginDataManager
