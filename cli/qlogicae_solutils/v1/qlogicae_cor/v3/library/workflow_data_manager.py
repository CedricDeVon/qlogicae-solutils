__all__ = (
    "WorkflowDataManager",
)

_WorkflowDataManager = None
_ExternalDependencyManager = None
_FilesystemNavigationDataManager = None

_TextEncodingDataManager = None


def _allocate():
    global _allocate
    global _WorkflowDataManager

    from .base_data_manager import BaseDataManager

    class __WorkflowDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "workflow"
            })

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _TextEncodingDataManager
                global _FilesystemNavigationDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _FilesystemNavigationDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_navigation_data_manager",
                            member="FilesystemNavigationDataManager",
                            is_member_callable=True,
                        )
                )
                _TextEncodingDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.text_encoding_data_manager",
                            member="TextEncodingDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "selection": {},
                    }
                })
            )

        def read_selection(self):
            return (
                self.read_one_data(
                    ("selection",),
                ) or {}
            )

        def write_selection(self, value):
            return (
                self.write_one_data(
                    ("selection",),
                    value
                )
            )

        def read_property(self, data, property_name):
            if not isinstance(data, (dict)):
                raise ValueError("")

            if not isinstance(property_name, (str)):
                raise ValueError("")

            match property_name:
                case "workflow":
                    return (
                        data.get("workflowp_mana", {}) or {}
                    )


                case "is_enabled":
                    return (
                        data.get("is_enabled", True)
                    )

                case "is_failure_optional":
                    return (
                        data.get("is_failure_optional", False)
                    )

                case "platforms_included":
                    return (
                        data.get("platforms_included", set()) or set()
                    )

                case "platforms_excluded":
                    return (
                        data.get("platforms_excluded", set()) or set()
                    )

                case "successful_return_codes":
                    return (
                        data.get("successful_return_codes", { 0 }) or { 0 }
                    )

                case "unsuccessful_return_codes":
                    return (
                        data.get("unsuccessful_return_codes", set()) or set()
                    )

                case "process_type":
                    return (
                        data.get("process_type", "subprocess") or "subprocess"
                    )

                case "encoding_type":
                    data = (
                        data.get("encoding_type")
                    )
                    if not data:
                        text_encoding_data_manager = (
                            _TextEncodingDataManager()
                                .read_singleton()
                        )
                        data = (
                            text_encoding_data_manager
                                .read_selected_encoding_type()
                        )

                    return (
                         data
                    )

                case "is_output_visible":
                    return (
                        data.get("is_output_visible", True)
                    )

                case "is_output_capturable":
                    return (
                        data.get("is_output_capturable", False)
                    )

                case "delay":
                    return (
                        data.get("delay", 0) or 0
                    )

                case "selection":
                    return (
                        data.get("selection", {}) or {}
                    )

                case "filesystem_path":
                    data = (
                        data.get(
                            "filesystem_path",
                        )
                    )
                    if not data:
                        filesystem_navigation_data_manager = (
                            _FilesystemNavigationDataManager()
                                .read_singleton()
                        )
                        data = (
                            filesystem_navigation_data_manager
                                .read_current_executing_filesystem_path()
                        )

                    return (
                        data
                    )

                case "jobs":
                    return (
                        data.get("jobs", tuple()) or tuple()
                    )

                case "run":
                    return (
                        data.get("run", "") or ""
                    )

                case "arguments":
                    return (
                        data.get("arguments", {}) or {}
                    )

                case "args":
                    return (
                        data.get("args", tuple()) or tuple()
                    )

                case "kwargs":
                    return (
                        data.get("kwargs", {}) or {}
                    )

                case _:
                    raise AttributeError(
                        f"workflow property '{property_name}' does not exist"
                    )


    _WorkflowDataManager = __WorkflowDataManager
    _allocate = lambda: None


def WorkflowDataManager():
    if _WorkflowDataManager is None:
        _allocate()

    return _WorkflowDataManager
