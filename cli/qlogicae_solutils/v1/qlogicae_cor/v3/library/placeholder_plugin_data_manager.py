__all__ = (
    "PlaceholderPluginDataManager",
)

_PlaceholderPluginDataManager = None


def _allocate():
    global _allocate
    global _PlaceholderPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __PlaceholderPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "placeholder"
            })

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "none": "None",
                        "not_a_number": "NaN",
                        "redacted": "REDACTED",
                        "expunged": "EXPUNGED",
                        "censored": "CENSORED",
                    }
                })
            )

        def read_none(self):
            return (
                self.read_one_data(
                    ("none",),
                ) or "None"
            )

        def read_not_a_number(self):
            return (
                self.read_one_data(
                    ("not_a_number",),
                ) or "NaN"
            )

        def read_redacted(self):
            return (
                self.read_one_data(
                    ("redacted",),
                ) or "REDACTED"
            )

        def read_expunged(self):
            return (
                self.read_one_data(
                    ("expunged",),
                ) or "EXPUNGED"
            )

        def read_censored(self):
            return (
                self.read_one_data(
                    ("censored",),
                ) or "CENSORED"
            )

        def write_none(self, value):
            return (
                self.write_one_data(
                    ("none",),
                    value
                )
            )

        def write_not_a_number(self, value):
            return (
                self.write_one_data(
                    ("not_a_number",),
                    value
                )
            )

        def write_redacted(self, value):
            return (
                self.write_one_data(
                    ("redacted",),
                    value
                )
            )

        def write_expunged(self, value):
            return (
                self.write_one_data(
                    ("expunged",),
                    value
                )
            )

        def write_censored(self, value):
            return (
                self.write_one_data(
                    ("censored",),
                    value
                )
            )


    _PlaceholderPluginDataManager = __PlaceholderPluginDataManager
    _allocate = lambda: None


def PlaceholderPluginDataManager():
    if _PlaceholderPluginDataManager is None:
        _allocate()

    return _PlaceholderPluginDataManager
