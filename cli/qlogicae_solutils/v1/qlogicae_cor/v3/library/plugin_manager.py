__all__ = (
    "PluginManager",
)

_PluginManager = None
_ImportManager = None

_pathlib = None
_PluginDataManager = None
_FilesystemNavigationPluginDataManager = None


def _allocate():
    global _allocate
    global _PluginManager

    from .abstract_manager import AbstractManager

    class __PluginManager(AbstractManager()):
        __slots__ = (
            "_is_registered_plugin_check_enabled",
            "_registered_plugins_on_setup",
            "_registered_plugins_on_run",
            "_registered_plugins_on_shutdown",
        )

        @property
        @AbstractManager().apply_method_decorator()
        def is_registered_plugin_check_enabled(self):
            return self._is_registered_plugin_check_enabled

        @is_registered_plugin_check_enabled.setter
        @AbstractManager().apply_method_decorator()
        def is_registered_plugin_check_enabled(self, value):
            self.throw_if_invalid_instance(value, (bool))

            self._is_registered_plugin_check_enabled = value

        @property
        @AbstractManager().apply_method_decorator()
        def registered_plugins_on_setup(self):
            return self._registered_plugins_on_setup

        @registered_plugins_on_setup.setter
        @AbstractManager().apply_method_decorator()
        def registered_plugins_on_setup(self, value):
            self.throw_if_invalid_instance(value, (set))

            self._registered_plugins_on_setup = value

        @property
        @AbstractManager().apply_method_decorator()
        def registered_plugins_on_run(self):
            return self._registered_plugins_on_run

        @registered_plugins_on_run.setter
        @AbstractManager().apply_method_decorator()
        def registered_plugins_on_run(self, value):
            self.throw_if_invalid_instance(value, (set))

            self._registered_plugins_on_run = value

        @property
        @AbstractManager().apply_method_decorator()
        def registered_plugins_on_shutdown(self):
            return self._registered_plugins_on_shutdown

        @registered_plugins_on_shutdown.setter
        @AbstractManager().apply_method_decorator()
        def registered_plugins_on_shutdown(self, value):
            self.throw_if_invalid_instance(value, (set))

            self._registered_plugins_on_shutdown = value

        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _pathlib
                global _PluginDataManager
                global _FilesystemNavigationPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib",
                    )
                )
                _PluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.plugin_data_manager",
                            member="PluginDataManager",
                            is_member_callable=True,
                        )
                )
                _FilesystemNavigationPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.filesystem_navigation_plugin_data_manager",
                        member="FilesystemNavigationPluginDataManager",
                        is_member_callable=True,
                    )
                )

            self._is_registered_plugin_check_enabled = True
            self._registered_plugins_on_setup = set()
            self._registered_plugins_on_run = set()
            self._registered_plugins_on_shutdown = set()

            return True

        @AbstractManager().apply_method_decorator()
        def read_is_registered_plugin_check_enabled(self):
            return self._is_registered_plugin_check_enabled

        @AbstractManager().apply_method_decorator()
        def read_registered_plugins_on_setup(self):
            return self._registered_plugins_on_setup

        @AbstractManager().apply_method_decorator()
        def read_registered_plugins_on_run(self):
            return self._registered_plugins_on_run

        @AbstractManager().apply_method_decorator()
        def read_registered_plugins_on_shutdown(self):
            return self._registered_plugins_on_shutdown

        @AbstractManager().apply_method_decorator()
        def run(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

            result = True
            result = (
                self.export_plugins(
                    kwargs
                ) and result
            )
            if not result:
                return result

            is_registered_plugin_check_enabled = (
                kwargs.get("is_registered_plugin_check_enabled", True)
            )
            self.throw_if_invalid_instance(is_registered_plugin_check_enabled, (bool))

            self._is_registered_plugin_check_enabled = (
                is_registered_plugin_check_enabled
            )

            is_setup_enabled = (
                kwargs.get("is_setup_enabled", True)
            )
            self.throw_if_invalid_instance(is_setup_enabled, (bool))

            is_run_enabled = (
                kwargs.get("is_run_enabled", True)
            )
            self.throw_if_invalid_instance(is_run_enabled, (bool))

            is_shutdown_enabled = (
                kwargs.get("is_shutdown_enabled", True)
            )
            self.throw_if_invalid_instance(is_shutdown_enabled, (bool))

            if is_setup_enabled:
                result = (
                    self.setup_plugins() and result
                )

            if is_run_enabled:
                result = (
                    self.run_plugins() and result
                )

            if is_shutdown_enabled:
                result = (
                    self.shutdown_plugins() and result
                )

            return result

        @AbstractManager().apply_method_decorator()
        def export_plugins(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

            kwargs = (
                self.write_export_plugin_kwargs(
                    kwargs
                )
            )

            plugin_data_manager = (
                _PluginDataManager()
                    .read_singleton()
            )

            plugin_data_manager.setup(
                kwargs
            )

            plugin_items = (
                plugin_data_manager
                    .plugin_items
            )

            return plugin_items

        @AbstractManager().apply_method_decorator()
        def write_export_plugin_kwargs(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

            filesystem_navigation_plugin_data_manager = (
                _FilesystemNavigationPluginDataManager()
                    .read_singleton()
            )
            entry_executing_script_filesystem_path = (
                _pathlib().Path(
                    filesystem_navigation_plugin_data_manager
                        .read_entry_executing_script_filesystem_path()
                )
            )

            internal_target_filesystem_paths = (
                kwargs.get(
                    "internal_target_filesystem_paths",
                    tuple()
                ) or tuple()
            )
            internal_target_filesystem_paths = (
                entry_executing_script_filesystem_path /
                    internal_target_filesystem_path
                for internal_target_filesystem_path
                in internal_target_filesystem_paths
            )

            external_target_filesystem_paths = (
                kwargs.get(
                    "external_target_filesystem_paths",
                    tuple()
                ) or tuple()
            )

            kwargs["target_filesystem_paths"] = (
                *internal_target_filesystem_paths,
                *external_target_filesystem_paths,
            )
            kwargs["internal_objects"] = (
                self.setup_plugin_objects(
                    kwargs.get("internal_object_import_data", tuple()) or tuple()
                )
            )
            kwargs["external_objects"] = (
                self.setup_plugin_objects(
                    kwargs.get("external_object_import_data", tuple()) or tuple()
                )
            )

            return kwargs

        @AbstractManager().apply_method_decorator()
        def setup_plugins(self):
            return (
                self.run_method_plugins(
                    self.setup_plugin
                )
            )

        @AbstractManager().apply_method_decorator()
        def run_plugins(self):
            return (
                self.run_method_plugins(
                    self.run_plugin
                )
            )

        @AbstractManager().apply_method_decorator()
        def shutdown_plugins(self):
            return (
                self.run_method_plugins(
                    self.shutdown_plugin,
                    is_reversed=True,
                )
            )

        @AbstractManager().apply_method_decorator()
        def run_method_plugins(
            self,
            callback,
            is_reversed=False,
        ):
            self.throw_if_invalid_callable(callback)
            self.throw_if_invalid_instance(is_reversed, (bool))

            plugin_data_manager = (
                _PluginDataManager().read_singleton()
            )
            plugin_items = (
                plugin_data_manager
                    .read_plugin_items()
            )
            if not plugin_items:
                return True

            result = True
            plugin_items = (
                reversed(plugin_items)
                if is_reversed
                else plugin_items
            )

            for plugin_item in plugin_items:
                self.throw_if_undefined(plugin_item)

                result = (
                    callback(
                        plugin_item
                    ) and result
                )

            return result

        @AbstractManager().apply_method_decorator()
        def setup_plugin(
            self,
            plugin_item,
        ):
            self.throw_if_undefined(plugin_item)

            self.run_optional_registered_plugin_check(
                plugin_item,
                "on_setup_plugin",
                "read_required_plugins_before_on_setup",
                self._registered_plugins_on_setup
            )

            return (
                self.run_optional_plugin_method(
                    plugin_item,
                    "setup_plugin",
                )
            )

        @AbstractManager().apply_method_decorator()
        def run_plugin(
            self,
            plugin_item,
        ):
            self.throw_if_undefined(plugin_item)

            self.run_optional_registered_plugin_check(
                plugin_item,
                "on_run_plugin",
                "read_required_plugins_before_on_run",
                self._registered_plugins_on_run
            )

            return (
                self.run_optional_plugin_method(
                    plugin_item,
                    "run_plugin",
                )
            )

        @AbstractManager().apply_method_decorator()
        def shutdown_plugin(
            self,
            plugin_item,
        ):
            self.throw_if_undefined(plugin_item)

            self.run_optional_registered_plugin_check(
                plugin_item,
                "on_shutdown_plugin",
                "read_required_plugins_before_on_shutdown",
                self._registered_plugins_on_shutdown
            )

            return (
                self.run_optional_plugin_method(
                    plugin_item,
                    "shutdown_plugin",
                )
            )

        @AbstractManager().apply_method_decorator()
        def run_optional_registered_plugin_check(
            self,
            plugin_item,
            check_name,
            method_name_2,
            registered_plugins,
        ):
            self.throw_if_undefined(plugin_item)
            self.throw_if_invalid_instance(method_name_2, (str))

            plugin_method_1 = (
                getattr(
                    plugin_item,
                    "read_is_plugin_requirement_check_enabled",
                    None
                ) or None
            )
            plugin_method_2 = (
                getattr(
                    plugin_item,
                    method_name_2,
                    None
                ) or None
            )
            plugin_method_3 = (
                getattr(
                    plugin_item,
                    "read_name",
                    None
                ) or None
            )

            if (
                not plugin_method_1 or
                not plugin_method_2 or
                not plugin_method_3
            ):
                return True

            is_plugin_requirement_check_enabled = (
                plugin_method_1()
            )
            if (
                self._is_registered_plugin_check_enabled or
                is_plugin_requirement_check_enabled
            ):
                required_plugins = (
                    plugin_method_2()
                )
                plugin_name = (
                    plugin_method_3()
                )

                self.throw_if_invalid(
                    required_plugins
                        .issubset(
                            registered_plugins
                        ),
                    f"plugin '{plugin_name}' requires "
                    f"'{required_plugins}' plugin(s) before "
                    f"'{check_name}()' execution"
                )

                if plugin_name:
                    registered_plugins.add(
                        plugin_name
                    )

            return True

        @AbstractManager().apply_method_decorator()
        def run_optional_plugin_method(
            self,
            plugin_item,
            method_name,
        ):
            self.throw_if_undefined(plugin_item)
            self.throw_if_invalid_instance(method_name, (str))

            result = True
            plugin_method = (
                getattr(
                    plugin_item,
                    method_name,
                    None
                ) or None
            )

            if plugin_method:
                self.throw_if_invalid_callable(plugin_method)

                result = (
                    plugin_method() and result
                )

            return (
                result
            )

        @AbstractManager().apply_method_decorator()
        def setup_plugin_objects(self, targets):
            self.throw_if_invalid_instance(targets, (tuple, list))

            if not targets:
                return tuple()

            external_dependency_manager = (
                _ImportManager()
                    .read_singleton()
            )

            plugin_batch = []
            for target in targets:
                self.throw_if_invalid_instance(target, (dict))
                self.throw_if_undefined(target)

                path = (
                    target.get(
                        "path",
                        ""
                    ) or ""
                )
                self.throw_if_invalid_instance(path, (str))
                self.throw_if_undefined(path)

                member = (
                    target.get(
                        "member",
                        ""
                    ) or ""
                )
                self.throw_if_invalid_instance(member, (str))
                self.throw_if_undefined(member)

                is_member_callable = (
                    target.get(
                        "is_member_callable",
                        True
                    )
                )
                self.throw_if_invalid_instance(is_member_callable, (bool))

                plugin_manager = (
                    external_dependency_manager.import_module(
                        path=path,
                        member=member,
                        is_member_callable=is_member_callable,
                    )
                )

                if is_member_callable:
                    plugin_manager = (
                        plugin_manager()
                    )

                plugin_batch.append(
                    plugin_manager
                        .read_singleton()
                )

            return (
                tuple(plugin_batch)
            )



    _PluginManager = __PluginManager
    _allocate = lambda: None


def PluginManager():
    if _PluginManager is None:
        _allocate()

    return _PluginManager

# PluginManager()

