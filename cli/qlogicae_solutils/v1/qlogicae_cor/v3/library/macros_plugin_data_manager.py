__all__ = (
    "MacrosPluginDataManager",
)

_ImportManager = None
_MacrosPluginDataManager = None
_InternalsConfigurationManager = None

_re = None


def _allocate():
    global _allocate
    global _MacrosPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __MacrosPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "macros"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _re
                global _InternalsConfigurationManager

                _ImportManager = (
                    ImportManager
                )
                _re = (
                    _ImportManager().read_singleton().import_module(
                        path="re"
                    )
                )
                _InternalsConfigurationManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.internals_configuration_manager",
                        member="InternalsConfigurationManager",
                        is_member_callable=True
                    )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            internals_configuration_manager = (
                _InternalsConfigurationManager().read_singleton()
            )

            macros_data = (
                internals_configuration_manager
                    .read_macros_data()
            )

            return (
                self.base_setup_plugin_data({
                    "data": {
                        "options": {
                            "selected_identifier_pattern": (
                                _re().compile(r"^[A-Za-z0-9._-]+$")
                            ),
                            "selected_macros_pattern": (
                                _re().compile(r"\$\{\{\s*([A-Za-z0-9._-]+)\s*\}\}")
                            ),
                        },
                        "collection": {
                            **macros_data
                        },
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_collection(self):
            value = (
                self.read_one_data(
                    ("collection",)
                ) or {}
            )
            # self.throw_if_invalid_instance(value, (dict),)

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_collection(self, value):
            # self.throw_if_invalid_instance(value, (dict),)

            return (
                self.write_one_data(
                    ("collection",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_selected_identifier_pattern(self):
            value = (
                self.read_one_data(
                    ("options", "selected_identifier_pattern",)
                ) or _re().compile(r"")
            )
            # self.throw_if_invalid_instance(value, (_re(),))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_selected_macros_pattern(self):
            value = (
                self.read_one_data(
                    ("options", "selected_macros_pattern",)
                ) or _re().compile(r"")
            )
            # self.throw_if_invalid_instance(value, (_re(),))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_selected_identifier_pattern(self, value):
            # self.throw_if_invalid_instance(value, (_re(),))

            return (
                self.write_one_data(
                    ("options", "selected_identifier_pattern",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_selected_macros_pattern(self, value):
            # self.throw_if_invalid_instance(value, (_re(),))
            
            return (
                self.write_one_data(
                    ("options", "selected_macros_pattern",),
                    value
                )
            )


    _MacrosPluginDataManager = __MacrosPluginDataManager
    _allocate = lambda: None


def MacrosPluginDataManager():
    if _MacrosPluginDataManager is None:
        _allocate()

    return _MacrosPluginDataManager
