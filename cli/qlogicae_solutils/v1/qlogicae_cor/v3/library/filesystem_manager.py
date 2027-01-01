__all__ = (
    "FilesystemManager",
)

_FilesystemManager = None
_ImportManager = None

_os = None
_re = None
_shutil = None
_pathlib = None
_FilesystemPluginDataManager = None
_TextEncodingPluginDataManager = None


def _allocate():
    global _allocate
    global _FilesystemManager

    from .abstract_manager import AbstractManager


    class __FilesystemManager(AbstractManager()):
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
                global _shutil
                global _pathlib
                global _FilesystemPluginDataManager
                global _TextEncodingPluginDataManager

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
                _shutil = (
                    _ImportManager().read_singleton().import_module(
                        path="shutil",
                    )
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib",
                    )
                )
                _FilesystemPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_plugin_data_manager",
                            member="FilesystemPluginDataManager",
                            is_member_callable=True,
                        )
                )
                _TextEncodingPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.text_encoding_plugin_data_manager",
                            member="TextEncodingPluginDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def throw_if_filesystem_path_invalid(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            path = _pathlib().Path(value)

            self.throw_if_invalid(not path.exists(), f"path '{path}' does not exist")

            return False

        @AbstractManager().apply_method_decorator()
        def throw_if_file_path_invalid(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            path = _pathlib().Path(value)

            self.throw_if_invalid(not path.is_file(), f"path '{path}' is not a file")

            return False

        @AbstractManager().apply_method_decorator()
        def throw_if_folder_path_invalid(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            path = _pathlib().Path(value)

            self.throw_if_invalid(
                not path.is_dir(), f"path '{path}' is not a directory"
            )

            return False

        @AbstractManager().apply_method_decorator()
        def is_filesystem_path_valid(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            result = _pathlib().Path(value).exists()
            return result

        @AbstractManager().apply_method_decorator()
        def is_file_path_valid(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            result = _pathlib().Path(value).is_file()
            return result

        @AbstractManager().apply_method_decorator()
        def is_folder_path_valid(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            result = _pathlib().Path(value).is_dir()
            return result

        @AbstractManager().apply_method_decorator()
        def create_files(self, kwargs):
            self.throw_if_invalid_instance(kwargs, dict)

            target_filesystem_paths = kwargs.get(
                "target_filesystem_paths",
                ()
            ) or ()
            content = kwargs.get("content", "") or ""
            is_overwrite_enabled = kwargs.get(
                "is_overwrite_enabled",
                False
            )
            selected_encoding_type = kwargs.get(
                "selected_encoding_type",
                "utf-8"
            ) or "utf-8"
            if not selected_encoding_type:
                selected_encoding_type = (
                    _TextEncodingPluginDataManager()
                        .read_singleton()
                        .read_selected_encoding_type()
                )

            self.throw_if_empty_collection(target_filesystem_paths)
            self.throw_if_invalid_instance(content, (str))
            self.throw_if_invalid_instance(is_overwrite_enabled, (bool))

            for target_filesystem_path in target_filesystem_paths:
                self.throw_if_undefined(target_filesystem_path)

                path = _pathlib().Path(target_filesystem_path)

                path.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                if path.exists() and not is_overwrite_enabled:
                    continue

                path.write_text(
                    content,
                    encoding=(
                        selected_encoding_type
                    )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def create_folders(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            target_filesystem_paths = kwargs.get(
                "target_filesystem_paths",
                ()
            ) or ()

            self.throw_if_empty_collection(target_filesystem_paths)

            for target_filesystem_path in target_filesystem_paths:
                if not target_filesystem_path:
                    continue

                _pathlib().Path(target_filesystem_path).mkdir(
                    parents=True,
                    exist_ok=True
                )

            return True

        @AbstractManager().apply_method_decorator()
        def remove_paths(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            target_filesystem_paths = (
                kwargs.get("target_filesystem_paths", ()) or ()
            )
            excluded_filesystem_paths = (
                kwargs.get("excluded_filesystem_paths", ()) or ()
            )
            target_regex_patterns = (
                kwargs.get("target_regex_patterns", ()) or ()
            )
            excluded_regex_patterns = (
                kwargs.get("excluded_regex_patterns", ()) or ()
            )

            filesystem_plugin_data_manager = (
                _FilesystemPluginDataManager()
                    .read_singleton()
            )
            default_remove_excluded_filesystem_paths = (
                filesystem_plugin_data_manager
                    .read_default_remove_excluded_filesystem_paths()
            )
            excluded_filesystem_paths = (
                tuple(default_remove_excluded_filesystem_paths) +
                tuple(excluded_filesystem_paths)
            )

            self.throw_if_empty_collection(target_filesystem_paths)

            def normalize(value):
                if isinstance(value, (str, _pathlib().Path)):
                    return (value,)
                return tuple(value)

            target_filesystem_paths = normalize(target_filesystem_paths)
            target_regex_patterns = normalize(target_regex_patterns)
            excluded_filesystem_paths = normalize(excluded_filesystem_paths)
            excluded_regex_patterns = normalize(excluded_regex_patterns)

            target_patterns = (
                tuple(_re().compile(pattern) for pattern in target_regex_patterns)
            )
            excluded_patterns = (
                tuple(_re().compile(pattern) for pattern in excluded_regex_patterns)
            )

            def is_within(path, parent):
                return path == parent or path.is_relative_to(parent)

            def is_excluded(path, root):
                if (
                    any(
                        is_within(path, excluded)
                        for excluded in excluded_filesystem_paths
                    )
                ):
                    return True

                if (
                    any(
                        is_within(excluded, path)
                        for excluded in excluded_filesystem_paths
                    )
                ):
                    return True

                relative_path = path.relative_to(root).as_posix()

                return any(
                    pattern.search(relative_path)
                    for pattern in excluded_patterns
                )

            def remove_path(path, root, inherited_selection=False):
                if is_excluded(path, root):
                    return False

                relative_path = path.relative_to(root).as_posix()

                is_selected = (
                    inherited_selection
                    or not target_patterns
                    or any(pattern.search(relative_path)
                    for pattern in target_patterns)
                )

                if path.is_symlink() or not path.is_dir():
                    if is_selected:
                        path.unlink()
                        return True
                    return False

                is_modified = False

                for child in path.iterdir():
                    if remove_path(child, root, is_selected):
                        is_modified = True

                if is_selected or is_modified:
                    try:
                        path.rmdir()
                        return True
                    except OSError:
                        pass

                return is_modified

            for target in target_filesystem_paths:
                root = _pathlib().Path(target)

                if not root.exists() and not root.is_symlink():
                    continue

                if (
                    any(
                        is_within(root, excluded)
                        for excluded in excluded_filesystem_paths
                    )
                ):
                    continue

                if (
                    any(
                        is_within(excluded, root)
                        for excluded in excluded_filesystem_paths
                    )
                ):
                    if root.is_dir() and not root.is_symlink():
                        for child in root.iterdir():
                            remove_path(child, root, False)
                        continue
                    continue

                remove_path(root, root)

            return True

        @AbstractManager().apply_method_decorator()
        def move_path(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            input_filesystem_path = kwargs.get("input_filesystem_path", "") or ""
            output_filesystem_path = kwargs.get("output_filesystem_path", "") or ""
            input_regex_patterns = kwargs.get("input_regex_patterns", ()) or ()

            self.throw_if_undefined(input_filesystem_path)
            self.throw_if_undefined(output_filesystem_path)

            if isinstance(input_regex_patterns, str):
                input_regex_patterns = (input_regex_patterns,)

            source = (
                _pathlib().Path(
                    _os().path.abspath(_os().fspath(input_filesystem_path))
                )
            )
            destination = (
                _pathlib().Path(
                    _os().path.abspath(_os().fspath(output_filesystem_path))
                )
            )

            if not source.exists() and not source.is_symlink():
                return False

            if source == destination:
                return False

            patterns = tuple(_re().compile(pattern) for pattern in input_regex_patterns)

            if not patterns:
                if source.is_dir() and not source.is_symlink():
                    if destination.is_relative_to(source):
                        return False

                if destination.exists() or destination.is_symlink():
                    return False

                destination.parent.mkdir(parents=True, exist_ok=True)
                _shutil().move(str(source), str(destination))
                return True

            if not source.is_dir() or source.is_symlink():
                return False

            if destination.is_relative_to(source):
                return False

            if destination.exists() and not destination.is_dir():
                return False

            selected_paths = []

            for path in source.rglob("*"):
                relative_path = path.relative_to(source).as_posix()

                if any(pattern.search(relative_path) for pattern in patterns):
                    selected_paths.append(path)

            selected_paths.sort(key=lambda path: (len(path.parts), path.as_posix()))

            filtered_paths = []

            for path in selected_paths:
                if any(path.is_relative_to(parent) for parent in filtered_paths):
                    continue
                filtered_paths.append(path)

            operations = []

            for path in filtered_paths:
                relative_path = path.relative_to(source)
                target = destination / relative_path

                if target.exists() or target.is_symlink():
                    return False

                operations.append((path, target))

            for path, target in operations:
                target.parent.mkdir(parents=True, exist_ok=True)
                _shutil().move(str(path), str(target))

            for path in sorted(
                source.rglob("*"),
                key=lambda item: len(item.parts),
                reverse=True,
            ):
                if path.is_dir() and not path.is_symlink():
                    try:
                        path.rmdir()
                    except OSError:
                        pass

            try:
                source.rmdir()
            except OSError:
                pass

            return True

        @AbstractManager().apply_method_decorator()
        def copy_paths(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            input_filesystem_paths = kwargs.get("input_filesystem_paths", ()) or ()
            output_filesystem_paths = kwargs.get("output_filesystem_paths", ()) or ()
            input_regex_patterns = kwargs.get("input_regex_patterns", ()) or ()

            self.throw_if_empty_collection(input_filesystem_paths)
            self.throw_if_empty_collection(output_filesystem_paths)

            def normalize(value):
                if isinstance(value, (str, _pathlib().Path)):
                    return (value,)
                return tuple(value)

            input_filesystem_paths = normalize(input_filesystem_paths)
            output_filesystem_paths = normalize(output_filesystem_paths)
            input_regex_patterns = normalize(input_regex_patterns)

            self.throw_if_unequal_collection_count(
                input_filesystem_paths,
                output_filesystem_paths
            )

            patterns = tuple(
                _re().compile(pattern) for pattern in input_regex_patterns
            )

            def copy_item(source, destination):
                if destination.exists() or destination.is_symlink():
                    raise FileExistsError("")

                destination.parent.mkdir(parents=True, exist_ok=True)

                if source.is_symlink():
                    _os().symlink(_os().readlink(source), destination)
                elif source.is_dir():
                    _shutil().copytree(source, destination, symlinks=True)
                else:
                    _shutil().copy2(source, destination, follow_symlinks=False)

            operations = []

            for input_path, output_path in zip(
                input_filesystem_paths,
                output_filesystem_paths,
                strict=True,
            ):
                source = (
                    _pathlib().Path(
                        _os().path.abspath(_os().fspath(input_path))
                    )
                )
                destination = (
                    _pathlib().Path(
                        _os().path.abspath(_os().fspath(output_path))
                    )
                )

                if not source.exists() and not source.is_symlink():
                    return False

                if source == destination:
                    return False

                if source.is_dir() and not source.is_symlink():
                    if destination.is_relative_to(source):
                        return False

                    if source.is_relative_to(destination):
                        return False

                    if not patterns:
                        operations.append((source, destination, True))
                        continue

                    selected_paths = []

                    for path in source.rglob("*"):
                        relative_path = path.relative_to(source).as_posix()

                        if any(pattern.search(relative_path) for pattern in patterns):
                            selected_paths.append(path)

                    selected_paths.sort(
                        key=lambda path: (len(path.parts), path.as_posix())
                    )

                    filtered_paths = []

                    for path in selected_paths:
                        if any(
                            path.is_relative_to(parent)
                            for parent in filtered_paths
                        ):
                            continue
                        filtered_paths.append(path)

                    for path in filtered_paths:
                        target = destination / path.relative_to(source)
                        operations.append(
                            (path, target, path.is_dir() and not path.is_symlink())
                        )

                else:
                    if patterns:
                        return False

                    operations.append((source, destination, False))

            for source, destination, is_directory in operations:
                if destination.exists() or destination.is_symlink():
                    return False

                if is_directory:
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    _shutil().copytree(source, destination, symlinks=True)
                else:
                    copy_item(source, destination)

            return True

        @AbstractManager().apply_method_decorator()
        def list_paths(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            target_filesystem_paths = kwargs.get(
                "target_filesystem_paths",
                ()
            ) or ()
            target_regex_patterns = kwargs.get(
                "target_regex_patterns",
                ()
            ) or ()

            self.throw_if_empty_collection(target_filesystem_paths)

            if isinstance(target_filesystem_paths, str):
                target_filesystem_paths = (target_filesystem_paths,)

            if isinstance(target_regex_patterns, str):
                target_regex_patterns = (target_regex_patterns,)

            compiled_patterns = tuple(
                _re().compile(pattern)
                for pattern in target_regex_patterns
            )

            results = set()
            for target_filesystem_path in target_filesystem_paths:
                root = _pathlib().Path(target_filesystem_path)

                if not root.exists() and not root.is_symlink():
                    continue

                if root.is_file() or root.is_symlink():
                    if not compiled_patterns or any(
                        pattern.search(root.name)
                        for pattern in compiled_patterns
                    ):
                        results.push(root)
                    continue

                for path in sorted(root.rglob("*")):
                    relative_path = path.relative_to(root).as_posix()

                    if compiled_patterns and not any(
                        pattern.search(relative_path)
                        for pattern in compiled_patterns
                    ):
                        continue

                    results.push(root)

            return results




    _FilesystemManager = __FilesystemManager
    _allocate = lambda: None


def FilesystemManager():
    if _FilesystemManager is None:
        _allocate()

    return _FilesystemManager


# FilesystemManager()
