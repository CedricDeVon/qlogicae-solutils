__all__ = (
    "PluginDataManager",
)

_PluginDataManager = None
_ExternalDependencyManager = None

_ObjectMergeManager = None
_PythonModuleManager = None
_ValueCacheStorageManager = None


def _allocate():
    global _allocate
    global _PluginDataManager

    from .abstract_manager import AbstractManager

    class __PluginDataManager(AbstractManager()):
        __slots__ = (
            "_plugin_items",
        )
        def __init__(self):
            super().__init__()

            self.construct()

        def read_plugin_items(self):
            return (
                self._plugin_items
            )

        @property
        def plugin_items(self):
            return self._plugin_items

        @plugin_items.setter
        def plugin_items(self, value):
            if not isinstance(value, (tuple, list)):
                raise TypeError("")

            self._plugin_items = value

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager
                
                global _ObjectMergeManager
                global _PythonModuleManager
                global _ValueCacheStorageManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )

                _ObjectMergeManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.object_merge_manager",
                            member="ObjectMergeManager",
                            is_member_callable=True,
                        )
                )
                _PythonModuleManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.python_module_manager",
                            member="PythonModuleManager",
                            is_member_callable=True,
                        )
                )
                _ValueCacheStorageManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.value_cache_storage_manager",
                            member="ValueCacheStorageManager",
                            is_member_callable=True,
                        )
                )

            self._plugin_items = []

            return True

        def setup(
            self,
            kwargs,
        ):  
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            if "target_filesystem_paths" not in kwargs:
                kwargs["target_filesystem_paths"] = tuple()

            if "is_recursive" not in kwargs:
                kwargs["is_recursive"] = True

            if "is_export_call_enabled" not in kwargs:
                kwargs["is_export_call_enabled"] = True

            if "internal_objects" not in kwargs:
                kwargs["internal_objects"] = tuple()

            if "internal_modules" not in kwargs:
                kwargs["internal_modules"] = tuple()

            if "external_objects" not in kwargs:
                kwargs["external_objects"] = tuple()

            if "internal_data" not in kwargs:
                kwargs["internal_data"] = {}

            target_filesystem_paths = (
                kwargs.get("target_filesystem_paths", tuple()) or tuple()
            )

            if not isinstance(target_filesystem_paths, (tuple, list)):
                raise TypeError("")

            is_recursive = (
                kwargs.get("is_recursive", True)
            )
            if not isinstance(is_recursive, (bool)):
                raise TypeError("")

            is_export_call_enabled = (
                kwargs.get("is_export_call_enabled", True)
            )
            if not isinstance(is_export_call_enabled, (bool)):
                raise TypeError("")

            internal_objects = (
                kwargs.get("internal_objects", tuple()) or tuple()
            )
            if not isinstance(internal_objects, (tuple, list)):
                raise TypeError("")

            internal_modules = (
                kwargs.get("internal_modules", tuple()) or tuple()
            )
            if not isinstance(internal_modules, (tuple, list)):
                raise TypeError("")

            external_objects = (
                kwargs.get("external_objects", tuple()) or tuple()
            )
            if not isinstance(external_objects, (tuple, list)):
                raise TypeError("")

            internal_data = (
                kwargs.get("internal_data", tuple()) or tuple()
            )
            if not isinstance(internal_data, (tuple, list)):
                raise TypeError("")

            initial_data = (
                kwargs.get("initial_data", {}) or {}
            )
            if not isinstance(initial_data, (dict)):
                raise TypeError("")

            object_merge_manager = (
                _ObjectMergeManager()
                    .read_singleton()
            )
            value_cache_storage_manager = (
                _ValueCacheStorageManager()
                    .read_singleton()
            )

            external_modules = tuple()        
            if target_filesystem_paths:
                external_modules = tuple(
                    _PythonModuleManager()
                        .read_singleton()
                        .read_imported_modules(
                            target_filesystem_paths,
                            is_recursive
                        )
                )
                

            plugin_items = (
                internal_objects +
                internal_modules +
                external_objects +
                external_modules
            )
            if is_export_call_enabled:                
                temporary_plugin_items = []
                for plugin_item in plugin_items:
                    if not isinstance(plugin_item, (object)):
                        raise TypeError("")

                    export_plugin_data_values = (
                        self.export_plugin(plugin_item)
                    )
                    if isinstance(export_plugin_data_values, (tuple, list)):
                        for export_plugin_data_value in export_plugin_data_values:
                            if not isinstance(
                                export_plugin_data_value,
                                (dict)
                            ):
                                raise TypeError("")

                            temporary_plugin_items.append(
                                (plugin_item, export_plugin_data_value,)
                            )

                    else:
                        temporary_plugin_items.append(
                            (plugin_item, export_plugin_data_values,)
                        )

                plugin_items = (
                    temporary_plugin_items
                )
                
            else:
                plugin_items = [
                    (plugin_item, {},)
                    for plugin_item in plugin_items
                ]

            plugin_items.sort(
                key=(
                    lambda plugin_item: (
                        (
                            self.read_plugin_data_layer(
                                plugin_item[1]
                            )
                        )
                    )
                )
            )

            merged_plugin_export_data = (
                object_merge_manager.deep_merge(
                    value_cache_storage_manager.read_all_data(),
                    initial_data
                )
            )

            if is_export_call_enabled:
                for plugin_item in plugin_items:
                    if not isinstance(plugin_item, (tuple, list)):
                        raise TypeError("")

                    plugin_item_export_data = plugin_item[1]
                    if not isinstance(plugin_item_export_data, (dict)):
                        raise TypeError("")

                    plugin_item_export_data_key_path = (
                        plugin_item_export_data.get(
                            "root_key_path",
                            ""
                        ) or ""
                    )
                    plugin_item_export_data_value = (
                        plugin_item_export_data.get(
                            "data",
                            {}
                        ) or {}
                    )

                    plugin_item_export_data_key_path_data = {
                        plugin_item_export_data_key_path: (
                            plugin_item_export_data_value
                        )
                    }

                    if plugin_item_export_data_key_path in merged_plugin_export_data:
                        merged_plugin_export_data = (
                            object_merge_manager.deep_merge(
                                merged_plugin_export_data,
                                plugin_item_export_data_key_path_data
                            )
                        )
                    else:
                        merged_plugin_export_data[plugin_item_export_data_key_path] = (
                            plugin_item_export_data_key_path_data[plugin_item_export_data_key_path]
                        )

            if merged_plugin_export_data:
                value_cache_storage_manager.write_all_data(
                    merged_plugin_export_data
                )

            self._plugin_items = [
                plugin_item[0]
                for plugin_item in plugin_items
            ]

            return True

        def read_all_data(
            self,
            root_key_path
        ):
            if not isinstance(root_key_path, (str)):
                raise TypeError("")

            value_cache_storage_manager = (
                _ValueCacheStorageManager()
                    .read_singleton()
            )

            data = (
                value_cache_storage_manager
                    .read_one_data(
                        key_path=(root_key_path,)
                    )
            )

            return (
                data
            )

        def read_one_data(
            self,
            root_key_path,
            key_path,
        ):
            if not isinstance(root_key_path, (str)):
                raise TypeError("")

            if not isinstance(key_path, (tuple, list)):
                raise TypeError("")
            
            value_cache_storage_manager = (
                _ValueCacheStorageManager()
                    .read_singleton()
            )

            data = (
                value_cache_storage_manager
                    .read_one_data(
                        key_path=(root_key_path, *key_path,)
                    )
            )

            return (
                data
            )

        def write_all_data(
            self,
            root_key_path,
            value
        ):
            if not isinstance(root_key_path, (str)):
                raise TypeError("")

            value_cache_storage_manager = (
                _ValueCacheStorageManager()
                    .read_singleton()
            )

            result = True
            result = (
                value_cache_storage_manager
                    .write_one_data(
                        key_path=(root_key_path,),
                        value=value
                    ) and result
            )

            return (
                result
            )

        def write_one_data(
            self,
            root_key_path,
            key_path,
            value,
        ):
            if not isinstance(root_key_path, (str)):
                raise TypeError("")

            if not isinstance(key_path, (tuple, list)):
                raise TypeError("")
            
            value_cache_storage_manager = (
                _ValueCacheStorageManager()
                    .read_singleton()
            )

            result = True
            result = (
                value_cache_storage_manager
                    .write_one_data(
                        key_path=(root_key_path, *key_path,),
                        value=value
                    ) and result
            )

            return (
                result
            )

        def remove_one_data(
            self,
            root_key_path,
            key_path,
        ):
            if not isinstance(root_key_path, (str)):
                raise TypeError("")

            if not isinstance(key_path, (tuple, list)):
                raise TypeError("")
            
            value_cache_storage_manager = (
                _ValueCacheStorageManager()
                    .read_singleton()
            )

            result = True
            result = (
                value_cache_storage_manager
                    .remove_one_data(
                        key_path=(root_key_path, *key_path,),
                    ) and result
            )

            return (
                result
            )

        def remove_all_data(
            self,
            root_key_path,
        ):
            if not isinstance(root_key_path, (str)):
                raise TypeError("")

            value_cache_storage_manager = (
                _ValueCacheStorageManager()
                    .read_singleton()
            )

            result = True
            result = (
                value_cache_storage_manager
                    .remove_one_data(
                        key_path=(root_key_path,),
                    ) and result
            )

            return (
                result
            )

        def read_plugin_data_layer(self, plugin_item):
            if not isinstance(plugin_item, (dict)):
                raise TypeError("")

            return (
                plugin_item.get(
                    "layer",
                    0
                ) or 0
            )

        def setup_plugin_data_kwargs(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            if "layer" not in kwargs:
                kwargs["layer"] = 0

            if "root_key_path" not in kwargs:
                kwargs["root_key_path"] = ""

            if "data" not in kwargs:
                kwargs["data"] = {}

            if "is_default_data_enabled" not in kwargs:
                kwargs["is_default_data_enabled"] = True

            if "default_data" not in kwargs:
                if kwargs["is_default_data_enabled"]:
                    kwargs["default_data"] = {
                        "callbacks": {
                            "on_pre_export": None,
                            "on_post_export": None,
                            "on_pre_setup": None,
                            "on_post_setup": None,
                            "on_pre_run": None,
                            "on_post_run": None,
                            "on_pre_shutdown": None,
                            "on_post_shutdown": None,
                        },
                    }

                else:
                    kwargs["default_data"] = {}

            return kwargs

        def setup_plugin_data(
            self,
            kwargs
        ):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            kwargs = (
                self.setup_plugin_data_kwargs(
                    kwargs
                )
            )
            layer = (
                kwargs.get(
                    "layer",
                )
            )
            root_key_path = (
                kwargs.get(
                    "root_key_path",
                )
            )
            data = (
                kwargs.get(
                    "data",
                )
            )
            is_default_data_enabled = (
                kwargs.get(
                    "is_default_data_enabled",
                )
            )
            default_data = (
                kwargs.get(
                    "default_data",
                )
            )

            result = {
                "root_key_path": root_key_path,
                "layer": layer,
                "data": {
                    **default_data,
                    **data
                },
            }

            return result

        def export_plugin(
            self,
            plugin_item,
        ):
            if not plugin_item:
                raise TypeError("")

            result = True
            plugin_method = (
                getattr(
                    plugin_item,
                    "export_plugin"
                ) or None
            )
            if plugin_method:
                if not callable(plugin_method):
                    raise TypeError("")
                
                result = (
                    plugin_method()
                )                

            return (
                result
            )


    _PluginDataManager = __PluginDataManager
    _allocate = lambda: None


def PluginDataManager():
    if _PluginDataManager is None:
        _allocate()

    return _PluginDataManager

# PluginDataManager()
