__all__ = (
    "FilesystemCommandManager",
)

_FilesystemCommandManager = None
_ExternalDependencyManager = None

_KwargsManager = None
_FilesystemManager = None
_FilesystemMetadataManager = None
_FilesystemCompressionManager = None

def _allocate():
    global _allocate
    global _FilesystemCommandManager

    from qlogicae_cor.v3.library.abstract_manager import AbstractManager
    from qlogicae_cor.v3.library.decorator_manager import DecoratorManager

    class __FilesystemCommandManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager,
                )

                global _KwargsManager
                global _FilesystemManager
                global _FilesystemMetadataManager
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
                _KwargsManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.kwargs_manager",
                            member="KwargsManager",
                            is_member_callable=True,
                        )
                )

            return True

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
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

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_filesystem_create_folders_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        { "target_filesystem_paths": tuple() },
                    )
            )

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .create_folders(kwargs)
            )
            return result

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_filesystem_create_files_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        {
                            "target_filesystem_paths": tuple(),
                            "content": "",
                            "is_overwrite_enabled": False,
                        },
                    )
            )

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .create_files(kwargs)
            )
            return result

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_filesystem_remove_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        {
                            "target_filesystem_paths": tuple(),
                            "target_regex_patterns": tuple(),
                            "excluded_filesystem_paths": tuple(),
                            "excluded_regex_patterns": tuple(),
                        },
                    )
            )

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .remove_paths(kwargs)
            )
            return result

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_filesystem_move_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        {
                            "input_filesystem_path": "",
                            "output_filesystem_path": "",
                            "input_regex_patterns": tuple(),
                        },
                    )
            )

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .move_path(kwargs)
            )
            return result

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_filesystem_copy_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        {
                            "input_filesystem_paths": tuple(),
                            "output_filesystem_paths": tuple(),
                            "input_regex_patterns": tuple(),
                        },
                    )
            )

            filesystem_manager = (
                _FilesystemManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_manager
                    .copy_paths(kwargs)
            )
            return result

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_filesystem_compress_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        {
                            "input_filesystem_paths": tuple(),
                            "output_filesystem_paths": tuple(),
                            "excluded_filesystem_paths": tuple(),
                            "input_regex_patterns": tuple(),
                            "excluded_regex_patterns": tuple(),
                            "file_type": "zip",
                            "compression_type": "deflated",
                            "compression_level": 6,
                            "is_zip_64_allowed": True,
                            "is_timestamp_strict": True,
                        },
                    )
            )

            filesystem_compression_manager = (
                _FilesystemCompressionManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_compression_manager
                    .compress_paths(kwargs)
            )
            return result

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_filesystem_extract_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        {
                            "input_filesystem_path": "",
                            "output_filesystem_path": "",
                            "is_overwrite_enabled": True,
                        },
                    )
            )

            filesystem_compression_manager = (
                _FilesystemCompressionManager()
                    .read_singleton()
            )

            result = True
            result = (
                filesystem_compression_manager
                    .extract_path(kwargs)
            )
            return result


    _FilesystemCommandManager = __FilesystemCommandManager
    _allocate = lambda: None


def FilesystemCommandManager():
    if _FilesystemCommandManager is None:
        _allocate()

    return _FilesystemCommandManager
