__all__ = (
    "MacrosManager",
)

_re = None
_pathlib = None
_MacrosManager = None
_ImportManager = None
_collections_abc = None
_MacrosPluginDataManager = None
_TextEncodingPluginDataManager = None

def _allocate():
    global _allocate
    global _MacrosManager

    from .abstract_manager import AbstractManager

    class __MacrosManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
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
                    ImportManager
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

        @AbstractManager().apply_method_decorator()
        def _resolve_value(self, value):
            if callable(value):
                return value()

            return value

        @AbstractManager().apply_method_decorator()                                            
        def resolve_values(self, values):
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

            self.throw_if_invalid_instance(
                values,
                (_collections_abc().Mapping)
            )

            for key in values:
                self.throw_if_invalid_instance(key, str)

                if not selected_identifier_pattern.fullmatch(key):
                    raise ValueError(f"'{key}' is an invalid macro name")

            cache = (
                macros_plugin_data_manager
                    .read_collection()
            )

            pending = {
                **cache,
                **values,
            }

            resolved = {}
            visiting = set()

            for root in pending:
                stack = [(root, False)]

                while stack:
                    key, is_resolving = stack.pop()

                    if key in resolved:
                        continue

                    if is_resolving:
                        value = pending[key]

                        if not isinstance(value, str):
                            resolved[key] = self._resolve_value(value)
                        else:
                            def replace(match):
                                dependency = match.group(1)

                                if dependency not in resolved:
                                    return match.group(0)

                                return str(resolved[dependency])

                            resolved[key] = selected_macros_pattern.sub(
                                replace,
                                value,
                            )

                        visiting.remove(key)
                        continue

                    if key in visiting:
                        raise ValueError(
                            f"'{key}' is a circular macro reference"
                        )

                    value = pending[key]

                    if not isinstance(value, str):
                        resolved[key] = self._resolve_value(value)
                        continue

                    visiting.add(key)
                    stack.append((key, True))

                    dependencies = []

                    for match in selected_macros_pattern.finditer(value):
                        dependency = match.group(1)

                        if dependency not in pending:
                            continue

                        if dependency in visiting:
                            raise ValueError(
                                f"'{key}' is a circular macro "
                                f"reference to '{dependency}'"
                            )

                        if dependency not in dependencies:
                            dependencies.append(dependency)

                    for dependency in reversed(dependencies):
                        if dependency not in resolved:
                            stack.append((dependency, False))

            macros_plugin_data_manager.write_collection(resolved)

            return True

        @AbstractManager().apply_method_decorator()
        def parse_value(self, value):
            if isinstance(value, str):
                macros_plugin_data_manager = (
                    _MacrosPluginDataManager()
                        .read_singleton()
                )
                selected_macros_pattern = (
                    macros_plugin_data_manager
                        .read_selected_macros_pattern()
                )
                resolved_collection = (
                    macros_plugin_data_manager
                        .read_collection()
                )

                def replace(match):
                    key = match.group(1)

                    if key not in resolved_collection:
                        return str(match.group(0))

                    return str(
                        self._resolve_value(
                            resolved_collection[key]
                        )
                    )

                return selected_macros_pattern.sub(
                    replace,
                    value,
                )

            if isinstance(value, dict):
                return {
                    key: self.parse_value(
                        child,
                    )
                    for key, child in value.items()
                }

            if isinstance(value, list):
                return [
                    self.parse_value(
                        child,
                    )
                    for child in value
                ]

            if isinstance(value, tuple):
                return tuple(
                    self.parse_value(
                        child,
                    )
                    for child in value
                )

            if isinstance(value, set):
                return {
                    self.parse_value(
                        child,
                    )
                    for child in value
                }

            return value

        @AbstractManager().apply_method_decorator()
        def parse_filesystem_value(
            self,
            filesystem_path,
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
                                    .read_selected_encoding_type()
                            ),
                        )
                    except UnicodeDecodeError:
                        pass
                    else:
                        parsed_file_data = self.parse_value(
                            file_data,
                        )

                        self.throw_if_invalid_instance(parsed_file_data, (str))

                        if parsed_file_data != file_data:
                            current_path.write_text(
                                parsed_file_data,
                                encoding=(
                                    text_encoding_plugin_data_manager
                                        .read_selected_encoding_type()
                                ),
                            )

                    parsed_name = self.parse_value(
                        current_path.name,
                    )

                    self.throw_if_invalid_instance(parsed_name, (str))

                    if parsed_name != current_path.name:
                        current_path = current_path.rename(
                            current_path.with_name(parsed_name),
                        )

                for directory_name in directories:
                    current_path = current_root / directory_name

                    parsed_name = self.parse_value(
                        current_path.name,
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

# def resolve_one(
#     self,
#     key,
#     values,
#     cache,
#     stack,
# ):
#     self.throw_if_invalid_instance(key, (str))
#     self.throw_if_invalid_instance(values, (_collections_abc().Mapping))
#     self.throw_if_invalid_instance(cache, (dict))
#     self.throw_if_invalid_instance(stack, (set))
#     self.throw_if_invalid(key not in values, f"unknown macro '{key}'")

#     if key in cache:
#         return cache[key]

#     frames = [
#         (key, False),
#     ]
#     macros_plugin_data_manager = (
#         _MacrosPluginDataManager()
#             .read_singleton()
#     )
#     selected_macros_pattern = (
#         macros_plugin_data_manager
#             .read_selected_macros_pattern()
#     )

#     while frames:
#         current_key, expanded = frames.pop()

#         if current_key in cache:
#             continue

#         if not expanded:
#             self.throw_if_invalid(
#                 current_key in stack,
#                 f"'{current_key}' is a circular reference"
#             )
#             self.throw_if_invalid(
#                 current_key not in values,
#                 f"'{current_key}' is an unknown macros"
#             )

#             value = values[current_key]

#             if not isinstance(value, str):
#                 cache[current_key] = self._resolve_value(value)
#                 continue

#             stack.add(current_key)

#             frames.append(
#                 (current_key, True),
#             )

#             dependencies = []

#             for match in selected_macros_pattern.finditer(
#                 value,
#             ):
#                 dependency = match.group(1)

#                 self.throw_if_invalid(
#                     dependency not in values,
#                     f"'{current_key}' references unknown "
#                     f"'{dependency}' macros"
#                 )
#                 self.throw_if_invalid(
#                     dependency in stack,
#                     f"'{current_key}' is a circular macro "
#                     f"reference to '{dependency}'"
#                 )

#                 if dependency not in cache:
#                     if dependency not in dependencies:
#                         dependencies.append(dependency)

#             frames.extend(
#                 (dependency, False)
#                 for dependency in reversed(dependencies)
#             )

#         else:
#             value = values[current_key]

#             if not isinstance(value, str):
#                 cache[current_key] = self._resolve_value(value)

#             else:
#                 cache[current_key] = (
#                     selected_macros_pattern.sub(
#                         lambda match: str(cache[match.group(1)]),
#                         value,
#                     )
#                 )

#             stack.remove(current_key)

#     return cache[key]
