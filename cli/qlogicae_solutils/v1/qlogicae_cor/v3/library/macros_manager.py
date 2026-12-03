__all__ = (
    "MacrosManager",
)

_re = None
_pathlib = None
_MacrosManager = None
_collections_abc = None
_MacrosPluginDataManager = None
_TextEncodingPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _MacrosManager

    from .abstract_manager import AbstractManager

    class __MacrosManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _re
                global _pathlib
                global _collections_abc
                global _MacrosPluginDataManager
                global _TextEncodingPluginDataManager

                _ImportManager = (
                    ImportManager()
                )

                _re = (
                    _ImportManager().read_singleton().import_module(
                        path="re"
                    )
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib"
                    )
                )
                _collections_abc = (
                    _ImportManager().read_singleton().import_module(
                        path="collections.abc"
                    )
                )
                _MacrosPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.macros_plugin_data_manager",
                        member="MacrosPluginDataManager",
                        is_member_callable=True
                    )
                )
                _TextEncodingPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.text_encoding_plugin_data_manager",
                        member="TextEncodingPluginDataManager",
                        is_member_callable=True
                    )
                )

            return True

        def _resolve_value(self, value):
            if callable(value):
                return value()

            return value

        def resolve_many(self, values):
            macros_plugin_data_manager = (
                _MacrosPluginDataManager()
                    .read_singleton()
            )

            selected_identifier_pattern = (
                macros_plugin_data_manager
                    .read_selected_identifier_pattern()
            )
            selected_macros_pattern = (
                macros_plugin_data_manager
                    .read_selected_macros_pattern()
            )

            self.throw_if_invalid_instance(values, (_collections_abc().Mapping))

            for key in values:
                self.throw_if_invalid_instance(key, str)

                if not selected_identifier_pattern.fullmatch(key):
                    raise ValueError(f"'{key}' is an invalid macro name")

            cache = {}

            for root in values:
                if root in cache:
                    continue

                stack = [root]
                visiting = set()

                while stack:
                    key = stack[-1]

                    if key in cache:
                        stack.pop()
                        visiting.discard(key)
                        continue

                    if key not in values:
                        raise ValueError(f"'{key}' is an unknown macro")

                    value = values[key]

                    if not isinstance(value, str):
                        cache[key] = self._resolve_value(value)
                        stack.pop()
                        visiting.discard(key)
                        continue

                    visiting.add(key)

                    dependencies = []

                    for match in selected_macros_pattern.finditer(
                        value,
                    ):
                        dependency = match.group(1)

                        if dependency in cache:
                            continue

                        if dependency not in values:
                            raise ValueError(
                                f"'{key}' references unknown "
                                f"macro "f"'{dependency}'"
                            )

                        if dependency in visiting:
                            raise ValueError(
                                f"'{key}' is a circular macro "
                                f"reference to '{dependency}'"
                            )

                        if dependency not in dependencies:
                            dependencies.append(dependency)

                    if dependencies:
                        stack.extend(reversed(dependencies))
                        continue

                    def replace(match):
                        dependency = match.group(1)
                        return str(cache[dependency])

                    cache[key] = selected_macros_pattern.sub(
                        replace,
                        value,
                    )

                    stack.pop()
                    visiting.remove(key)

            return cache

        def resolve_one(
            self,
            key,
            values,
            cache,
            stack,
        ):
            self.throw_if_invalid_instance(key, (str))
            self.throw_if_invalid_instance(values, (_collections_abc().Mapping))
            self.throw_if_invalid_instance(cache, (dict))
            self.throw_if_invalid_instance(stack, (set))
            self.throw_if_invalid(key not in values, f"unknown macro '{key}'")

            if key in cache:
                return cache[key]

            frames = [
                (key, False),
            ]
            macros_plugin_data_manager = (
                _MacrosPluginDataManager()
                    .read_singleton()
            )
            selected_macros_pattern = (
                macros_plugin_data_manager
                    .read_selected_macros_pattern()
            )

            while frames:
                current_key, expanded = frames.pop()

                if current_key in cache:
                    continue

                if not expanded:
                    self.throw_if_invalid(
                        current_key in stack,
                        f"'{current_key}' is a circular reference"
                    )
                    self.throw_if_invalid(
                        current_key not in values,
                        f"'{current_key}' is an unknown macros"
                    )

                    value = values[current_key]

                    if not isinstance(value, str):
                        cache[current_key] = self._resolve_value(value)
                        continue

                    stack.add(current_key)

                    frames.append(
                        (current_key, True),
                    )

                    dependencies = []

                    for match in selected_macros_pattern.finditer(
                        value,
                    ):
                        dependency = match.group(1)

                        self.throw_if_invalid(
                            dependency not in values,
                            f"'{current_key}' references unknown "
                            f"'{dependency}' macros"
                        )
                        self.throw_if_invalid(
                            dependency in stack,
                            f"'{current_key}' is a circular macro "
                            f"reference to '{dependency}'"
                        )

                        if dependency not in cache:
                            if dependency not in dependencies:
                                dependencies.append(dependency)

                    frames.extend(
                        (dependency, False)
                        for dependency in reversed(dependencies)
                    )

                else:
                    value = values[current_key]

                    if not isinstance(value, str):
                        cache[current_key] = self._resolve_value(value)

                    else:
                        cache[current_key] = (
                            selected_macros_pattern.sub(
                                lambda match: str(cache[match.group(1)]),
                                value,
                            )
                        )

                    stack.remove(current_key)

            return cache[key]

        def parse_many(self, values, resolved):
            return self.parse_one(
                values,
                resolved,
            )

        def parse_one(self, value, resolved):
            if isinstance(value, str):
                macros_plugin_data_manager = (
                    _MacrosPluginDataManager()
                        .read_singleton()
                )
                selected_macros_pattern = (
                    macros_plugin_data_manager
                        .read_selected_macros_pattern()
                )

                def replace(match):
                    key = match.group(1)

                    if key not in resolved:
                        return str(match.group(0))

                    return str(
                        self._resolve_value(
                            resolved[key]
                        )
                    )

                return selected_macros_pattern.sub(
                    replace,
                    value,
                )

            if isinstance(value, dict):
                return {
                    key: self.parse_one(
                        child,
                        resolved,
                    )
                    for key, child in value.items()
                }

            if isinstance(value, list):
                return [
                    self.parse_one(
                        child,
                        resolved,
                    )
                    for child in value
                ]

            if isinstance(value, tuple):
                return tuple(
                    self.parse_one(
                        child,
                        resolved,
                    )
                    for child in value
                )

            if isinstance(value, set):
                return {
                    self.parse_one(
                        child,
                        resolved,
                    )
                    for child in value
                }

            return value

        def parse_filesystem(
            self,
            filesystem_path,
            workspace_macros,
        ):
            root = _pathlib().Path(filesystem_path)

            text_encoding_plugin_data_manager = (
                _TextEncodingPluginDataManager()
                    .read_singleton()
            )

            for current_root, directories, files in root.walk(
                top_down=False,
            ):
                current_root = _pathlib().Path(current_root)

                for file_name in files:
                    current_path = current_root / file_name

                    try:
                        file_data = current_path.read_text(
                            encoding=(
                                text_encoding_plugin_data_manager
                                    .read_selected_encoding_type()()
                            ),
                        )
                    except UnicodeDecodeError:
                        pass
                    else:
                        parsed_file_data = self.parse_one(
                            file_data,
                            workspace_macros,
                        )

                        self.throw_if_invalid_instance(parsed_file_data, (str))

                        if parsed_file_data != file_data:
                            current_path.write_text(
                                parsed_file_data,
                                encoding=(
                                    text_encoding_plugin_data_manager
                                        .read_selected_encoding_type()()
                                ),
                            )

                    parsed_name = self.parse_one(
                        current_path.name,
                        workspace_macros,
                    )

                    self.throw_if_invalid_instance(parsed_name, (str))

                    if parsed_name != current_path.name:
                        current_path = current_path.rename(
                            current_path.with_name(parsed_name),
                        )

                for directory_name in directories:
                    current_path = current_root / directory_name

                    parsed_name = self.parse_one(
                        current_path.name,
                        workspace_macros,
                    )

                    self.throw_if_invalid_instance(parsed_name, (str))

                    if parsed_name != current_path.name:
                        current_path.rename(
                            current_path.with_name(parsed_name),
                        )

            return True

    _MacrosManager = __MacrosManager
    _allocate = lambda: None


def MacrosManager():
    if _MacrosManager is None:
        _allocate()

    return _MacrosManager

# MacrosManager().read_singleton()
