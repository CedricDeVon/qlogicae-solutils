__all__ = (
    "ConsoleTreeDisplayPluginDataManager",
)

_ConsoleTreeDisplayPluginDataManager = None
_AnsiManager = None
_ImportManager = None
_TimestampManager = None
_InternalsConfigurationManager = None


def _allocate():
    global _allocate
    global _ConsoleTreeDisplayPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __ConsoleTreeDisplayPluginDataManager(AbstractPluginDataManager()):
        __slots__ = (
            "_valid_tree_component_property_names",
        )

        def __init__(self):
            super().__init__({
                "sub_root_key_path": "console_tree_display"
            })

            self.construct()

        @property
        def valid_tree_component_property_names(self):
            return self._valid_tree_component_property_names

        @valid_tree_component_property_names.setter
        def valid_tree_component_property_names(self, value):
            self.throw_if_invalid_instance(value, (set))
            self.throw_if_undefined(value)
            
            self._valid_tree_component_property_names = value

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )

            self._valid_tree_component_property_names = {
                "is_skipped",
                "indent_count",
                "maximum_depth",
                "vertical_space_count",
                "components",
                "component_branch_ansi_properties",
                "component_key_ansi_properties",
                "component_value_ansi_properties",
                "component_elipses_ansi_properties",
            }

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {            
                        "themes": {
                            "default": {
                                "options": {
                                    "default": {
                                        "is_skipped": True,
                                        "indent_count": 4,
                                        "maximum_depth": 100,
                                        "vertical_space_count": 1,
                                        "components": {
                                            "branch": {
                                                "ansi_properties": {
                                                    "foreground": "none",   
                                                }
                                            },
                                            "key": {
                                                "ansi_properties": {
                                                    "foreground": "white",   
                                                }
                                            },
                                            "value": {
                                                "ansi_properties": {
                                                    "foreground": "green",   
                                                }
                                            },
                                            "elipses": {
                                                "ansi_properties": {
                                                    "foreground": "magenta",   
                                                }
                                            },
                                        }
                                    }
                                }
                            },
                        },   
                    }
                })
            )

        def read_component_tree_property(self, data, property_name):
            self.throw_if_invalid_instance(data, (dict))
            self.throw_if_undefined(data)

            self.throw_if_invalid_instance(property_name, (str))
            self.throw_if_undefined(property_name)

            value = None
            match property_name:
                case "is_skipped":
                    value = (
                        data.get(
                            property_name,
                            True
                        )
                    )

                case "indent_count":
                    value = (
                        data.get(
                            property_name,
                            4
                        ) or 4
                    )
                
                case "maximum_depth":
                    value = (
                        data.get(
                            property_name,
                            100
                        ) or 100
                    )
                
                case "vertical_space_count":
                    value = (
                        data.get(
                            property_name,
                            1
                        ) or 1
                    )
                
                case "components":
                    value = (
                        data.get(
                            property_name,
                            {}
                        ) or {}
                    )

                case "component_branch_ansi_properties":
                    value = (
                        (((data.get(
                            "components",
                            {}
                        ) or {}).get(
                            "branch",
                            {}
                        ) or {}).get(
                            "ansi_properties",
                            {}
                        ) or {})
                    )

                case "component_key_ansi_properties":
                    value = (
                        (((data.get(
                            "components",
                            {}
                        ) or {}).get(
                            "key",
                            {}
                        ) or {}).get(
                            "ansi_properties",
                            {}
                        ) or {})
                    )

                case "component_value_ansi_properties":
                    value = (
                        (((data.get(
                            "components",
                            {}
                        ) or {}).get(
                            "value",
                            {}
                        ) or {}).get(
                            "ansi_properties",
                            {}
                        ) or {})
                    )

                case "component_elipses_ansi_properties":
                    value = (
                        (((data.get(
                            "components",
                            {}
                        ) or {}).get(
                            "elipses",
                            {}
                        ) or {}).get(
                            "ansi_properties",
                            {}
                        ) or {})
                    )
            
                case _:
                    self.throw_if_not_collection_item(
                        property_name,
                        self._valid_tree_component_property_names,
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
        def read_theme_option_element(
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
                        "themes",
                        theme_name,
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


    _ConsoleTreeDisplayPluginDataManager = __ConsoleTreeDisplayPluginDataManager
    _allocate = lambda: None


def ConsoleTreeDisplayPluginDataManager():
    if _ConsoleTreeDisplayPluginDataManager is None:
        _allocate()

    return _ConsoleTreeDisplayPluginDataManager
