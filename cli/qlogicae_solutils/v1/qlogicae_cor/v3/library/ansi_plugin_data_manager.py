__all__ = (
    "AnsiPluginDataManager",
)

_AnsiPluginDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _AnsiPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __AnsiPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "ansi"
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
                        "foreground": {
                            "none": "",
                            "default": "\033[39m",
                            "black": "\033[30m",
                            "red": "\033[31m",
                            "green": "\033[32m",
                            "yellow": "\033[33m",
                            "blue": "\033[34m",
                            "magenta": "\033[35m",
                            "cyan": "\033[36m",
                            "white": "\033[37m",
                            "bright_black": "\033[90m",
                            "bright_red": "\033[91m",
                            "bright_green": "\033[92m",
                            "bright_yellow": "\033[93m",
                            "bright_blue": "\033[94m",
                            "bright_magenta": "\033[95m",
                            "bright_cyan": "\033[96m",
                            "bright_white": "\033[97m",
                        },
                        "background": {
                            "none": "",
                            "default": "\033[49m",
                            "black": "\033[40m",
                            "red": "\033[41m",
                            "green": "\033[42m",
                            "yellow": "\033[43m",
                            "blue": "\033[44m",
                            "magenta": "\033[45m",
                            "cyan": "\033[46m",
                            "white": "\033[47m",
                            "bright_black": "\033[100m",
                            "bright_red": "\033[101m",
                            "bright_green": "\033[102m",
                            "bright_yellow": "\033[103m",
                            "bright_blue": "\033[104m",
                            "bright_magenta": "\033[105m",
                            "bright_cyan": "\033[106m",
                            "bright_white": "\033[107m",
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
                        # "standard": {                            
                        # },
                        # "extended": {
                        #     "foreground": {
                        #         "none": "",
                        #         "default": "\033[39m",
                        #         "black": "\033[38;5;0m",
                        #         "red": "\033[38;5;196m",
                        #         "green": "\033[38;5;46m",
                        #         "yellow": "\033[38;5;226m",
                        #         "blue": "\033[38;5;21m",
                        #         "magenta": "\033[38;5;201m",
                        #         "cyan": "\033[38;5;51m",
                        #         "white": "\033[38;5;255m",
                        #         "gray": "\033[38;5;245m",
                        #         "dark_gray": "\033[38;5;238m",
                        #         "light_gray": "\033[38;5;250m",
                        #         "orange": "\033[38;5;208m",
                        #         "purple": "\033[38;5;129m",
                        #         "pink": "\033[38;5;205m",
                        #         "brown": "\033[38;5;94m",
                        #         "lime": "\033[38;5;118m",
                        #         "navy": "\033[38;5;17m",
                        #         "teal": "\033[38;5;30m",
                        #         "olive": "\033[38;5;100m",
                        #         "maroon": "\033[38;5;88m",
                        #         "silver": "\033[38;5;7m",
                        #         "gold": "\033[38;5;220m",
                        #         "indigo": "\033[38;5;54m",
                        #         "violet": "\033[38;5;177m",
                        #     },
                        #     "background": {
                        #         "none": "",
                        #         "default": "\033[49m",
                        #         "black": "\033[48;5;0m",
                        #         "red": "\033[48;5;196m",
                        #         "green": "\033[48;5;46m",
                        #         "yellow": "\033[48;5;226m",
                        #         "blue": "\033[48;5;21m",
                        #         "magenta": "\033[48;5;201m",
                        #         "cyan": "\033[48;5;51m",
                        #         "white": "\033[48;5;255m",
                        #         "gray": "\033[48;5;245m",
                        #         "dark_gray": "\033[48;5;238m",
                        #         "light_gray": "\033[48;5;250m",
                        #         "orange": "\033[48;5;208m",
                        #         "purple": "\033[48;5;129m",
                        #         "pink": "\033[48;5;205m",
                        #         "brown": "\033[48;5;94m",
                        #         "lime": "\033[48;5;118m",
                        #         "navy": "\033[48;5;17m",
                        #         "teal": "\033[48;5;30m",
                        #         "olive": "\033[48;5;100m",
                        #         "maroon": "\033[48;5;88m",
                        #         "silver": "\033[48;5;7m",
                        #         "gold": "\033[48;5;220m",
                        #         "indigo": "\033[48;5;54m",
                        #         "violet": "\033[48;5;177m",
                        #     },
                        #     "font": {
                        #         "none": "",
                        #         "normal": "\033[22m",
                        #         "bold": "\033[1m",
                        #         "dim": "\033[2m",
                        #         "italic": "\033[3m",
                        #         "fraktur": "\033[20m",
                        #     },
                        #     "decoration": {
                        #         "none": "",
                        #         "underline": "\033[4m",
                        #         "double_underline": "\033[21m",
                        #         "overline": "\033[53m",
                        #         "strikethrough": "\033[9m",
                        #     },
                        #     "effect": {
                        #         "none": "",
                        #         "slow_blink": "\033[5m",
                        #         "rapid_blink": "\033[6m",
                        #         "reverse": "\033[7m",
                        #         "conceal": "\033[8m",
                        #     },
                        #     "reset": {
                        #         "none": "",
                        #         "all": "\033[0m",
                        #         "font": "\033[22m",
                        #         "bold": "\033[22m",
                        #         "dim": "\033[22m",
                        #         "italic": "\033[23m",
                        #         "fraktur": "\033[23m",
                        #         "underline": "\033[24m",
                        #         "blink": "\033[25m",
                        #         "reverse": "\033[27m",
                        #         "conceal": "\033[28m",
                        #         "strikethrough": "\033[29m",
                        #         "foreground": "\033[39m",
                        #         "background": "\033[49m",
                        #         "overline": "\033[55m",
                        #     },
                        # },    
                    }
                })
            )
        
        @AbstractPluginDataManager().apply_method_decorator()
        def read_foreground(self):
            value = (
                self.read_one_data(
                    ("foreground",),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_foreground_item(self, key):
            self.throw_if_undefined(key)
            self.throw_if_invalid_instance(key, (str))
            
            value = (
                self.read_one_data(
                    ("foreground", key,),
                ) or ""
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_background(self):
            value = (
                self.read_one_data(
                    ("background",),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_background_item(self, key):
            self.throw_if_undefined(key)
            self.throw_if_invalid_instance(key, (str))
            
            value = (
                self.read_one_data(
                    ("background", key,),
                ) or ""
            )

            self.throw_if_invalid_instance(value, (str))
            return value


        @AbstractPluginDataManager().apply_method_decorator()
        def read_font(self):
            value = (
                self.read_one_data(
                    ("font",),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_font_item(self, key):
            self.throw_if_undefined(key)
            self.throw_if_invalid_instance(key, (str))
            
            value = (
                self.read_one_data(
                    ("font", key,),
                ) or ""
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_decoration(self):
            value = (
                self.read_one_data(
                    ("decoration",),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_decoration_item(self, key):
            self.throw_if_undefined(key)
            self.throw_if_invalid_instance(key, (str))
            
            value = (
                self.read_one_data(
                    ("decoration", key,),
                ) or ""
            )

            self.throw_if_invalid_instance(value, (str))
            return value



        @AbstractPluginDataManager().apply_method_decorator()
        def read_effects(self):
            value = (
                self.read_one_data(
                    ("effects",),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_effects_item(self, key):
            self.throw_if_undefined(key)
            self.throw_if_invalid_instance(key, (str))
            
            value = (
                self.read_one_data(
                    ("effects", key,),
                ) or ""
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_reset(self):
            value = (
                self.read_one_data(
                    ("reset",),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_reset_item(self, key):
            self.throw_if_undefined(key)
            self.throw_if_invalid_instance(key, (str))
            
            value = (
                self.read_one_data(
                    ("reset", key,),
                ) or ""
            )

            self.throw_if_invalid_instance(value, (str))
            return value
        

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_foreground(self):
        #     value = (
        #         self.read_one_data(
        #             ("standard", "foreground",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_foreground_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("standard", "foreground", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_background(self):
        #     value = (
        #         self.read_one_data(
        #             ("standard", "background",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_background_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("standard", "background", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value


        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_font(self):
        #     value = (
        #         self.read_one_data(
        #             ("standard", "font",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_font_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("standard", "font", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_decoration(self):
        #     value = (
        #         self.read_one_data(
        #             ("standard", "decoration",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_decoration_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("standard", "decoration", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value



        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_effects(self):
        #     value = (
        #         self.read_one_data(
        #             ("standard", "effects",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_effects_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("standard", "effects", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_reset(self):
        #     value = (
        #         self.read_one_data(
        #             ("standard", "reset",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_standard_reset_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("standard", "reset", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value
        
        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_foreground(self):
        #     value = (
        #         self.read_one_data(
        #             ("extended", "foreground",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_foreground_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("extended", "foreground", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_background(self):
        #     value = (
        #         self.read_one_data(
        #             ("extended", "background",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_background_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("extended", "background", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_font(self):
        #     value = (
        #         self.read_one_data(
        #             ("extended", "font",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_font_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("extended", "font", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_decoration(self):
        #     value = (
        #         self.read_one_data(
        #             ("extended", "decoration",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_decoration_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("extended", "decoration", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_effects(self):
        #     value = (
        #         self.read_one_data(
        #             ("extended", "effects",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_effects_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("extended", "effects", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_reset(self):
        #     value = (
        #         self.read_one_data(
        #             ("extended", "reset",),
        #         ) or {}
        #     )

        #     self.throw_if_invalid_instance(value, (dict))
        #     return value

        # @AbstractPluginDataManager().apply_method_decorator()
        # def read_extended_reset_item(self, key):
        #     self.throw_if_undefined(key)
        #     self.throw_if_invalid_instance(key, (str))
            
        #     value = (
        #         self.read_one_data(
        #             ("extended", "reset", key,),
        #         ) or ""
        #     )

        #     self.throw_if_invalid_instance(value, (str))
        #     return value


    _AnsiPluginDataManager = __AnsiPluginDataManager
    _allocate = lambda: None


def AnsiPluginDataManager():
    if _AnsiPluginDataManager is None:
        _allocate()

    return _AnsiPluginDataManager
