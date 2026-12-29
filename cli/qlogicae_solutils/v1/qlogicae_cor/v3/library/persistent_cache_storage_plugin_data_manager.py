__all__ = (
    "PersistentCacheStoragePluginDataManager",
)

_ImportManager = None
_PersistentCacheStoragePluginDataManager = None

_TextEncodingPluginDataManager = None


def _allocate():
    global _allocate
    global _PersistentCacheStoragePluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __PersistentCacheStoragePluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "persistent_cache_storage"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _TextEncodingPluginDataManager

                _ImportManager = (
                    ImportManager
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
            text_encoding_plugin_data_manager = (
                _TextEncodingPluginDataManager()
                    .read_singleton()
            )

            return (
                self.base_setup_plugin_data({
                    "data": {
                        "root": {
                            "database_path": "data.db",
                            "create_missing": True,
                            "lifespan_in_seconds": 0.0,
                            "file_mode": 0o600,
                            "key_encoding": (
                                text_encoding_plugin_data_manager
                                    .read_selected_encoding_type()
                            ),
                            "auto_remove_expired": True,
                            "auto_remove_invalid": True,
                            "sync_on_write": False,
                        },
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_root_properties(self):
            value = (
                self.read_one_data(
                    ("root",),
                ) or {}
            )
            self.throw_if_invalid_instance(value, (dict))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_root_database_path(self):
            value = (
                self.read_one_data(
                    ("root", "database_path",),
                ) or "data.db"
            )
            self.throw_if_invalid_instance(value, (str))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_root_create_missing(self):
            value = (
                self.read_one_data(
                    ("root", "create_missing",),
                )
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_root_lifespan_in_seconds(self):
            value = (
                self.read_one_data(
                    ("root", "lifespan_in_seconds",),
                ) or 0.0
            )
            self.throw_if_invalid_instance(value, (int, float))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_root_file_mode(self):
            value = (
                self.read_one_data(
                    ("root", "file_mode",),
                ) or 0o600
            )
            self.throw_if_invalid_instance(value, (int))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_root_key_encoding(self):
            text_encoding_plugin_data_manager = (
                _TextEncodingPluginDataManager()
                    .read_singleton()
            )

            value = (
                self.read_one_data(
                    ("root", "key_encoding",),
                ) or (
                    text_encoding_plugin_data_manager
                        .read_selected_encoding_type()
                )
            )
            self.throw_if_invalid_instance(value, (str))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_root_auto_remove_expired(self):
            value = (
                self.read_one_data(
                    ("root", "auto_remove_expired",),
                ) or True
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_root_auto_remove_invalid(self):
            value = (
                self.read_one_data(
                    ("root", "auto_remove_invalid",),
                ) or True
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_root_sync_on_write(self):
            value = (
                self.read_one_data(
                    ("root", "sync_on_write",),
                ) or False
            )
            self.throw_if_invalid_instance(value, (bool))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_root_properties(self, value):
            self.throw_if_invalid_instance(value, (dict))

            return (
                self.write_one_data(
                    ("root",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_root_database_path(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("root", "database_path",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_root_create_missing(self, value):
            self.throw_if_invalid_instance(value, (bool))

            return (
                self.write_one_data(
                    ("root", "create_missing",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_root_lifespan_in_seconds(self, value):
            self.throw_if_invalid_instance(value, (float, int))

            return (
                self.write_one_data(
                    ("root", "lifespan_in_seconds",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_root_file_mode(self, value):
            self.throw_if_invalid_instance(value, (int))

            return (
                self.write_one_data(
                    ("root", "file_mode",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_root_key_encoding(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("root", "key_encoding",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_root_auto_remove_expired(self, value):
            self.throw_if_invalid_instance(value, (bool))

            return (
                self.write_one_data(
                    ("root", "auto_remove_expired",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_root_auto_remove_invalid(self, value):
            self.throw_if_invalid_instance(value, (bool))

            return (
                self.write_one_data(
                    ("root", "auto_remove_invalid",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_root_sync_on_write(self, value):
            self.throw_if_invalid_instance(value, (bool))

            return (
                self.write_one_data(
                    ("root", "sync_on_write",),
                    value
                )
            )


    _PersistentCacheStoragePluginDataManager = __PersistentCacheStoragePluginDataManager
    _allocate = lambda: None


def PersistentCacheStoragePluginDataManager():
    if _PersistentCacheStoragePluginDataManager is None:
        _allocate()

    return _PersistentCacheStoragePluginDataManager


