__all__ = (
    "TimeZonePluginDataManager",
)

_TimeZonePluginDataManager = None

_ImportManager = None
_InternalsConfigurationManager = None


def _allocate():
    global _allocate
    global _TimeZonePluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __TimeZonePluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "time_zone"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _InternalsConfigurationManager

                _ImportManager = (
                    ImportManager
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
                
            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "options": {
                            "selected_time_zone_type": "local",
                        },
                        "valid_time_zone_types": {
                            "utc",
                            "local",
                        },
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_selected_time_zone_type(self):
            value = (
                self.read_one_data(
                    ("options", "selected_time_zone_type",),
                ) or "local"
            )

            self.throw_if_invalid_instance(value, (str))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_valid_time_zone_types(self):
            value = (
                self.read_one_data(
                    ("valid_time_zone_types",),
                ) or {
                    "utc",
                    "local",
                }
            )

            self.throw_if_invalid_instance(value, (set))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_selected_time_zone_type(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("options", "selected_time_zone_type",),
                    value
                )
            )


    _TimeZonePluginDataManager = __TimeZonePluginDataManager
    _allocate = lambda: None


def TimeZonePluginDataManager():
    if _TimeZonePluginDataManager is None:
        _allocate()

    return _TimeZonePluginDataManager
