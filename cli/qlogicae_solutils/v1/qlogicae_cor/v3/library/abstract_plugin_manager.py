__all__ = (
    "AbstractPluginManager",
)

_AbstractPluginManager = None

def _allocate():
    global _allocate
    global _AbstractPluginManager

    from .abstract_manager import AbstractManager

    class __AbstractPluginManager(AbstractManager()):
        __slots__ = (
            "_name",
            "_data_manager",
            "_is_plugin_requirement_check_enabled",
            "_required_plugins_before_on_setup",
            "_required_plugins_before_on_run",
            "_required_plugins_before_on_shutdown",
        )

        @property
        @AbstractManager().apply_method_decorator()
        def name(self):
            return self._name

        @name.setter
        @AbstractManager().apply_method_decorator()
        def name(self, value):
            self.throw_if_invalid_instance(value, (str))

            self._name = value

        @property
        @AbstractManager().apply_method_decorator()
        def data_manager(self):
            return self._data_manager

        @data_manager.setter
        @AbstractManager().apply_method_decorator()
        def data_manager(self, value):
            self.throw_if_invalid_instance(value, (object))

            self._data_manager = value

        @property
        @AbstractManager().apply_method_decorator()
        def is_plugin_requirement_check_enabled(self):
            return self._is_plugin_requirement_check_enabled

        @is_plugin_requirement_check_enabled.setter
        @AbstractManager().apply_method_decorator()
        def is_plugin_requirement_check_enabled(self, value):        
            self.throw_if_invalid_instance(value, (set))

            self._is_plugin_requirement_check_enabled = value

        @property
        @AbstractManager().apply_method_decorator()
        def required_plugins_before_on_setup(self):
            return self._required_plugins_before_on_setup

        @required_plugins_before_on_setup.setter
        @AbstractManager().apply_method_decorator()
        def required_plugins_before_on_setup(self, value):
            self.throw_if_invalid_instance(value, (set))

            self._required_plugins_before_on_setup = value

        @property
        @AbstractManager().apply_method_decorator()
        def required_plugins_before_on_run(self):
            return self._required_plugins_before_on_run

        @required_plugins_before_on_run.setter
        @AbstractManager().apply_method_decorator()
        def required_plugins_before_on_run(self, value):
            self.throw_if_invalid_instance(value, (set))

            self._required_plugins_before_on_run = value

        @property
        @AbstractManager().apply_method_decorator()
        def required_plugins_before_on_shutdown(self):
            return self._required_plugins_before_on_shutdown

        @required_plugins_before_on_shutdown.setter
        @AbstractManager().apply_method_decorator()
        def required_plugins_before_on_shutdown(self, value):
            self.throw_if_invalid_instance(value, (set))

            self._required_plugins_before_on_shutdown = value

        def __init__(self):
            super().__init__()

        @AbstractManager().apply_method_decorator()
        def base_construct(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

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
            self.throw_if_invalid_instance(data_manager, (object))

            name = (
                kwargs.get(
                    "name",
                )
            )
            self.throw_if_invalid_instance(name, (str))

            is_plugin_requirement_check_enabled = (
                kwargs.get(
                    "is_plugin_requirement_check_enabled",
                )
            )
            self.throw_if_invalid_instance(is_plugin_requirement_check_enabled, (bool))

            required_plugins_before_on_setup = (
                kwargs.get(
                    "required_plugins_before_on_setup",
                )
            )
            self.throw_if_invalid_instance(required_plugins_before_on_setup, (set))

            required_plugins_before_on_run = (
                kwargs.get(
                    "required_plugins_before_on_run",
                )
            )
            self.throw_if_invalid_instance(required_plugins_before_on_run, (set))

            required_plugins_before_on_shutdown = (
                kwargs.get(
                    "required_plugins_before_on_shutdown",
                )
            )
            self.throw_if_invalid_instance(required_plugins_before_on_shutdown, (set))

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

        @AbstractManager().apply_method_decorator()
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

        @AbstractManager().apply_method_decorator()
        def read_name(self):
            return self._name

        @AbstractManager().apply_method_decorator()
        def read_data_manager(self):
            return self._data_manager

        @AbstractManager().apply_method_decorator()
        def read_is_plugin_requirement_check_enabled(self):
            return self._is_plugin_requirement_check_enabled

        @AbstractManager().apply_method_decorator()
        def read_required_plugins_before_on_setup(self):
            return self._required_plugins_before_on_setup

        @AbstractManager().apply_method_decorator()
        def read_required_plugins_before_on_run(self):
            return self._required_plugins_before_on_run

        @AbstractManager().apply_method_decorator()
        def read_required_plugins_before_on_shutdown(self):
            return self._required_plugins_before_on_shutdown

        @AbstractManager().apply_method_decorator()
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

        @AbstractManager().apply_method_decorator()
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

        @AbstractManager().apply_method_decorator()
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

        @AbstractManager().apply_method_decorator()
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

        @AbstractManager().apply_method_decorator()
        def on_export_plugin(self):
            result = True
            return result

        @AbstractManager().apply_method_decorator()
        def on_setup_plugin(self):
            result = True
            return result

        @AbstractManager().apply_method_decorator()
        def on_run_plugin(self):
            result = True
            return result

        @AbstractManager().apply_method_decorator()
        def on_shutdown_plugin(self):
            result = True
            return result


    _AbstractPluginManager = __AbstractPluginManager
    _allocate = lambda: None


def AbstractPluginManager():
    if _AbstractPluginManager is None:
        _allocate()

    return _AbstractPluginManager
