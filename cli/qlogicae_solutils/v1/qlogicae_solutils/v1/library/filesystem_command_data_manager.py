__all__ = (
    "FilesystemCommandDataManager",
)

_FilesystemCommandDataManager = None
_ExternalDependencyManager = None

_FilesystemCommandManager = None


def _allocate():
    global _allocate
    global _FilesystemCommandDataManager

    from qlogicae_cor.v3.library.base_data_manager import (
        BaseDataManager
    )

    class __FilesystemCommandDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "command"
            })

            self.construct()

        def construct(self):
            global _ExternalDependencyManager   

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )

                global _FilesystemCommandManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _FilesystemCommandManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.filesystem_command_manager",
                            member="FilesystemCommandManager",
                            is_member_callable=True,
                        )
                )

            return True

        def setup_plugin_data(self):
            filesystem_command_manager = (
                _FilesystemCommandManager()
                    .read_singleton()
            )

            return (
                self.base_setup_plugin_data({
                    "data": {
                        "parser_options": {
                            "commands": [
                                {
                                    "name": "filesystem",
                                    "args": (),
                                    "kwargs": { "help": "Manage filesystem operations.", },
                                    "subcommands": [
                                        {
                                            "name": "create",
                                            "kwargs": { "help": "Create filesystem paths.", },
                                            "subcommands": [
                                                {
                                                    "name": "folders",
                                                    "args": (),
                                                    "kwargs": { "help": "Create folders.", },
                                                    "command_handler": (
                                                        filesystem_command_manager
                                                            .run_filesystem_create_folders_command
                                                    ),
                                                    "arguments": [
                                                        {
                                                            "args": (
                                                                "--target-filesystem-paths",
                                                                "-tfp"
                                                            ),
                                                            "kwargs": {
                                                                "dest": "target_filesystem_paths",
                                                                "help": "Existing or non-existing filesystem paths.",
                                                                "required": True,
                                                                "default": (),
                                                                "type": str,
                                                                "nargs": "+",
                                                            }
                                                        },
                                                    ],
                                                },
                                                {
                                                    "name": "files",
                                                    "args": (),
                                                    "kwargs": { "help": "Create files.", },
                                                    "command_handler": (
                                                        filesystem_command_manager
                                                            .run_filesystem_create_files_command
                                                    ),
                                                    "arguments": [
                                                        {
                                                            "args": (
                                                                "--target-filesystem-paths",
                                                                "-tfp"
                                                            ),
                                                            "kwargs": {
                                                                "dest": "target_filesystem_paths",
                                                                "help": "Existing or non-existing filesystem paths.",
                                                                "required": True,
                                                                "default": (),
                                                                "type": str,
                                                                "nargs": "+",
                                                            }
                                                        },
                                                        {
                                                            "args": (
                                                                "--content",
                                                                "-c"
                                                            ),
                                                            "kwargs": {
                                                                "dest": "content",
                                                                "help": "File content.",
                                                                "required": False,
                                                                "default": "",
                                                                "type": str,
                                                            }
                                                        },
                                                        {
                                                            "args": (
                                                                "--is-overwrite-enabled",
                                                                "-ioe"
                                                            ),
                                                            "kwargs": {
                                                                "dest": "is_overwrite_enabled",
                                                                "help": "Is content overwrite enabled.",
                                                                "required": False,
                                                                "default": False,
                                                                "type": bool,
                                                            }
                                                        },
                                                    ],
                                                },                                                
                                            ],
                                        },
                                        {
                                            "name": "remove",
                                            "kwargs": { "help": "Remove filesystem paths.", },
                                            "command_handler": (
                                                filesystem_command_manager
                                                    .run_filesystem_remove_command
                                            ),
                                            "arguments": [
                                                {
                                                    "args": (
                                                        "--target-filesystem-paths",
                                                        "-tfp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "target_filesystem_paths",
                                                        "help": "Existing or non-existing filesystem paths.",
                                                        "required": True,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--target-regex-patterns",
                                                        "-trp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "target_regex_patterns",
                                                        "help": "Python3 regex patterns for selecting filesystem sub entities.",
                                                        "required": False,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--excluded-filesystem-paths",
                                                        "-efp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "excluded_filesystem_paths",
                                                        "help": "Existing or non-existing filesystem paths.",
                                                        "required": False,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--excluded-regex-patterns",
                                                        "-erp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "excluded_regex_patterns",
                                                        "help": "Python3 regex patterns for unselecting filesystem sub entities.",
                                                        "required": False,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                            ],
                                        },
                                        {
                                            "name": "move",
                                            "kwargs": { "help": "Move filesystem paths.", },
                                            "command_handler": (
                                                filesystem_command_manager
                                                    .run_filesystem_move_command
                                            ),
                                            "arguments": [
                                                {
                                                    "args": (
                                                        "--input-filesystem-path",
                                                        "-ifp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "input_filesystem_path",
                                                        "help": "Input filesystem path.",
                                                        "required": True,
                                                        "type": str,
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--output-filesystem-path",
                                                        "-ofp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "output_filesystem_path",
                                                        "help": "Output filesystem path.",
                                                        "required": True,
                                                        "type": str,
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--input-regex-patterns",
                                                        "-irp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "input_regex_patterns",
                                                        "help": "Python3 regex patterns for selecting filesystem sub entities.",
                                                        "required": False,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                            ],
                                        },
                                        {
                                            "name": "copy",
                                            "kwargs": { "help": "Copy filesystem paths.", },
                                            "command_handler": (
                                                filesystem_command_manager
                                                    .run_filesystem_copy_command
                                            ),
                                            "arguments": [
                                                {
                                                    "args": (
                                                        "--input-filesystem-paths",
                                                        "-ifp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "input_filesystem_paths",
                                                        "help": "Input filesystem paths",
                                                        "required": True,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--output-filesystem-paths",
                                                        "-ofp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "output_filesystem_paths",
                                                        "help": "Output filesystem paths",
                                                        "required": True,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--input-regex-patterns",
                                                        "-irp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "input_regex_patterns",
                                                        "help": "Python3 regex patterns for selecting filesystem sub entities.",
                                                        "required": False,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                            ],
                                        },
                                        {
                                            "name": "compress",
                                            "kwargs": { "help": "Compress filesystem paths.", },
                                            "command_handler": (
                                                filesystem_command_manager
                                                    .run_filesystem_compress_command
                                            ),
                                            "arguments": [
                                                {
                                                    "args": (
                                                        "--input-filesystem-paths",
                                                        "-ifp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "input_filesystem_paths",
                                                        "help": "Input filesystem paths.",
                                                        "required": True,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--output-filesystem-paths",
                                                        "-ofp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "output_filesystem_paths",
                                                        "help": "Output filesystem paths.",
                                                        "required": True,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--excluded-filesystem-paths",
                                                        "-efp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "excluded_filesystem_paths",
                                                        "help": "Excluded filesystem paths.",
                                                        "required": False,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--input-regex-patterns",
                                                        "-irp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "input_regex_patterns",
                                                        "help": "Python3 regex patterns for selecting filesystem sub entities.",
                                                        "required": False,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--excluded-regex-patterns",
                                                        "-erp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "excluded_regex_patterns",
                                                        "help": "Python3 regex patterns for excluding filesystem sub entities.",
                                                        "required": False,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--file-type",
                                                        "-ft"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "file_type",
                                                        "help": "File type.",
                                                        "required": False,
                                                        "default": "zip",
                                                        "type": str,
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--compression-type",
                                                        "-ct"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "compression_type",
                                                        "help": "Compression type.",
                                                        "required": False,
                                                        "default": "deflated",
                                                        "type": str,
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--compression-level",
                                                        "-cl"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "compression_level",
                                                        "help": "Compression level.",
                                                        "required": False,
                                                        "default": 6,
                                                        "type": int,
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--is-zip-64-allowed",
                                                        "-iz64a"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "is_zip_64_allowed",
                                                        "help": "Zip 64 option.",
                                                        "required": False,
                                                        "default": True,
                                                        "type": bool,
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--is-timestamp-strict",
                                                        "-its"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "is_timestamp_strict",
                                                        "help": "Timestamp strictness option.",
                                                        "required": False,
                                                        "default": True,
                                                        "type": bool,
                                                    }
                                                },
                                            ],
                                        },
                                        {
                                            "name": "extract",
                                            "kwargs": { "help": "Extract compressed files.", },
                                            "command_handler": (
                                                filesystem_command_manager
                                                    .run_filesystem_extract_command
                                            ),
                                            "arguments": [
                                                {
                                                    "args": (
                                                        "--input-filesystem-path",
                                                        "-ifp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "input_filesystem_path",
                                                        "help": "Input filesystem path.",
                                                        "required": True,
                                                        "type": str,
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--output-filesystem-path",
                                                        "-ofp"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "output_filesystem_path",
                                                        "help": "Output filesystem path.",
                                                        "required": True,
                                                        "type": str,
                                                    }
                                                },
                                                {
                                                    "args": (
                                                        "--is-overwrite-enabled",
                                                        "-ioe"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "is_overwrite_enabled",
                                                        "help": "Is overwrite enabled.",
                                                        "required": False,
                                                        "default": False,
                                                        "type": bool,
                                                    }
                                                },
                                            ],
                                        },                                        
                                    ],
                                },
                            ],
                        }
                    }
                })
            )

    _FilesystemCommandDataManager = __FilesystemCommandDataManager
    _allocate = lambda: None


def FilesystemCommandDataManager():
    if _FilesystemCommandDataManager is None:
        _allocate()

    return _FilesystemCommandDataManager
