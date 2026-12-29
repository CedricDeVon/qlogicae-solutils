__all__ = (
    "ConsoleLogDisplayPluginDataManager",
)

_ConsoleLogDisplayPluginDataManager = None
_AnsiManager = None
_ImportManager = None
_TimestampManager = None
_InternalsConfigurationManager = None


def _allocate():
    global _allocate
    global _ConsoleLogDisplayPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __ConsoleLogDisplayPluginDataManager(AbstractPluginDataManager()):
        __slots__ = (
            "_valid_log_component_property_names",
        )

        def __init__(self):
            super().__init__({
                "sub_root_key_path": "console_log_display"
            })

            self.construct()

        @property
        def valid_log_component_property_names(self):
            return self._valid_log_component_property_names

        @valid_log_component_property_names.setter
        def valid_log_component_property_names(self, value):
            self.throw_if_invalid_instance(value, (set))
            self.throw_if_undefined(value)
            
            self._valid_log_component_property_names = value

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _AnsiManager
                global _TimestampManager
                global _InternalsConfigurationManager

                _ImportManager = (
                    ImportManager
                )
                _TimestampManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.timestamp_manager",
                            member="TimestampManager",
                            is_member_callable=True,
                        )
                )
                _AnsiManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.ansi_manager",
                            member="AnsiManager",
                            is_member_callable=True,
                        )
                )
                _InternalsConfigurationManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.internals_configuration_manager",
                            member="InternalsConfigurationManager",
                            is_member_callable=True,
                        )
                )

            self._valid_log_component_property_names = {
                "ansi_properties",
                "format_callback",
            }

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def emtpy_log_component_format_callback(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            message = (
                kwargs.get(
                    "message",
                    ""
                ) or ""
            )
            
            return (
                f"{message}"
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def default_log_component_format_callback(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            timestamp_manager = (
                _TimestampManager()
                    .read_singleton()
            )
            ansi_manager = (
                _AnsiManager()
                    .read_singleton()
            )
            internals_configuration_manager = (
                _InternalsConfigurationManager()
                    .read_singleton()
            )

            timestamp_value = (
                timestamp_manager
                    .generate_current_timestamp()
            )
            runtime_mode = (
                internals_configuration_manager
                    .read_internals_runtime_mode()
            )

            message = (
                kwargs.get(
                    "message",
                    ""
                ) or ""
            )
            log_level = (
                kwargs.get(
                    "log_level",
                    "info"
                ) or "info"
            )
            ansi_properties = (
                kwargs.get(
                    "ansi_properties",
                    {}
                ) or {}
            )
            text = (
                f"[ {runtime_mode} | "
                f"{timestamp_value} | "
                f"{log_level} ]   "
                f"{message}"
            )
            
            return (
                ansi_manager.apply_properties_to_text({
                    "text": text,
                    "ansi_properties": ansi_properties
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {            
                        "themes": {
                            "default": {
                                "options": {
                                    "info": {
                                        "format_callback": self.default_log_component_format_callback,
                                        "ansi_properties": {
                                            "foreground": "cyan",
                                        }
                                    },
                                    "warning": {
                                        "format_callback": self.default_log_component_format_callback,
                                        "ansi_properties": {
                                            "foreground": "yellow",
                                        }                                            
                                    },
                                    "error": {
                                        "format_callback": self.default_log_component_format_callback,
                                        "ansi_properties": {
                                            "foreground": "red",
                                        }                                            
                                    },
                                    "critical": {
                                        "format_callback": self.default_log_component_format_callback,
                                        "ansi_properties": {
                                            "foreground": "none",
                                        }                                            
                                    },
                                    "debug": {
                                        "format_callback": self.default_log_component_format_callback,
                                        "ansi_properties": {
                                            "foreground": "magenta",
                                        }                                            
                                    },
                                }
                            },
                        },
                    }
                })
            )

        def read_component_log_property(self, data, property_name):
            self.throw_if_invalid_instance(data, (dict))
            self.throw_if_undefined(data)

            self.throw_if_invalid_instance(property_name, (str))
            self.throw_if_undefined(property_name)

            value = None
            match property_name:
                case "ansi_properties":
                    value = (
                        data.get(
                            property_name,
                            {}
                        ) or {}
                    )

                case "format_callback":
                    value = (
                        data.get(
                            property_name,
                            self.emtpy_log_component_format_callback
                        ) or self.emtpy_log_component_format_callback
                    )
                
                case _:
                    self.throw_if_not_collection_item(
                        property_name,
                        self._valid_log_component_property_names,
                    )            

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_theme_option(self, theme_name, option_name):
            self.throw_if_undefined(option_name)
            self.throw_if_invalid_instance(option_name, (str))
            
            self.throw_if_undefined(theme_name)
            self.throw_if_invalid_instance(theme_name, (str))

            value = (
                self.read_one_data(
                    ("themes", theme_name, "options", option_name,),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_themes(self):
            value = (
                self.read_one_data(
                    ("themes",),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_theme(self, key):
            self.throw_if_undefined(key)
            self.throw_if_invalid_instance(key, (str))
            
            value = (
                self.read_one_data(
                    ("themes", key,),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value


    _ConsoleLogDisplayPluginDataManager = __ConsoleLogDisplayPluginDataManager
    _allocate = lambda: None


def ConsoleLogDisplayPluginDataManager():
    if _ConsoleLogDisplayPluginDataManager is None:
        _allocate()

    return _ConsoleLogDisplayPluginDataManager
