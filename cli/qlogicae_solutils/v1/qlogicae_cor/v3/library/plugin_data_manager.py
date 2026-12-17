__all__ = (
    "PluginDataManager",
)

_PluginDataManager = None
_ImportManager = None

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


        @AbstractManager().apply_method_decorator()
        def read_plugin_items(self):
            return (
                self._plugin_items
            )


        @property
        @AbstractManager().apply_method_decorator()
        def plugin_items(self):
            return self._plugin_items


        @plugin_items.setter
        @AbstractManager().apply_method_decorator()
        def plugin_items(self, value):
            self.throw_if_invalid_instance(value, (tuple, list))
            
            self._plugin_items = value


        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _ObjectMergeManager
                global _PythonModuleManager
                global _ValueCacheStorageManager

                _ImportManager = (
                    ImportManager
                )

                _ObjectMergeManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.object_merge_manager",
                            member="ObjectMergeManager",
                            is_member_callable=True,
                        )
                )
                _PythonModuleManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.python_module_manager",
                            member="PythonModuleManager",
                            is_member_callable=True,
                        )
                )
                _ValueCacheStorageManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.value_cache_storage_manager",
                            member="ValueCacheStorageManager",
                            is_member_callable=True,
                        )
                )

            self._plugin_items = []

            return True


        @AbstractManager().apply_method_decorator()
        def setup(
            self,
            kwargs,
        ):
            self.throw_if_invalid_instance(kwargs, (dict))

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

            self.throw_if_invalid_instance(target_filesystem_paths, (tuple, list))

            is_recursive = (
                kwargs.get("is_recursive", True)
            )
            self.throw_if_invalid_instance(is_recursive, (bool))

            is_export_call_enabled = (
                kwargs.get("is_export_call_enabled", True)
            )
            self.throw_if_invalid_instance(is_export_call_enabled, (bool))

            internal_objects = (
                kwargs.get("internal_objects", tuple()) or tuple()
            )
            self.throw_if_invalid_instance(internal_objects, (tuple, list))

            internal_modules = (
                kwargs.get("internal_modules", tuple()) or tuple()
            )
            self.throw_if_invalid_instance(internal_modules, (tuple, list))

            external_objects = (
                kwargs.get("external_objects", tuple()) or tuple()
            )
            self.throw_if_invalid_instance(external_objects, (tuple, list))

            internal_data = (
                kwargs.get("internal_data", tuple()) or tuple()
            )
            self.throw_if_invalid_instance(internal_data, (tuple, list))

            initial_data = (
                kwargs.get("initial_data", {}) or {}
            )
            self.throw_if_invalid_instance(initial_data, (dict))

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
                    self.throw_if_invalid_instance(plugin_item, (object))

                    export_plugin_data_values = (
                        self.export_plugin(plugin_item)
                    )
                    if isinstance(export_plugin_data_values, (tuple, list)):
                        for export_plugin_data_value in export_plugin_data_values:
                            self.throw_if_invalid_instance(
                                export_plugin_data_value,
                                (dict)
                            )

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

                            self.read_plugin_data_layer(
                                plugin_item[1]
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
                    self.throw_if_invalid_instance(plugin_item, (tuple, list))

                    plugin_item_export_data = plugin_item[1]
                    self.throw_if_invalid_instance(plugin_item_export_data, (dict))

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


        @AbstractManager().apply_method_decorator()
        def read_all_data(
            self,
            root_key_path
        ):
            self.throw_if_invalid_instance(root_key_path, (str))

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


        @AbstractManager().apply_method_decorator()
        def read_one_data(
            self,
            root_key_path,
            key_path,
        ):
            self.throw_if_invalid_instance(root_key_path, (str))
            self.throw_if_invalid_instance(key_path, (tuple, list))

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


        @AbstractManager().apply_method_decorator()
        def write_all_data(
            self,
            root_key_path,
            value
        ):
            self.throw_if_invalid_instance(root_key_path, (str))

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


        @AbstractManager().apply_method_decorator()
        def write_one_data(
            self,
            root_key_path,
            key_path,
            value,
        ):
            self.throw_if_invalid_instance(root_key_path, (str))
            self.throw_if_invalid_instance(key_path, (tuple, list))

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


        @AbstractManager().apply_method_decorator()
        def remove_one_data(
            self,
            root_key_path,
            key_path,
        ):
            self.throw_if_invalid_instance(root_key_path, (str))
            self.throw_if_invalid_instance(key_path, (tuple, list))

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


        @AbstractManager().apply_method_decorator()
        def remove_all_data(
            self,
            root_key_path,
        ):
            self.throw_if_invalid_instance(root_key_path, (str))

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


        @AbstractManager().apply_method_decorator()
        def read_plugin_data_layer(self, plugin_item):
            self.throw_if_invalid_instance(plugin_item, (dict))

            return (
                plugin_item.get(
                    "layer",
                    0
                ) or 0
            )


        @AbstractManager().apply_method_decorator()
        def setup_plugin_data_kwargs(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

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


        @AbstractManager().apply_method_decorator()
        def setup_plugin_data(
            self,
            kwargs
        ):
            self.throw_if_invalid_instance(kwargs, (dict))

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


        @AbstractManager().apply_method_decorator()
        def export_plugin(
            self,
            plugin_item,
        ):
            if not plugin_item:
                raise TypeError("")

            result = True
            plugin_method = (
                plugin_item.export_plugin or None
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
