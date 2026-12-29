__all__ = (
    "TimestampPluginDataManager",
)

_TimestampPluginDataManager = None


def _allocate():
    global _allocate
    global _TimestampPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __TimestampPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "timestamp"
            })

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "options": {
                            "date_timestamp_format": (
                                "%Y-%m-%dT%H:%M:%S"
                            ),
                            "filesystem_timestamp_format": (
                                "%Y-%m-%dT%H-%M-%S"
                            ),
                        }
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_date_timestamp_format(self):
            value = (
                self.read_one_data(
                    ("options", "date_timestamp_format",),
                ) or "%Y-%m-%dT%H:%M:%S"
            )

            self.throw_if_invalid_instance(value, (str))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_filesystem_timestamp_format(self):
            value = (
                self.read_one_data(
                    ("options", "filesystem_timestamp_format",),
                ) or "%Y-%m-%dT%H-%M-%S"
            )

            self.throw_if_invalid_instance(value, (str))
            
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_date_timestamp_format(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("options", "date_timestamp_format",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_filesystem_timestamp_format(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("options", "filesystem_timestamp_format",),
                    value,
                )
            )


    _TimestampPluginDataManager = __TimestampPluginDataManager
    _allocate = lambda: None


def TimestampPluginDataManager():
    if _TimestampPluginDataManager is None:
        _allocate()

    return _TimestampPluginDataManager
