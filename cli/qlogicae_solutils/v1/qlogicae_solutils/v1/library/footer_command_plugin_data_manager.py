__all__ = (
    "FooterCommandPluginDataManager",
)

_FooterCommandPluginDataManager = None


def _allocate():
    global _allocate
    global _FooterCommandPluginDataManager

    from qlogicae_cor.v3.library.abstract_plugin_data_manager import (
        AbstractPluginDataManager,
    )

    class __FooterCommandPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "command"
            })

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "parser_options": {
                            "commands": [
                                {
                                    "name": "",
                                    "args": (),
                                    "kwargs": { "help": "", },
                                    "subcommands": [],
                                },
                            ],
                        }
                    }
                })
            )


    _FooterCommandPluginDataManager = __FooterCommandPluginDataManager
    _allocate = lambda: None


def FooterCommandPluginDataManager():
    if _FooterCommandPluginDataManager is None:
        _allocate()

    return _FooterCommandPluginDataManager



