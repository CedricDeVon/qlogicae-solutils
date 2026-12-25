__all__ = (
    "ConsoleThemePluginDataManager",
)

_ConsoleThemePluginDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _ConsoleThemePluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __ConsoleThemePluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "console_theme"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {            
                        "options": {
                            "default": {
                                "components": {
                                    "log": {
                                        "options": {
                                            "info": {
                                                "foreground": "bright_cyan",
                                            },
                                            "warning": {
                                                "foreground": "bright_yellow",
                                            },
                                            "error": {
                                                "foreground": "bright_red",
                                            },
                                            "critical": {
                                                "foreground": "none",
                                            },
                                            "debug": {
                                                "foreground": "bright_magenta",
                                            },
                                        }
                                    },
                                    "spinner": {
                                        "options": {
                                            "default": {
                                                "frames": (
                                                    "|",
                                                    "/",
                                                    "-",
                                                    "\\",
                                                ),
                                                "delay": {
                                                    "value": 100,
                                                    "time_unit": "ms",
                                                }                                                
                                            }
                                        }
                                    },
                                    "tree": {
                                        "options": {
                                            "default": {
                                                "is_skipped": True,
                                                "indent_count": 4,
                                                "maximum_depth": 100,
                                                "vertical_space_count": 1,
                                                "components": {
                                                    "branch": {
                                                        "foreground": "black",
                                                    },
                                                    "key": {
                                                        "foreground": "bright_green",
                                                    },
                                                    "value": {
                                                        "foreground": "white",
                                                    },
                                                    "elipses": {
                                                        "foreground": "bright_magenta",
                                                    },
                                                }
                                            }
                                        }
                                    }
                                }
                            },
                        },
                        "selection": "default"        
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_theme_element_log_option(self, theme_name, option_name):
            self.throw_if_undefined(option_name)
            self.throw_if_invalid_instance(option_name, (str))
            
            self.throw_if_undefined(theme_name)
            self.throw_if_invalid_instance(theme_name, (str))

            value = (
                self.read_one_data(
                    ("options", theme_name, "components", "log", "options", option_name,),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_theme_element_spinner_option(self, theme_name, option_name):
            self.throw_if_undefined(option_name)
            self.throw_if_invalid_instance(option_name, (str))
            
            self.throw_if_undefined(theme_name)
            self.throw_if_invalid_instance(theme_name, (str))

            value = (
                self.read_one_data(
                    ("options", theme_name, "components", "spinner", "options", option_name,),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_theme_element_tree_option(self, theme_name, option_name):
            self.throw_if_undefined(option_name)
            self.throw_if_invalid_instance(option_name, (str))
            
            self.throw_if_undefined(theme_name)
            self.throw_if_invalid_instance(theme_name, (str))

            value = (
                self.read_one_data(
                    ("options", theme_name, "components", "tree", "options", option_name,),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_theme_element_tree_option_element(
            self,
            theme_name,
            option_name,
            element_name
        ):
            self.throw_if_undefined(option_name)
            self.throw_if_invalid_instance(option_name, (str))
            
            self.throw_if_undefined(theme_name)
            self.throw_if_invalid_instance(theme_name, (str))

            self.throw_if_undefined(element_name)
            self.throw_if_invalid_instance(element_name, (str))

            value = (
                self.read_one_data(
                    (
                        "options",
                        theme_name,
                        "components",
                        "tree",
                        "options",
                        option_name,
                        "components",
                        element_name
                    ),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value


        @AbstractPluginDataManager().apply_method_decorator()
        def read_selection(self):
            value = (
                self.read_one_data(
                    ("selection",),
                ) or ""
            )

            self.throw_if_invalid_instance(value, (str))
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

        @AbstractPluginDataManager().apply_method_decorator()
        def read_option(self, key):
            self.throw_if_undefined(key)
            self.throw_if_invalid_instance(key, (str))
            
            value = (
                self.read_one_data(
                    ("options", key,),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value


    _ConsoleThemePluginDataManager = __ConsoleThemePluginDataManager
    _allocate = lambda: None


def ConsoleThemePluginDataManager():
    if _ConsoleThemePluginDataManager is None:
        _allocate()

    return _ConsoleThemePluginDataManager
