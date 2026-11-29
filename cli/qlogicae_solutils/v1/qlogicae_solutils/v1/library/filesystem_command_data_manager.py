__all__ = (
    "FilesystemCommandDataManager",
)

_FilesystemCommandDataManager = None
_ExternalDependencyManager = None

_FilesystemManager = None
_FilesystemDataManager = None
_FilesystemMetadataManager = None
_FilesystemNavigationManager = None
_FilesystemCompressionManager = None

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

                global _FilesystemManager
                global _FilesystemDataManager
                global _FilesystemMetadataManager
                global _FilesystemNavigationManager
                global _FilesystemCompressionManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _FilesystemManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.filesystem_manager",
                            member="FilesystemManager",
                            is_member_callable=True,
                        )
                )
                _FilesystemDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.filesystem_data_manager",
                            member="FilesystemDataManager",
                            is_member_callable=True,
                        )
                )
                _FilesystemNavigationManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.filesystem_navigation_manager",
                            member="FilesystemNavigationManager",
                            is_member_callable=True,
                        )
                )
                _FilesystemCompressionManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.filesystem_compression_manager",
                            member="FilesystemCompressionManager",
                            is_member_callable=True,
                        )
                )
                _FilesystemMetadataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.filesystem_metadata_manager",
                            member="FilesystemMetadataManager",
                            is_member_callable=True,
                        )
                )

            return True

        def setup_argument_callback(self, arguments):
            if isinstance(arguments, dict):
                argument = arguments.get
            else:
                argument = lambda name, default=None: getattr(
                    arguments,
                    name,
                    default
                )

            return (
                argument
            )

        def run_filesystem_create_folders_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            target_filesystem_paths = (
                self.setup_argument_callback(arguments)(
                    "target_filesystem_paths",
                )
            )
            if not target_filesystem_paths:
                return True

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .create_folders({
                        "target_filesystem_paths": (
                            target_filesystem_paths
                        ),
                    })
            )
            return result

        def run_filesystem_create_files_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            target_filesystem_paths = (
                self.setup_argument_callback(arguments)(
                    "target_filesystem_paths",
                )
            )
            if not target_filesystem_paths:
                return True

            content = (
                self.setup_argument_callback(arguments)(
                    "content",
                )
            )
            is_overwrite_enabled = (
                self.setup_argument_callback(arguments)(
                    "is_overwrite_enabled",
                )
            )

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .create_files({
                        "target_filesystem_paths": (
                            target_filesystem_paths
                        ),
                        "content": (
                            content
                        ),
                        "is_overwrite_enabled": (
                            is_overwrite_enabled
                        ),
                    })
            )
            return result

        def run_filesystem_remove_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            target_filesystem_paths = (
                self.setup_argument_callback(arguments)(
                    "target_filesystem_paths",
                )
            )
            if not target_filesystem_paths:
                return True

            target_regex_patterns = (
                self.setup_argument_callback(arguments)(
                    "target_regex_patterns",
                )
            )
            excluded_filesystem_paths = (
                self.setup_argument_callback(arguments)(
                    "excluded_filesystem_paths",
                )
            )
            excluded_regex_patterns = (
                self.setup_argument_callback(arguments)(
                    "excluded_regex_patterns",
                )
            )

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .remove_paths({
                        "target_filesystem_paths": (
                            target_filesystem_paths
                        ),
                        "target_regex_patterns": (
                            target_regex_patterns
                        ),
                        "excluded_filesystem_paths": (
                            excluded_filesystem_paths
                        ),
                        "excluded_regex_patterns": (
                            excluded_regex_patterns
                        ),
                    })
            )
            return result

        def run_filesystem_move_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            input_filesystem_path = (
                self.setup_argument_callback(arguments)(
                    "input_filesystem_path",
                )
            )
            if not input_filesystem_path:
                return True

            output_filesystem_path = (
                self.setup_argument_callback(arguments)(
                    "output_filesystem_path",
                )
            )
            if not output_filesystem_path:
                return True

            input_regex_patterns = (
                self.setup_argument_callback(arguments)(
                    "input_regex_patterns",
                )
            )

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .move_path({
                        "input_filesystem_path": (
                            input_filesystem_path
                        ),
                        "output_filesystem_path": (
                            output_filesystem_path
                        ),
                        "input_regex_patterns": (
                            input_regex_patterns
                        ),
                    })
            )
            return result

        def run_filesystem_copy_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            input_filesystem_paths = (
                self.setup_argument_callback(arguments)(
                    "input_filesystem_paths",
                )
            )
            if not input_filesystem_paths:
                return True

            output_filesystem_paths = (
                self.setup_argument_callback(arguments)(
                    "output_filesystem_paths",
                )
            )
            if not output_filesystem_paths:
                return True

            input_regex_patterns = (
                self.setup_argument_callback(arguments)(
                    "input_regex_patterns",
                )
            )

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .copy_paths({
                        "input_filesystem_paths": (
                            input_filesystem_paths
                        ),
                        "output_filesystem_paths": (
                            output_filesystem_paths
                        ),
                        "input_regex_patterns": (
                            input_regex_patterns
                        ),
                    })
            )
            return result

        def run_filesystem_compress_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            input_filesystem_paths = (
                self.setup_argument_callback(arguments)(
                    "input_filesystem_paths",
                )
            )
            if not input_filesystem_paths:
                return True

            output_filesystem_paths = (
                self.setup_argument_callback(arguments)(
                    "output_filesystem_paths",
                )
            )
            if not output_filesystem_paths:
                return True

            excluded_filesystem_paths = (
                self.setup_argument_callback(arguments)(
                    "excluded_filesystem_paths",
                )
            )
            input_regex_patterns = (
                self.setup_argument_callback(arguments)(
                    "input_regex_patterns",
                )
            )
            excluded_regex_patterns = (
                self.setup_argument_callback(arguments)(
                    "excluded_regex_patterns",
                )
            )
            file_type = (
                self.setup_argument_callback(arguments)(
                    "file_type",
                )
            )
            compression_type = (
                self.setup_argument_callback(arguments)(
                    "compression_type",
                )
            )
            compression_level = (
                self.setup_argument_callback(arguments)(
                    "compression_level",
                )
            )
            is_zip_64_allowed = (
                self.setup_argument_callback(arguments)(
                    "is_zip_64_allowed",
                )
            )
            is_timestamp_strict = (
                self.setup_argument_callback(arguments)(
                    "is_timestamp_strict",
                )
            )

            filesystem_compression_manager = (
                _FilesystemCompressionManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_compression_manager
                    .compress_paths({
                        "input_filesystem_paths": (
                            input_filesystem_paths
                        ),
                        "output_filesystem_paths": (
                            output_filesystem_paths
                        ),
                        "excluded_filesystem_paths": (
                            excluded_filesystem_paths
                        ),
                        "input_regex_patterns": (
                            input_regex_patterns
                        ),
                        "excluded_regex_patterns": (
                            excluded_regex_patterns
                        ),
                        "file_type": (
                            file_type
                        ),
                        "compression_type": (
                            compression_type
                        ),
                        "compression_level": (
                            compression_level
                        ),
                        "is_zip_64_allowed": (
                            is_zip_64_allowed
                        ),
                        "is_timestamp_strict": (
                            is_timestamp_strict
                        ),
                    })
            )
            return result

        def run_filesystem_extract_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            input_filesystem_path = (
                self.setup_argument_callback(arguments)(
                    "input_filesystem_path"
                )
            )
            if not input_filesystem_path:
                return True

            output_filesystem_path = (
                self.setup_argument_callback(arguments)(
                    "output_filesystem_path"
                )
            )
            if not output_filesystem_path:
                return True

            is_overwrite_enabled = (
                self.setup_argument_callback(arguments)(
                    "is_overwrite_enabled"
                )
            )

            filesystem_compression_manager = (
                _FilesystemCompressionManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_compression_manager
                    .extract_path({
                        "input_filesystem_path": (
                            input_filesystem_path
                        ),
                        "output_filesystem_path": (
                            output_filesystem_path
                        ),
                        "is_overwrite_enabled": (
                            is_overwrite_enabled
                        ),
                    })
            )
            return result

        def setup_plugin_data(self):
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
                                                        self.run_filesystem_create_folders_command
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
                                                        self.run_filesystem_create_files_command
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
                                                self.run_filesystem_remove_command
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
                                                self.run_filesystem_move_command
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
                                                self.run_filesystem_copy_command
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
                                                self.run_filesystem_compress_command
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
                                                self.run_filesystem_extract_command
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
