__all__ = (
    "FilesystemMetadataPluginDataManager",
)

_FilesystemMetadataPluginDataManager = None


def _allocate():
    global _allocate
    global _FilesystemMetadataPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __FilesystemMetadataPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "filesystem_metadata"
            })

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "properties": {
                            "path",
                            "name",
                            "type",
                            "size",
                            "permissions",
                            "mode",
                            "owner_id",
                            "group_id",
                            "hard_links",
                            "device_id",
                            "inode",
                            "created_at",
                            "changed_at",
                            "modified_at",
                            "accessed_at",
                        },
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_properties(self):
            value = (
                self.read_one_data(
                    ("properties",),
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value


    _FilesystemMetadataPluginDataManager = __FilesystemMetadataPluginDataManager
    _allocate = lambda: None


def FilesystemMetadataPluginDataManager():
    if _FilesystemMetadataPluginDataManager is None:
        _allocate()

    return _FilesystemMetadataPluginDataManager
