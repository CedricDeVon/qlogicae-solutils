__all__ = (
    "FilesystemManager",
)

_FilesystemManager = None
_ExternalDependencyManager = None

_os = None
_re = None
_shutil = None
_pathlib = None
_FilesystemDataManager = None
_TextEncodingDataManager = None


def _allocate():
    global _allocate
    global _FilesystemManager

    from .abstract_manager import AbstractManager

    class __FilesystemManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _os
                global _re
                global _shutil
                global _pathlib
                global _FilesystemDataManager
                global _TextEncodingDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _os = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="os",
                    )
                )
                _re = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="re",
                    )
                )
                _shutil = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="shutil",
                    )
                )
                _pathlib = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="pathlib",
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
                _TextEncodingDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.text_encoding_data_manager",
                            member="TextEncodingDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        def throw_if_filesystem_path_invalid(self, value):
            if not isinstance(value, (str, _pathlib().Path)):
                raise ValueError("")

            path = _pathlib().Path(value)

            if not path.exists():
                raise ValueError("")

            return False

        def throw_if_file_path_invalid(self, value):
            if not isinstance(value, (str, _pathlib().Path)):
                raise ValueError("")

            path = _pathlib().Path(value)

            if not path.is_file():
                raise ValueError("")

            return False

        def throw_if_folder_path_invalid(self, value):
            if not isinstance(value, (str, _pathlib().Path)):
                raise ValueError("")

            path = _pathlib().Path(value)

            if not path.is_dir():
                raise ValueError("")

            return False

        def is_filesystem_path_valid(self, value):
            if not isinstance(value, (str, _pathlib().Path)):
                raise ValueError("")

            result = _pathlib().Path(value).exists()
            return result

        def is_file_path_valid(self, value):
            if not isinstance(value, (str, _pathlib().Path)):
                raise ValueError("")

            result = _pathlib().Path(value).is_file()
            return result

        def is_folder_path_valid(self, value):
            if not isinstance(value, (str, _pathlib().Path)):
                raise ValueError("")

            result = _pathlib().Path(value).is_dir()
            return result

        def create_files(self, kwargs):
            if not isinstance(kwargs, dict) or not kwargs:
                raise ValueError("")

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
                    _TextEncodingDataManager()
                        .read_singleton()
                        .read_selected_encoding_type()
                )

            if not target_filesystem_paths:
                raise ValueError("")

            if not isinstance(content, str):
                raise TypeError("")

            if not isinstance(is_overwrite_enabled, bool):
                raise TypeError("")

            for target_filesystem_path in target_filesystem_paths:
                if not target_filesystem_path:
                    raise TypeError("")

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

        def create_folders(self, kwargs):
            if not isinstance(kwargs, dict) or not kwargs:
                raise ValueError("")

            target_filesystem_paths = kwargs.get(
                "target_filesystem_paths",
                ()
            ) or ()

            if not target_filesystem_paths:
                raise ValueError("")

            for target_filesystem_path in target_filesystem_paths:
                if not target_filesystem_path:
                    continue

                _pathlib().Path(target_filesystem_path).mkdir(
                    parents=True,
                    exist_ok=True
                )

            return True

        def remove_paths(self, kwargs):
            if not isinstance(kwargs, dict) or not kwargs:
                raise ValueError("")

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

            filesystem_data_manager = (
                _FilesystemDataManager()
                    .read_singleton()
            )
            default_remove_excluded_filesystem_paths = (
                filesystem_data_manager
                    .read_default_remove_excluded_filesystem_paths()
            )
            excluded_filesystem_paths = (
                tuple(default_remove_excluded_filesystem_paths) +
                tuple(excluded_filesystem_paths)
            )

            if not target_filesystem_paths:
                raise ValueError("")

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

        def move_path(self, kwargs):
            if not isinstance(kwargs, dict) or not kwargs:
                raise ValueError("")

            input_filesystem_path = kwargs.get("input_filesystem_path", "") or ""
            output_filesystem_path = kwargs.get("output_filesystem_path", "") or ""
            input_regex_patterns = kwargs.get("input_regex_patterns", ()) or ()

            if not input_filesystem_path:
                raise ValueError("")

            if not output_filesystem_path:
                raise ValueError("")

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

        def copy_paths(self, kwargs):
            if not isinstance(kwargs, dict) or not kwargs:
                raise ValueError("")

            input_filesystem_paths = kwargs.get("input_filesystem_paths", ()) or ()
            output_filesystem_paths = kwargs.get("output_filesystem_paths", ()) or ()
            input_regex_patterns = kwargs.get("input_regex_patterns", ()) or ()

            if not input_filesystem_paths:
                raise ValueError("")

            if not output_filesystem_paths:
                raise ValueError("")

            def normalize(value):
                if isinstance(value, (str, _pathlib().Path)):
                    return (value,)
                return tuple(value)

            input_filesystem_paths = normalize(input_filesystem_paths)
            output_filesystem_paths = normalize(output_filesystem_paths)
            input_regex_patterns = normalize(input_regex_patterns)

            if len(input_filesystem_paths) != len(output_filesystem_paths):
                raise ValueError("")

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

        def list_paths(self, kwargs):
            if not isinstance(kwargs, dict) or not kwargs:
                raise ValueError("")

            target_filesystem_paths = kwargs.get(
                "target_filesystem_paths",
                ()
            ) or ()
            target_regex_patterns = kwargs.get(
                "target_regex_patterns",
                ()
            ) or ()

            if not target_filesystem_paths:
                raise ValueError("")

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
