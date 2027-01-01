__all__ = (
    "FilesystemTemplatePluginDataManager",
)

_FilesystemTemplatePluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _FilesystemTemplatePluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __FilesystemTemplatePluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()

        def __init__(self):
            super().__init__({
                "sub_root_key_path": "filesystem_template"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "groups": {},
                        "projects": {},
                        "options": {
                            "is_enabled": True,
                            "cleanup": {
                                "is_pre_enabled": True,
                                "is_post_enabled": True,
                            },
                            "root_input_filesystem_path": "root_input_folder",
                            "intermediate_filesystem_path": "intermediate_folder"
                        }
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_groups(self):
            value = (
                self.read_one_data(
                    ("groups",),
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_projects(self):
            value = (
                self.read_one_data(
                    ("projects",),
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_options(self):
            value = (
                self.read_one_data(
                    ("options",),
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value


    _FilesystemTemplatePluginDataManager = __FilesystemTemplatePluginDataManager
    _allocate = lambda: None


def FilesystemTemplatePluginDataManager():
    if _FilesystemTemplatePluginDataManager is None:
        _allocate()

    return _FilesystemTemplatePluginDataManager
