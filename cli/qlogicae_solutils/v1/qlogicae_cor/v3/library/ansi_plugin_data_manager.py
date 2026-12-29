__all__ = (
    "AnsiPluginDataManager",
)

_AnsiPluginDataManager = None


def _allocate():
    global _allocate
    global _AnsiPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __AnsiPluginDataManager(AbstractPluginDataManager()):
        __slots__ = (
            "_valid_special_names",
            "_valid_property_names"
        )

        def __init__(self):
            super().__init__({
                "sub_root_key_path": "ansi"
            })

            self.construct()

        @property
        def valid_special_names(self):
            return self._valid_special_names

        @valid_special_names.setter
        def valid_special_names(self, value):
            self.throw_if_invalid_instance(value, (set))
            self.throw_if_undefined(value)
            
            self._valid_special_names = value

        @property
        def valid_property_names(self):
            return self._valid_property_names

        @valid_property_names.setter
        def valid_property_names(self, value):
            self.throw_if_invalid_instance(value, (set))
            self.throw_if_undefined(value)
            
            self._valid_property_names = value

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            self._valid_special_names = {
                "characters",
                "clear",
            }
            self._valid_property_names = {
                "foreground",
                "background",
                "font",
                "decoration",
                "effect",
                "reset",
            }

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "special": {
                            "characters": {
                                ":",
                                "#",
                                "{",
                                "}",
                                "[",
                                "]",
                                ",",
                                "&",
                                "*",
                                "!",
                                "|",
                                ">",
                                "'",
                                '"',
                                "%",
                                "@",
                                "`",
                            },
                            "clear": {
                                "lines": "\033[1A\033[2K",
                                "screen": "\033[2J\033[H",
                            },
                        },
                        "properties": {
                            "foreground": {
                                "none": "",
                                "default": "\033[39m",
                                "black": "\033[38;5;0m",
                                "red": "\033[38;5;196m",
                                "green": "\033[38;5;46m",
                                "yellow": "\033[38;5;226m",
                                "blue": "\033[38;5;21m",
                                "magenta": "\033[38;5;201m",
                                "cyan": "\033[38;5;51m",
                                "white": "\033[38;5;255m",
                                "gray": "\033[38;5;245m",
                                "dark_gray": "\033[38;5;238m",
                                "light_gray": "\033[38;5;250m",
                                "orange": "\033[38;5;208m",
                                "purple": "\033[38;5;129m",
                                "pink": "\033[38;5;205m",
                                "brown": "\033[38;5;94m",
                                "lime": "\033[38;5;118m",
                                "navy": "\033[38;5;17m",
                                "teal": "\033[38;5;30m",
                                "olive": "\033[38;5;100m",
                                "maroon": "\033[38;5;88m",
                                "silver": "\033[38;5;7m",
                                "gold": "\033[38;5;220m",
                                "indigo": "\033[38;5;54m",
                                "violet": "\033[38;5;177m",
                            },
                            "background": {
                                "none": "",
                                "default": "\033[49m",
                                "black": "\033[48;5;0m",
                                "red": "\033[48;5;196m",
                                "green": "\033[48;5;46m",
                                "yellow": "\033[48;5;226m",
                                "blue": "\033[48;5;21m",
                                "magenta": "\033[48;5;201m",
                                "cyan": "\033[48;5;51m",
                                "white": "\033[48;5;255m",
                                "gray": "\033[48;5;245m",
                                "dark_gray": "\033[48;5;238m",
                                "light_gray": "\033[48;5;250m",
                                "orange": "\033[48;5;208m",
                                "purple": "\033[48;5;129m",
                                "pink": "\033[48;5;205m",
                                "brown": "\033[48;5;94m",
                                "lime": "\033[48;5;118m",
                                "navy": "\033[48;5;17m",
                                "teal": "\033[48;5;30m",
                                "olive": "\033[48;5;100m",
                                "maroon": "\033[48;5;88m",
                                "silver": "\033[48;5;7m",
                                "gold": "\033[48;5;220m",
                                "indigo": "\033[48;5;54m",
                                "violet": "\033[48;5;177m",
                            },
                            "font": {
                                "none": "",
                                "normal": "\033[22m",
                                "bold": "\033[1m",
                                "dim": "\033[2m",
                                "italic": "\033[3m",
                                "fraktur": "\033[20m",
                            },
                            "decoration": {
                                "none": "",
                                "underline": "\033[4m",
                                "double_underline": "\033[21m",
                                "overline": "\033[53m",
                                "strikethrough": "\033[9m",
                            },
                            "effect": {
                                "none": "",
                                "slow_blink": "\033[5m",
                                "rapid_blink": "\033[6m",
                                "reverse": "\033[7m",
                                "conceal": "\033[8m",
                            },
                            "reset": {
                                "none": "",
                                "all": "\033[0m",
                                "font": "\033[22m",
                                "bold": "\033[22m",
                                "dim": "\033[22m",
                                "italic": "\033[23m",
                                "fraktur": "\033[23m",
                                "underline": "\033[24m",
                                "blink": "\033[25m",
                                "reverse": "\033[27m",
                                "conceal": "\033[28m",
                                "strikethrough": "\033[29m",
                                "foreground": "\033[39m",
                                "background": "\033[49m",
                                "overline": "\033[55m",
                            }, 
                        }
                    }
                })
            )

        def read_special(self):
            data = (
                self.read_one_data(
                    ("special",),
                ) or {}
            )
            self.throw_if_invalid_instance(data, (dict))
            self.throw_if_undefined(data)

            return data

        def read_special_characters(self):
            data = (
                self.read_one_data(
                    ("special", "characters",),
                ) or set()
            )
            self.throw_if_invalid_instance(data, (set))
            self.throw_if_undefined(data)

            return data

        def read_special_clear_lines(self):
            data = (
                self.read_one_data(
                    ("special", "clear", "lines"),
                ) or {}
            )
            self.throw_if_invalid_instance(data, (str))
            self.throw_if_undefined(data)

            return data
        
        def read_special_clear_screen(self):
            data = (
                self.read_one_data(
                    ("special", "clear", "screen"),
                ) or {}
            )
            self.throw_if_invalid_instance(data, (str))
            self.throw_if_undefined(data)

            return data

        def read_properties(self):
            data = (
                self.read_one_data(
                    ("properties",),
                ) or {}
            )
            self.throw_if_invalid_instance(data, (dict))
            self.throw_if_undefined(data)

            return data

        def read_property_object(self, collection_name):
            self.throw_if_invalid_instance(collection_name, (str))
            self.throw_if_undefined(collection_name)

            data = (
                self.read_one_data(
                    ("properties", collection_name,),
                ) or {}
            )
            self.throw_if_invalid_instance(data, (dict))
            self.throw_if_undefined(data)

            return value

        def read_property_value(self, collection_name, property_name):
            self.throw_if_invalid_instance(collection_name, (str))
            self.throw_if_undefined(collection_name)

            self.throw_if_invalid_instance(property_name, (str))
            self.throw_if_undefined(property_name)

            data = (
                self.read_one_data(
                    ("properties", collection_name, property_name,),
                ) or ""
            )
            
            return data


    _AnsiPluginDataManager = __AnsiPluginDataManager
    _allocate = lambda: None


def AnsiPluginDataManager():
    if _AnsiPluginDataManager is None:
        _allocate()

    return _AnsiPluginDataManager

