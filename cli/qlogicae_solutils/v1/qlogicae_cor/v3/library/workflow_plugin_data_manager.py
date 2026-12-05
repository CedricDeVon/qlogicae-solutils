__all__ = (
    "WorkflowPluginDataManager",
)

_WorkflowPluginDataManager = None
_ImportManager = None
_FilesystemNavigationPluginDataManager = None

_TextEncodingPluginDataManager = None


def _allocate():
    global _allocate
    global _WorkflowPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __WorkflowPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "workflow"
            })

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _TextEncodingPluginDataManager
                global _FilesystemNavigationPluginDataManager

                _ImportManager = (
                    ImportManager()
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

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "selection": {},
                    }
                })
            )

        def read_selection(self):
            value = (
                self.read_one_data(
                    ("selection",),
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value

        def write_selection(self, value):
            self.throw_if_invalid_instance(value, (dict))

            return (
                self.write_one_data(
                    ("selection",),
                    value
                )
            )

        def read_property(self, data, property_name):
            self.throw_if_invalid_instance(data, (dict))
            self.throw_if_invalid_instance(property_name, (str))

            match property_name:
                case "workflow":
                    return (
                        data.get("workflowp_mana", {}) or {}
                    )

                case "macros":
                    return (
                        data.get("macros", {}) or {}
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
                        text_encoding_plugin_data_manager = (
                            _TextEncodingPluginDataManager()
                                .read_singleton()
                        )
                        data = (
                            text_encoding_plugin_data_manager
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
                        filesystem_navigation_plugin_data_manager = (
                            _FilesystemNavigationPluginDataManager()
                                .read_singleton()
                        )
                        data = (
                            filesystem_navigation_plugin_data_manager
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


    _WorkflowPluginDataManager = __WorkflowPluginDataManager
    _allocate = lambda: None


def WorkflowPluginDataManager():
    if _WorkflowPluginDataManager is None:
        _allocate()

    return _WorkflowPluginDataManager
