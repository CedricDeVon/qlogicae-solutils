__all__ = (
    "BasePluginManager",
)

_BasePluginManager = None

def _allocate():
    global _allocate
    global _BasePluginManager

    from .abstract_manager import AbstractManager

    class __BasePluginManager(AbstractManager()):
        __slots__ = (
            "_name",
            "_data_manager",
            "_is_plugin_requirement_check_enabled",
            "_required_plugins_before_on_setup",
            "_required_plugins_before_on_run",
            "_required_plugins_before_on_shutdown",
        )

        @property
        def name(self):
            return self._name

        @name.setter
        def name(self, value):
            if not isinstance(value, (str)):
                raise TypeError("")

            self._name = value

        @property
        def data_manager(self):
            return self._data_manager

        @data_manager.setter
        def data_manager(self, value):
            if not isinstance(value, (object)):
                raise TypeError("")

            self._data_manager = value

        @property
        def is_plugin_requirement_check_enabled(self):
            return self._is_plugin_requirement_check_enabled

        @is_plugin_requirement_check_enabled.setter
        def is_plugin_requirement_check_enabled(self, value):
            if not isinstance(value, (set)):
                raise TypeError("")

            self._is_plugin_requirement_check_enabled = value

        @property
        def required_plugins_before_on_setup(self):
            return self._required_plugins_before_on_setup

        @required_plugins_before_on_setup.setter
        def required_plugins_before_on_setup(self, value):
            if not isinstance(value, (set)):
                raise TypeError("")

            self._required_plugins_before_on_setup = value

        @property
        def required_plugins_before_on_run(self):
            return self._required_plugins_before_on_run

        @required_plugins_before_on_run.setter
        def required_plugins_before_on_run(self, value):
            if not isinstance(value, (set)):
                raise TypeError("")

            self._required_plugins_before_on_run = value

        @property
        def required_plugins_before_on_shutdown(self):
            return self._required_plugins_before_on_shutdown

        @required_plugins_before_on_shutdown.setter
        def required_plugins_before_on_shutdown(self, value):
            if not isinstance(value, (set)):
                raise TypeError("")

            self._required_plugins_before_on_shutdown = value

        def __init__(self):
            super().__init__()

        def base_construct(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            kwargs = (
                self.write_base_construct_kwargs(
                    kwargs
                )
            )

            data_manager = (
                kwargs.get(
                    "data_manager",
                )
            )
            if not isinstance(data_manager, (object)):
                raise TypeError("")

            name = (
                kwargs.get(
                    "name",
                )
            )
            if not isinstance(name, (str)):
                raise TypeError("")

            is_plugin_requirement_check_enabled = (
                kwargs.get(
                    "is_plugin_requirement_check_enabled",
                )
            )
            if not isinstance(is_plugin_requirement_check_enabled, (bool)):
                raise TypeError("")

            required_plugins_before_on_setup = (
                kwargs.get(
                    "required_plugins_before_on_setup",
                )
            )
            if not isinstance(required_plugins_before_on_setup, (set)):
                raise TypeError("")

            required_plugins_before_on_run = (
                kwargs.get(
                    "required_plugins_before_on_run",
                )
            )
            if not isinstance(required_plugins_before_on_run, (set)):
                raise TypeError("")

            required_plugins_before_on_shutdown = (
                kwargs.get(
                    "required_plugins_before_on_shutdown",
                )
            )
            if not isinstance(required_plugins_before_on_shutdown, (set)):
                raise TypeError("")

            self._data_manager = (
                data_manager
            )
            self._name = (
                name
            )
            self._is_plugin_requirement_check_enabled = (
                is_plugin_requirement_check_enabled
            )
            self._required_plugins_before_on_setup = (
                required_plugins_before_on_setup
            )
            self._required_plugins_before_on_run = (
                required_plugins_before_on_run
            )
            self._required_plugins_before_on_shutdown = (
                required_plugins_before_on_shutdown
            )

            return True

        def write_base_construct_kwargs(self, kwargs):
            if "data_manager" not in kwargs:
                kwargs["data_manager"] = None
            
            if "name" not in kwargs:
                kwargs["name"] = (
                    kwargs["data_manager"]()
                        .read_singleton()
                        .read_root_key_path()
                )
            
            if "is_plugin_requirement_check_enabled" not in kwargs:
                kwargs["is_plugin_requirement_check_enabled"] = True

            if "required_plugins_before_on_setup" not in kwargs:
                kwargs["required_plugins_before_on_setup"] = set()
            
            if "required_plugins_before_on_run" not in kwargs:
                kwargs["required_plugins_before_on_run"] = set()
            
            if "required_plugins_before_on_shutdown" not in kwargs:
                kwargs["required_plugins_before_on_shutdown"] = set()
            
            return kwargs

        def read_name(self):
            return self._name

        def read_data_manager(self):
            return self._data_manager

        def read_is_plugin_requirement_check_enabled(self):
            return self._is_plugin_requirement_check_enabled

        def read_required_plugins_before_on_setup(self):
            return self._required_plugins_before_on_setup

        def read_required_plugins_before_on_run(self):
            return self._required_plugins_before_on_run

        def read_required_plugins_before_on_shutdown(self):
            return self._required_plugins_before_on_shutdown

        def export_plugin(self):
            if not self._data_manager:
                raise TypeError("")

            data_manager = (
                self._data_manager()
                    .read_singleton()
            )

            on_pre_export = (
                data_manager.read_callback(
                    "on_pre_export"
                )
            )
            if callable(on_pre_export):
                on_pre_export()

            self.on_export_plugin()
            plugin_data = (
                data_manager
                    .setup_plugin_data()
            )

            on_post_export = (
                data_manager.read_callback(
                    "on_post_export"
                )
            )
            if callable(on_post_export):
                on_post_export()


            return (
                plugin_data
            )

        def setup_plugin(self):
            data_manager = (
                self._data_manager()
                    .read_singleton()
            )

            result = True
            on_pre_setup = (
                data_manager.read_callback(
                    "on_pre_setup"
                )
            )
            if callable(on_pre_setup):
                result = on_pre_setup() and result

            result = (
                self.on_setup_plugin() and result
            )

            on_post_setup = (
                data_manager.read_callback(
                    "on_post_setup"
                )
            )
            if callable(on_post_setup):
                result = on_post_setup() and result

            return result

        def run_plugin(self):
            data_manager = (
                self._data_manager()
                    .read_singleton()
            )

            result = True
            on_pre_run = (
                data_manager.read_callback(
                    "on_pre_run"
                )
            )
            if callable(on_pre_run):
                result = on_pre_run() and result

            result = (
                self.on_run_plugin() and result
            )

            on_post_run = (
                data_manager.read_callback(
                    "on_post_run"
                )
            )
            if callable(on_post_run):
                result = on_post_run() and result

            return result

        def shutdown_plugin(self):
            data_manager = (
                self._data_manager()
                    .read_singleton()
            )

            result = True
            on_pre_shutdown = (
                data_manager.read_callback(
                    "on_pre_shutdown"
                )
            )
            if callable(on_pre_shutdown):
                result = on_pre_shutdown() and result

            result = (
                self.on_shutdown_plugin() and result
            )

            on_post_shutdown = (
                data_manager.read_callback(
                    "on_post_shutdown"
                )
            )
            if callable(on_post_shutdown):
                result = on_post_shutdown() and result

            return result

        def on_export_plugin(self):
            result = True
            return result

        def on_setup_plugin(self):
            result = True
            return result

        def on_run_plugin(self):
            result = True
            return result

        def on_shutdown_plugin(self):
            result = True
            return result


    _BasePluginManager = __BasePluginManager
    _allocate = lambda: None


def BasePluginManager():
    if _BasePluginManager is None:
        _allocate()

    return _BasePluginManager
