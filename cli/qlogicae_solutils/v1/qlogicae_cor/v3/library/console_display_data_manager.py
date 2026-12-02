__all__ = (
    "ConsoleDisplayDataManager",
)

_ConsoleDisplayDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _ConsoleDisplayDataManager

    from .base_data_manager import BaseDataManager

    class __ConsoleDisplayDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "console_display"
            })

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "special_characters": (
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
                        ),
                        "color_codes": {
                            "none": "",
                            "reset": "\x1b[0m",
                            "black": "\x1b[30m",
                            "red": "\x1b[31m",
                            "green": "\x1b[32m",
                            "yellow": "\x1b[33m",
                            "blue": "\x1b[34m",
                            "magenta": "\x1b[35m",
                            "cyan": "\x1b[36m",
                            "white": "\x1b[37m",
                            "grey": "\x1b[90m",
                            "bright_black": "\x1b[90m",
                            "bright_red": "\x1b[91m",
                            "bright_green": "\x1b[92m",
                            "bright_yellow": "\x1b[93m",
                            "bright_blue": "\x1b[94m",
                            "bright_magenta": "\x1b[95m",
                            "bright_cyan": "\x1b[96m",
                            "bright_white": "\x1b[97m",
                        },
                        "options": {
                            "selected_theme": "default",
                        },
                        "themes": {
                            "default": {
                                "style": {
                                    "options": {
                                        "highlight_1": "none",
                                        "highlight_2": "none",
                                        "base_1": "none",
                                        "base_2": "none",
                                    }
                                },
                                "object_tree": {
                                    "options": {
                                        "is_skipped": True,
                                        "indent_count": 4,
                                        "maximum_depth": 100,
                                        "vertical_space_count": 1,
                                    }
                                }
                            },
                            "qlogicae": {
                                "style": {
                                    "options": {
                                        "highlight_1": "bright_green",
                                        "highlight_2": "green",
                                        "base_1": "white",
                                        "base_2": "grey",
                                    }
                                },
                                "object_tree": {
                                    "options": {
                                        "is_skipped": True,
                                        "indent_count": 4,
                                        "maximum_depth": 100,
                                        "vertical_space_count": 1,
                                    }
                                }
                            },
                        },
                    }
                })
            )

        def read_theme_style_option(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            kwargs = (
                self.write_theme_style_option_setup_kwargs(
                    kwargs
                )
            )

            theme_name = (
                kwargs.get(
                    "theme_name",
                )
            )
            option_name = (
                kwargs.get(
                    "option_name",
                )
            )

            data = (
                self.read_color_code(
                    self.read_one_data(
                        (
                            "themes",
                            theme_name,
                            "style",
                            "options",
                            option_name,
                        ),
                    ) or (
                        self.read_one_data(
                            (
                                "themes",
                                "default",
                                "style",
                                "options",
                                option_name,
                            ),
                        ) or ""
                    )
                ) or ""
            )

            return (
                data
            )

        def write_theme_style_option(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            kwargs = (
                self.write_theme_style_option_setup_kwargs(
                    kwargs
                )
            )

            theme_name = (
                kwargs.get(
                    "theme_name",
                )
            )
            option_name = (
                kwargs.get(
                    "option_name",
                )
            )
            value = (
                kwargs.get(
                    "value",
                )
            )

            return (
                self.write_one_data(
                    (
                        "themes",
                        theme_name,
                        "style",
                        "options",
                        option_name,
                    ),
                    value,
                )
            )

        def write_theme_style_option_setup_kwargs(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            if "theme_name" not in kwargs:
                kwargs["theme_name"] = (
                    self.read_option_selected_theme()
                )

            if "option_name" not in kwargs:
                kwargs["option_name"] = ""

            if "value" not in kwargs:
                kwargs["value"] = ""

            return kwargs

        def read_theme_object_tree_option(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            kwargs = (
                self.write_theme_object_tree_option_setup_kwargs(
                    kwargs
                )
            )

            theme_name = (
                kwargs.get(
                    "theme_name",
                )
            )
            option_name = (
                kwargs.get(
                    "option_name",
                )
            )

            data = (
                self.read_one_data(
                    (
                        "themes",
                        theme_name,
                        "object_tree",
                        "options",
                        option_name,
                    ),
                ) or (
                    self.read_one_data(
                        (
                            "themes",
                            "default",
                            "object_tree",
                            "options",
                            option_name,
                        ),
                    )
                )
            )

            return (
                data
            )

        def write_theme_object_tree_option(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            kwargs = (
                self.write_theme_object_tree_option_setup_kwargs(
                    kwargs
                )
            )

            theme_name = (
                kwargs.get(
                    "theme_name",
                )
            )
            option_name = (
                kwargs.get(
                    "option_name",
                )
            )
            value = (
                kwargs.get(
                    "value",
                )
            )

            return (
                self.write_one_data(
                    ("themes", theme_name, "object_tree", "options", option_name,),
                    value,
                )
            )

        def write_theme_object_tree_option_setup_kwargs(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            if "theme_name" not in kwargs:
                kwargs["theme_name"] = (
                    self.read_option_selected_theme()
                )

            if "option_name" not in kwargs:
                kwargs["option_name"] = ""

            if "value" not in kwargs:
                kwargs["value"] = ""

            return kwargs

        def read_themes(self):
            return (
                self.read_one_data(
                    ("themes",),
                ) or {}
            )

        def write_themes(self, value):
            return (
                self.write_one_data(
                    ("themes",),
                    value
                )
            )

        def read_theme(self, key):
            if not isinstance(key, (str)):
                raise TypeError("")

            return (
                self.read_one_data(
                    ("themes", key,),
                ) or {}
            )

        def write_theme(self, key, value):
            if not isinstance(key, (str)):
                raise TypeError("")

            return (
                self.write_one_data(
                    ("themes", key,),
                    value,
                )
            )

        def read_special_characters(self):
            return (
                self.read_one_data(
                    ("special_characters",),
                ) or set()
            )

        def write_special_characters(self, value):
            return (
                self.write_one_data(
                    ("special_characters",),
                    value
                )
            )

        def read_color_codes(self):
            return (
                self.read_one_data(
                    ("color_codes",),
                ) or {}
            )

        def write_color_codes(self, value):
            return (
                self.write_one_data(
                    ("color_codes",),
                    value
                )
            )

        def read_color_code(self, key):
            if not isinstance(key, (str)):
                raise TypeError("")

            return (
                self.read_one_data(
                    ("color_codes", key,),
                ) or ""
            )

        def write_color_code(self, key, value):
            if not isinstance(key, (str)):
                raise TypeError("")

            return (
                self.write_one_data(
                    ("color_codes", key,),
                    value,
                )
            )

        def read_options(self):
            return (
                self.read_one_data(
                    ("options",),
                ) or {}
            )

        def write_options(self, value):
            return (
                self.write_one_data(
                    ("options",),
                    value
                )
            )

        def read_option(self, key):
            if not isinstance(key, (str)):
                raise TypeError("")

            return (
                self.read_one_data(
                    ("options", key,),
                ) or {}
            )

        def write_option(self, key, value):
            if not isinstance(key, (str)):
                raise TypeError("")

            return (
                self.write_one_data(
                    ("options", key,),
                    value,
                )
            )

        def read_option_selected_theme(self):

            return (
                self.read_one_data(
                    ("options", "selected_theme",),
                ) or {}
            )

        def write_option_selected_theme(self, value):
            if not isinstance(value, (str)):
                raise TypeError("")

            return (
                self.write_one_data(
                    ("options", "selected_theme",),
                    value,
                )
            )



    _ConsoleDisplayDataManager = __ConsoleDisplayDataManager
    _allocate = lambda: None


def ConsoleDisplayDataManager():
    if _ConsoleDisplayDataManager is None:
        _allocate()

    return _ConsoleDisplayDataManager

