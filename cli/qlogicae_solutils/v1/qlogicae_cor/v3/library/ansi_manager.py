__all__ = (
    "AnsiManager",
)

_AnsiManager = None
_ImportManager = None

_AnsiPluginDataManager = None


def _allocate():
    global _allocate
    global _AnsiManager

    from .abstract_manager import AbstractManager

    class __AnsiManager(AbstractManager()):
        __slots__ = ()

        def __init__(self):
            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):            
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _AnsiPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _AnsiPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.ansi_plugin_data_manager",
                            member="AnsiPluginDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def apply_property_to_text(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            text = (
                kwargs.get(
                    "text",
                    ""
                ) or ""
            )
            self.throw_if_invalid_instance(text, (str))
            if not text:
                return text

            collection_name = (
                kwargs.get(
                    "collection_name",
                    "foreground"
                ) or "foreground"
            )
            self.throw_if_invalid_instance(collection_name, (str))
            self.throw_if_undefined(collection_name)

            property_name = (
                kwargs.get(
                    "property_name",
                    "none"
                ) or "none"
            )
            self.throw_if_invalid_instance(property_name, (str))
            self.throw_if_undefined(property_name)

            is_wrapped = (
                kwargs.get(
                    "is_wrapped",
                    False
                )
            )
            self.throw_if_invalid_instance(is_wrapped, (bool))

            ansi_plugin_data_manager = (
                _AnsiPluginDataManager().read_singleton()
            )
            ansi_data = (
                ansi_plugin_data_manager.read_property(
                    collection_name
                )
            )
            ansi_data_value = (
                ansi_data.get(
                    property_name
                )
            )
            ansi_data_ending_value = ""
            if is_wrapped:
                ansi_data_ending_value = (
                    ansi_plugin_data_manager.read_property(
                        "reset"
                    ).get("all", "") or ""
                )
                self.throw_if_invalid_instance(ansi_data_ending_value, (str))
                self.throw_if_undefined(ansi_data_ending_value)

            return (
                f"{ansi_data_value}"
                f"{text}"
                f"{ ansi_data_ending_value if is_wrapped else "" }"
            )

        @AbstractManager().apply_method_decorator()
        def apply_properties_to_text(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            text = (
                kwargs.get(
                    "text",
                    ""
                ) or ""
            )
            self.throw_if_invalid_instance(text, (str))
            if not text:
                return text

            ansi_properties = (
                kwargs.get(
                    "ansi_properties",
                    {}
                ) or {}
            )
            self.throw_if_invalid_instance(ansi_properties, (dict))
            if not ansi_properties:
                return text

            ansi_plugin_data_manager = (
                _AnsiPluginDataManager().read_singleton()
            )

            foreground_property_value = (
                ansi_plugin_data_manager.read_property_value(
                    "foreground",
                    ansi_properties.get("foreground", "none") or "none"
                )                
            )
            background_property_value = (
                ansi_plugin_data_manager.read_property_value(
                    "background",
                    ansi_properties.get("background", "none") or "none"
                )                
            )
            font_property_value = (
                ansi_plugin_data_manager.read_property_value(
                    "font",
                    ansi_properties.get("font", "none") or "none"
                )                
            )
            decoration_property_value = (
                ansi_plugin_data_manager.read_property_value(
                    "decoration",
                    ansi_properties.get("decoration", "none") or "none"
                )                
            )
            effect_property_value = (
                ansi_plugin_data_manager.read_property_value(
                    "effect",
                    ansi_properties.get("effect", "none") or "none"
                )                
            )
            reset_property_value = (
                ansi_plugin_data_manager.read_property_value(
                    "reset",
                    ansi_properties.get("reset", "all") or "all"
                )                
            )

            return (
                f"{foreground_property_value}"
                f"{background_property_value}"
                f"{font_property_value}"
                f"{decoration_property_value}"
                f"{effect_property_value}"
                f"{text}"
                f"{reset_property_value}"
            )


    _AnsiManager = __AnsiManager
    _allocate = lambda: None


def AnsiManager():
    if _AnsiManager is None:
        _allocate()

    return _AnsiManager


# AnsiManager()
