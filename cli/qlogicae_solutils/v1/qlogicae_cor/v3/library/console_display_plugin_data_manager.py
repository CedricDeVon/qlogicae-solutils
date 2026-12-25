__all__ = (
    "ConsoleDisplayPluginDataManager",
)

_ConsoleDisplayPluginDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _ConsoleDisplayPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __ConsoleDisplayPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "console_display"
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
                    "data": {}
                })
            )


    _ConsoleDisplayPluginDataManager = __ConsoleDisplayPluginDataManager
    _allocate = lambda: None


def ConsoleDisplayPluginDataManager():
    if _ConsoleDisplayPluginDataManager is None:
        _allocate()

    return _ConsoleDisplayPluginDataManager


# "special_characters": (
#                             ":",
#                             "#",
#                             "{",
#                             "}",
#                             "[",
#                             "]",
#                             ",",
#                             "&",
#                             "*",
#                             "!",
#                             "|",
#                             ">",
#                             "'",
#                             '"',
#                             "%",
#                             "@",
#                             "`",
#                         ),
#                         "ansi_raw": {
#                             "foreground": {
#                                 "reset": "\033[39m",
#                                 "default": "\033[39m",
#                                 "black": "\033[30m",
#                                 "red": "\033[31m",
#                                 "green": "\033[32m",
#                                 "yellow": "\033[33m",
#                                 "blue": "\033[34m",
#                                 "magenta": "\033[35m",
#                                 "cyan": "\033[36m",
#                                 "white": "\033[37m",
#                                 "gray": "\033[90m",
#                                 "dark_gray": "\033[90m",
#                                 "light_gray": "\033[37m",
#                             },
#                             "background": {
#                                 "reset": "\033[49m",
#                                 "default": "\033[49m",
#                                 "black": "\033[40m",
#                                 "red": "\033[41m",
#                                 "green": "\033[42m",
#                                 "yellow": "\033[43m",
#                                 "blue": "\033[44m",
#                                 "magenta": "\033[45m",
#                                 "cyan": "\033[46m",
#                                 "white": "\033[47m",
#                                 "gray": "\033[100m",
#                                 "dark_gray": "\033[100m",
#                                 "light_gray": "\033[47m",
#                             },                        
#                             "reset": "\033[0m",
#                         },
#                         "options": {
#                             "theme": {
#                                 "selected": "default"
#                             },
#                         },
#                         "themes": {
#                             "default": {
                                
#                             },
#                         }


# def read_theme_style_option(self, kwargs):
#     if not isinstance(kwargs, (dict)):
#         raise TypeError("")

#     kwargs = (
#         self.write_theme_style_option_setup_kwargs(
#             kwargs
#         )
#     )

#     theme_name = (
#         kwargs.get(
#             "theme_name",
#         )
#     )
#     option_name = (
#         kwargs.get(
#             "option_name",
#         )
#     )

#     data = (
#         self.read_color_code(
#             self.read_one_data(
#                 (
#                     "themes",
#                     theme_name,
#                     "style",
#                     "options",
#                     option_name,
#                 ),
#             ) or (
#                 self.read_one_data(
#                     (
#                         "themes",
#                         "default",
#                         "style",
#                         "options",
#                         option_name,
#                     ),
#                 ) or ""
#             )
#         ) or ""
#     )

#     return (
#         data
#     )

# def write_theme_style_option(self, kwargs):
#     if not isinstance(kwargs, (dict)):
#         raise TypeError("")

#     kwargs = (
#         self.write_theme_style_option_setup_kwargs(
#             kwargs
#         )
#     )

#     theme_name = (
#         kwargs.get(
#             "theme_name",
#         )
#     )
#     option_name = (
#         kwargs.get(
#             "option_name",
#         )
#     )
#     value = (
#         kwargs.get(
#             "value",
#         )
#     )

#     return (
#         self.write_one_data(
#             (
#                 "themes",
#                 theme_name,
#                 "style",
#                 "options",
#                 option_name,
#             ),
#             value,
#         )
#     )

# def write_theme_style_option_setup_kwargs(self, kwargs):
#     if not isinstance(kwargs, (dict)):
#         raise TypeError("")

#     if "theme_name" not in kwargs:
#         kwargs["theme_name"] = (
#             self.read_option_selected_theme()
#         )

#     if "option_name" not in kwargs:
#         kwargs["option_name"] = ""

#     if "value" not in kwargs:
#         kwargs["value"] = ""

#     return kwargs

# def read_theme_object_tree_option(self, kwargs):
#     if not isinstance(kwargs, (dict)):
#         raise TypeError("")

#     kwargs = (
#         self.write_theme_object_tree_option_setup_kwargs(
#             kwargs
#         )
#     )

#     theme_name = (
#         kwargs.get(
#             "theme_name",
#         )
#     )
#     option_name = (
#         kwargs.get(
#             "option_name",
#         )
#     )

#     data = (
#         self.read_one_data(
#             (
#                 "themes",
#                 theme_name,
#                 "object_tree",
#                 "options",
#                 option_name,
#             ),
#         ) or (
#             self.read_one_data(
#                 (
#                     "themes",
#                     "default",
#                     "object_tree",
#                     "options",
#                     option_name,
#                 ),
#             )
#         )
#     )

#     return (
#         data
#     )

# def write_theme_object_tree_option(self, kwargs):
#     if not isinstance(kwargs, (dict)):
#         raise TypeError("")

#     kwargs = (
#         self.write_theme_object_tree_option_setup_kwargs(
#             kwargs
#         )
#     )

#     theme_name = (
#         kwargs.get(
#             "theme_name",
#         )
#     )
#     option_name = (
#         kwargs.get(
#             "option_name",
#         )
#     )
#     value = (
#         kwargs.get(
#             "value",
#         )
#     )

#     return (
#         self.write_one_data(
#             ("themes", theme_name, "object_tree", "options", option_name,),
#             value,
#         )
#     )

# def write_theme_object_tree_option_setup_kwargs(self, kwargs):
#     if not isinstance(kwargs, (dict)):
#         raise TypeError("")

#     if "theme_name" not in kwargs:
#         kwargs["theme_name"] = (
#             self.read_option_selected_theme()
#         )

#     if "option_name" not in kwargs:
#         kwargs["option_name"] = ""

#     if "value" not in kwargs:
#         kwargs["value"] = ""

#     return kwargs

# def read_themes(self):
#     return (
#         self.read_one_data(
#             ("themes",),
#         ) or {}
#     )

# def write_themes(self, value):
#     return (
#         self.write_one_data(
#             ("themes",),
#             value
#         )
#     )

# def read_theme(self, key):
#     if not isinstance(key, (str)):
#         raise TypeError("")

#     return (
#         self.read_one_data(
#             ("themes", key,),
#         ) or {}
#     )

# def write_theme(self, key, value):
#     if not isinstance(key, (str)):
#         raise TypeError("")

#     return (
#         self.write_one_data(
#             ("themes", key,),
#             value,
#         )
#     )

# def read_special_characters(self):
#     return (
#         self.read_one_data(
#             ("special_characters",),
#         ) or set()
#     )

# def write_special_characters(self, value):
#     return (
#         self.write_one_data(
#             ("special_characters",),
#             value
#         )
#     )

# def read_color_codes(self):
#     return (
#         self.read_one_data(
#             ("color_codes",),
#         ) or {}
#     )

# def write_color_codes(self, value):
#     return (
#         self.write_one_data(
#             ("color_codes",),
#             value
#         )
#     )

# def read_color_code(self, key):
#     if not isinstance(key, (str)):
#         raise TypeError("")

#     return (
#         self.read_one_data(
#             ("color_codes", key,),
#         ) or ""
#     )

# def write_color_code(self, key, value):
#     if not isinstance(key, (str)):
#         raise TypeError("")

#     return (
#         self.write_one_data(
#             ("color_codes", key,),
#             value,
#         )
#     )

# def read_options(self):
#     return (
#         self.read_one_data(
#             ("options",),
#         ) or {}
#     )

# def write_options(self, value):
#     return (
#         self.write_one_data(
#             ("options",),
#             value
#         )
#     )

# def read_option(self, key):
#     if not isinstance(key, (str)):
#         raise TypeError("")

#     return (
#         self.read_one_data(
#             ("options", key,),
#         ) or {}
#     )

# def write_option(self, key, value):
#     if not isinstance(key, (str)):
#         raise TypeError("")

#     return (
#         self.write_one_data(
#             ("options", key,),
#             value,
#         )
#     )

# def read_option_selected_theme(self):

#     return (
#         self.read_one_data(
#             ("options", "selected_theme",),
#         ) or {}
#     )

# def write_option_selected_theme(self, value):
#     if not isinstance(value, (str)):
#         raise TypeError("")

#     return (
#         self.write_one_data(
#             ("options", "selected_theme",),
#             value,
#         )
#     )

