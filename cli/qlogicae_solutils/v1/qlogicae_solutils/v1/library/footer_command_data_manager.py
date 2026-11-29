__all__ = (
    "FooterCommandDataManager",
)

_FooterCommandDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _FooterCommandDataManager

    from qlogicae_cor.v3.library.base_data_manager import (
        BaseDataManager
    )

    class __FooterCommandDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "command"
            })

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


    _FooterCommandDataManager = __FooterCommandDataManager
    _allocate = lambda: None


def FooterCommandDataManager():
    if _FooterCommandDataManager is None:
        _allocate()

    return _FooterCommandDataManager
