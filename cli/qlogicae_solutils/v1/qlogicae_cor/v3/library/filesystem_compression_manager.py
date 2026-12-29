__all__ = (
    "FilesystemCompressionManager",
)

_ImportManager = None
_FilesystemCompressionManager = None

_os = None
_re = None
_zipfile = None
_pathlib = None
_tempfile = None
_FilesystemCompressionPluginDataManager = None

def _allocate():
    global _allocate
    global _FilesystemCompressionManager

    from .abstract_manager import AbstractManager

    class __FilesystemCompressionManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _os
                global _re
                global _zipfile
                global _pathlib
                global _tempfile
                global _FilesystemCompressionPluginDataManager

                _ImportManager = (
                    ImportManager
                )

                _os = (
                    _ImportManager().read_singleton().import_module(
                        path="os",
                    )
                )
                _re = (
                    _ImportManager().read_singleton().import_module(
                        path="re",
                    )
                )
                _tempfile = (
                    _ImportManager().read_singleton().import_module(
                        path="tempfile",
                    )
                )
                _zipfile = (
                    _ImportManager().read_singleton().import_module(
                        path="zipfile",
                    )
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib",
                    )
                )
                _FilesystemCompressionPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_compression_plugin_data_manager",
                            member="FilesystemCompressionPluginDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def extract_path(
            self,
            kwargs,
        ):
            self.throw_if_invalid_instance(kwargs, (dict))

            input_filesystem_path = kwargs.get(
                "input_filesystem_path",
                (),
            )
            output_filesystem_path = kwargs.get(
                "output_filesystem_path",
                (),
            )
            is_overwrite_enabled = kwargs.get(
                "is_overwrite_enabled",
                False,
            )

            fs_archive_path = _pathlib().Path(input_filesystem_path)
            fs_destination_path = _pathlib().Path(
                output_filesystem_path,
            ).resolve()

            fs_destination_path.mkdir(
                parents=True,
                exist_ok=True,
            )

            with _zipfile().ZipFile(
                fs_archive_path,
                "r",
            ) as archive:
                for member in archive.infolist():
                    target = (
                        fs_destination_path
                        / member.filename
                    ).resolve()

                    self.throw_if_invalid(
                        (
                            fs_destination_path not in target.parents
                            and target != fs_destination_path
                        ),
                        "invalid extract compression properties"
                    )

                    if not is_overwrite_enabled and target.exists():
                        continue

                    archive.extract(
                        member,
                        fs_destination_path,
                    )

            return True

        @AbstractManager().apply_method_decorator()
        def compress_paths(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

            input_filesystem_paths = kwargs.get("input_filesystem_paths", ())
            output_filesystem_paths = kwargs.get("output_filesystem_paths", ())
            excluded_filesystem_paths = kwargs.get("excluded_filesystem_paths", ())
            input_regex_patterns = kwargs.get("input_regex_patterns", ())
            excluded_regex_patterns = kwargs.get("excluded_regex_patterns", ())
            file_type = kwargs.get("file_type", "zip")
            compression_type = kwargs.get("compression_type", "deflated")
            compression_level = kwargs.get("compression_level", 6)
            is_zip_64_allowed = kwargs.get("is_zip_64_allowed", True)
            is_timestamp_strict = kwargs.get("is_timestamp_strict", True)

            self.throw_if_undefined(input_filesystem_paths)
            self.throw_if_undefined(output_filesystem_paths)

            @AbstractManager().apply_method_decorator()
            def normalize(value):
                if isinstance(value, (str, _pathlib().Path)):
                    return (value,)
            
                return tuple(value)

            input_filesystem_paths = normalize(input_filesystem_paths)
            output_filesystem_paths = normalize(output_filesystem_paths)
            excluded_filesystem_paths = normalize(excluded_filesystem_paths)
            input_regex_patterns = normalize(input_regex_patterns)
            excluded_regex_patterns = normalize(excluded_regex_patterns)


            self.throw_if_unequal_collection_count(
                input_filesystem_paths,
                output_filesystem_paths
            )

            if not isinstance(file_type, str):
                return False

            if file_type.lower() != "zip":
                return False

            if not isinstance(compression_type, str):
                return False

            filesystem_compression_data_manager = (
                _FilesystemCompressionPluginDataManager()
                    .read_singleton()
            )

            normalized_type = compression_type.lower()
            compression_method = (
                filesystem_compression_data_manager
                    .read_type(
                        normalized_type
                    )
            )

            if not compression_method:
                return False

            if (
                not isinstance(compression_level, int)
                or isinstance(compression_level, bool)
            ):
                return False

            if not isinstance(is_zip_64_allowed, bool):
                return False

            if not isinstance(is_timestamp_strict, bool):
                return False

            input_patterns = tuple(
                _re().compile(pattern) for pattern in input_regex_patterns
            )
            excluded_patterns = tuple(
                _re().compile(pattern) for pattern in excluded_regex_patterns
            )

            @AbstractManager().apply_method_decorator()
            def absolute_path(value):
                return _pathlib().Path(_os().path.abspath(_os().fspath(value)))

            @AbstractManager().apply_method_decorator()
            def is_within(path, parent):
                return path == parent or path.is_relative_to(parent)

            current_path = absolute_path(_pathlib().Path.cwd())
            excluded_paths = {
                current_path,
                *(absolute_path(path) for path in excluded_filesystem_paths),
            }

            operations = []

            for input_path, output_path in zip(
                input_filesystem_paths,
                output_filesystem_paths,
                strict=True,
            ):
                source = absolute_path(input_path)
                destination = absolute_path(output_path)

                if not source.exists() and not source.is_symlink():
                    return False

                if source.is_symlink():
                    return False

                if not source.is_file() and not source.is_dir():
                    return False

                if destination.exists() or destination.is_symlink():
                    return False

                if source == destination:
                    return False

                if source.is_dir() and is_within(destination, source):
                    return False

                if any(is_within(source, excluded) for excluded in excluded_paths):
                    return False

                selected_files = []

                if source.is_dir():
                    for path in source.rglob("*"):
                        if path.is_symlink() or not path.is_file():
                            continue

                        absolute_file_path = absolute_path(path)

                        if any(
                            is_within(absolute_file_path, excluded)
                            for excluded in excluded_paths
                        ):
                            continue

                        relative_path = path.relative_to(source).as_posix()

                        if input_patterns and not any(
                            pattern.search(relative_path)
                            for pattern in input_patterns
                        ):
                            continue

                        if any(
                            pattern.search(relative_path)
                            for pattern in excluded_patterns
                        ):
                            continue

                        selected_files.append((path, relative_path))

                else:
                    relative_path = source.name

                    if input_patterns and not any(
                        pattern.search(relative_path)
                        for pattern in input_patterns
                    ):
                        continue

                    if any(
                        pattern.search(relative_path)
                        for pattern in excluded_patterns
                    ):
                        continue

                    selected_files.append((source, relative_path))

                operations.append((destination, selected_files))

            for destination, selected_files in operations:
                destination.parent.mkdir(parents=True, exist_ok=True)

                temporary_path = None

                try:
                    with _tempfile().NamedTemporaryFile(
                        dir=destination.parent,
                        prefix=f".{destination.name}.",
                        suffix=".tmp",
                        delete=False,
                    ) as temporary_file:
                        temporary_path = _pathlib().Path(temporary_file.name)

                    with _zipfile().ZipFile(
                        temporary_path,
                        mode="w",
                        compression=compression_method,
                        compresslevel=(
                            compression_level,
                        ),
                        allowZip64=is_zip_64_allowed,
                        strict_timestamps=is_timestamp_strict,
                    ) as archive:
                        for source, archive_name in selected_files:
                            archive.write(source, arcname=archive_name)

                    if destination.exists() or destination.is_symlink():
                        return False

                    _os().replace(temporary_path, destination)
                    temporary_path = None

                finally:
                    if temporary_path is not None:
                        try:
                            temporary_path.unlink()
                        except OSError:
                            pass

            return True


    _FilesystemCompressionManager = __FilesystemCompressionManager
    _allocate = lambda: None


def FilesystemCompressionManager():
    if _FilesystemCompressionManager is None:
        _allocate()

    return _FilesystemCompressionManager


# FilesystemCompressionManager()
