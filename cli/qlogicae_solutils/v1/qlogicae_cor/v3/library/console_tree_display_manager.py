__all__ = (
    "ConsoleTreeDisplayManager",
)

_ConsoleTreeDisplayManager = None
_ImportManager = None

_collections = None
_AnsiManager = None
_AnsiPluginDataManager = None
_ConsoleThemePluginDataManager = None
_ConsoleTreeDisplayPluginDataManager = None


def _allocate():
    global _allocate
    global _ConsoleTreeDisplayManager

    from .abstract_manager import AbstractManager

    class __ConsoleTreeDisplayManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _collections
                global _AnsiManager
                global _AnsiPluginDataManager
                global _ConsoleThemePluginDataManager
                global _ConsoleTreeDisplayPluginDataManager

                _ImportManager = (
                    ImportManager
                )

                _collections = (
                    _ImportManager().read_singleton().import_module(
                        path="collections",
                    )
                )
                _ConsoleThemePluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.console_theme_plugin_data_manager",
                        member="ConsoleThemePluginDataManager",
                        is_member_callable=True
                    )
                )
                _ConsoleTreeDisplayPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.console_tree_display_plugin_data_manager",
                        member="ConsoleTreeDisplayPluginDataManager",
                        is_member_callable=True,
                    )
                )
                _AnsiManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.ansi_manager",
                        member="AnsiManager",
                        is_member_callable=True,
                    )
                )
                _AnsiPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.ansi_plugin_data_manager",
                        member="AnsiPluginDataManager",
                        is_member_callable=True,
                    )
                )

            return True

        def display_tree(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            data = (
                kwargs.get("data", {}) or {}
            )
            self.throw_if_invalid_instance(data, (dict))
            if not data:
                return True
            
            console_theme_plugin_data_manager = (
                _ConsoleThemePluginDataManager()
                    .read_singleton()
            )
            theme_selection = (
                console_theme_plugin_data_manager.read_selection()
            )

            theme_name = (
                kwargs.get(
                    "theme_name",
                    theme_selection
                ) or theme_selection
            )
            self.throw_if_invalid_instance(theme_name, (str))
            self.throw_if_undefined(theme_name)

            option_name = (
                kwargs.get("option_name", "default") or "default"
            )
            self.throw_if_invalid_instance(option_name, (str))
            self.throw_if_undefined(option_name)

            ansi_manager = (
                _AnsiManager()
                    .read_singleton()
            )
            ansi_plugin_data_manager = (
                _AnsiPluginDataManager()
                    .read_singleton()
            )
            console_tree_display_plugin_data_manager = (
                _ConsoleTreeDisplayPluginDataManager()
                    .read_singleton()
            )

            options = (
                console_tree_display_plugin_data_manager
                    .read_theme_option(
                        theme_name,
                        option_name,
                    )
            )
            is_skipped = (
                console_tree_display_plugin_data_manager
                    .read_component_tree_property(
                        options,
                        "is_skipped"
                    )            
            )
            indent_count = (
                console_tree_display_plugin_data_manager
                    .read_component_tree_property(
                        options,
                        "indent_count"
                    )            
            )
            maximum_depth = (
                console_tree_display_plugin_data_manager
                    .read_component_tree_property(
                        options,
                        "maximum_depth"
                    )            
            )
            vertical_space_count = (
                console_tree_display_plugin_data_manager
                    .read_component_tree_property(
                        options,
                        "vertical_space_count"
                    )            
            )
            component_branch_ansi_properties = (
                console_tree_display_plugin_data_manager
                    .read_component_tree_property(
                        options,
                        "component_branch_ansi_properties"
                    )            
            )
            component_key_ansi_properties = (
                console_tree_display_plugin_data_manager
                    .read_component_tree_property(
                        options,
                        "component_key_ansi_properties"
                    )            
            )
            component_value_ansi_properties = (
                console_tree_display_plugin_data_manager
                    .read_component_tree_property(
                        options,
                        "component_value_ansi_properties"
                    )            
            )
            component_elipses_ansi_properties = (
                console_tree_display_plugin_data_manager
                    .read_component_tree_property(
                        options,
                        "component_elipses_ansi_properties"
                    )            
            )
            special_characters = (
                ansi_plugin_data_manager
                    .read_special_characters()            
            )

            active = set()

            def scalar(value):
                if value is None:
                    return "null"

                if value is True:
                    return "true"

                if value is False:
                    return "false"

                if isinstance(value, str):
                    if not value:
                        return "''"

                    if "\n" in value:
                        return repr(value)

                    if any(
                        character in value
                        for character in special_characters
                    ):
                        return repr(value)

                    return value

                if isinstance(value, bytes):
                    return repr(value)

                if isinstance(value, (int, float, complex)):
                    return str(value)

                try:
                    return repr(value)
                except Exception as exception:
                    return (
                        f"<{type(value).__name__}: "
                        f"repr failed ({type(exception).__name__})>"
                    )

            def is_set(value):
                return isinstance(value, (set, frozenset))

            def is_sequence(value):
                return (
                    isinstance(value, _collections().abc.Sequence)
                    and not isinstance(
                        value,
                        (str, bytes, bytearray)
                    )
                )

            def get_attributes(value):
                attributes = {}

                try:
                    attributes.update(vars(value))
                except (TypeError, AttributeError):
                    pass

                for cls in type(value).__mro__:
                    slots = getattr(cls, "__slots__", ())

                    if isinstance(slots, str):
                        slots = (slots,)

                    for name in slots:
                        if name in ("__dict__", "__weakref__"):
                            continue

                        attributes[name] = getattr(value, name, None)

                return attributes

            def tree_prefix(prefixes):
                result = ""

                for has_next in prefixes:
                    if has_next:
                        result += (
                            ansi_manager.apply_properties_to_text({
                                "text": ("│" + " " * max(indent_count - 1, 0)),
                                "ansi_properties": (
                                    component_branch_ansi_properties
                                )
                            })
                        )
                    else:
                        result += " " * indent_count

                return result

            def tree_branch(is_last):
                return (
                    ansi_manager.apply_properties_to_text({
                        "text": "└── " if is_last else "├── ",
                        "ansi_properties": (
                            component_branch_ansi_properties
                        )
                    })
                )            

            def print_line(
                prefixes,
                is_last,
                text,
                *,
                root=False
            ):
                if root:
                    if is_skipped:
                        print(text)
                    else:
                        input(text)

                    return

                output = (
                    tree_prefix(prefixes)
                    + tree_branch(is_last)
                    + text
                )

                if is_skipped:
                    print(output)
                else:
                    input(output)

            def print_spacing(prefixes):
                for _ in range(max(vertical_space_count, 0)):
                    print(
                        tree_prefix(prefixes)
                        + ansi_manager.apply_properties_to_text({
                            "text": "|",
                            "ansi_properties": (
                                component_branch_ansi_properties
                            )
                        })
                    )

            def push_spacing(stack, prefixes):
                if vertical_space_count <= 0:
                    return

                stack.append((
                    "space",
                    None,
                    0,
                    prefixes,
                    True,
                    None,
                ))

            def push_children(
                stack,
                items,
                prefixes,
                depth,
            ):
                for index in range(len(items) - 1, -1, -1):
                    label, item = items[index]

                    child_is_last = index == len(items) - 1

                    if not child_is_last:
                        push_spacing(stack, prefixes)

                    stack.append((
                        "render",
                        item,
                        depth + 1,
                        prefixes,
                        child_is_last,
                        label,
                    ))

            stack = [
                (
                    "render",
                    data,
                    0,
                    (),
                    True,
                    None,
                )
            ]

            while stack:
                (
                    action,
                    current,
                    depth,
                    prefixes,
                    is_last,
                    label,
                ) = stack.pop()

                if action == "space":
                    print_spacing(prefixes)
                    continue

                if action == "exit":
                    active.remove(id(current))
                    continue

                if (
                    maximum_depth is not None
                    and depth > maximum_depth
                ):
                    text = (
                        ansi_manager.apply_properties_to_text({
                            "text": "...",
                            "ansi_properties": (
                                component_elipses_ansi_properties
                            )
                        }),
                    )

                    if label is not None:
                        text = f"{label} {text}"

                    print_line(
                        prefixes,
                        is_last,
                        text,
                    )

                    continue

                current_id = id(current)

                if current_id in active:
                    text = (
                        ansi_manager.apply_properties_to_text({
                            "text": f"'{type(current).__name__} recursive'",
                            "ansi_properties": (
                                component_value_ansi_properties
                            )
                        })
                    )

                    if label is not None:
                        text = f"{label} {text}"

                    print_line(
                        prefixes,
                        is_last,
                        text,
                    )

                    continue

                if isinstance(current, _collections().abc.Mapping):
                    items = list(current.items())

                    if not items:
                        text = (
                            ansi_manager.apply_properties_to_text({
                                "text": "{}",
                                "ansi_properties": (
                                    component_value_ansi_properties
                                )
                            })
                        )

                        if label is not None:
                            text = f"{label} {text}"

                        print_line(
                            prefixes,
                            is_last,
                            text,
                        )

                        continue

                    if label is not None:
                        print_line(
                            prefixes,
                            is_last,
                            label,
                        )

                    child_prefixes = (
                        prefixes
                        if depth == 0
                        else prefixes + (not is_last,)
                    )

                    active.add(current_id)

                    stack.append((
                        "exit",
                        current,
                        0,
                        (),
                        True,
                        None,
                    ))

                    children = [
                        (
                            ansi_manager.apply_properties_to_text({
                                "text": scalar(key),
                                "ansi_properties": (
                                    component_key_ansi_properties
                                )
                            }),
                            item,
                        )
                        for key, item in items
                    ]

                    push_children(
                        stack,
                        children,
                        child_prefixes,
                        depth,
                    )

                    continue

                if is_sequence(current):
                    if not current:
                        text = (
                            ansi_manager.apply_properties_to_text({
                                "text": "[]",
                                "ansi_properties": (
                                    component_value_ansi_properties
                                )
                            })
                        )

                        if label is not None:
                            text = f"{label} {text}"

                        print_line(
                            prefixes,
                            is_last,
                            text,
                        )

                        continue

                    if label is not None:
                        print_line(
                            prefixes,
                            is_last,
                            label,
                        )

                    child_prefixes = (
                        prefixes
                        if depth == 0
                        else prefixes + (not is_last,)
                    )

                    active.add(current_id)

                    stack.append((
                        "exit",
                        current,
                        0,
                        (),
                        True,
                        None,
                    ))

                    children = [
                        (None, item)
                        for item in current
                    ]

                    push_children(
                        stack,
                        children,
                        child_prefixes,
                        depth,
                    )

                    continue

                if is_set(current):
                    if not current:
                        text = (
                            ansi_manager.apply_properties_to_text({
                                "text": "set()",
                                "ansi_properties": (
                                    component_value_ansi_properties
                                )
                            })
                        )

                        if label is not None:
                            text = f"{label} {text}"

                        print_line(
                            prefixes,
                            is_last,
                            text,
                        )

                        continue

                    if label is not None:
                        print_line(
                            prefixes,
                            is_last,
                            label,
                        )

                    child_prefixes = (
                        prefixes
                        if depth == 0
                        else prefixes + (not is_last,)
                    )

                    active.add(current_id)

                    stack.append((
                        "exit",
                        current,
                        0,
                        (),
                        True,
                        None,
                    ))

                    children = [
                        (None, item)
                        for item in current
                    ]

                    push_children(
                        stack,
                        children,
                        child_prefixes,
                        depth,
                    )

                    continue

                attributes = get_attributes(current)

                if attributes:
                    if label is not None:
                        print_line(
                            prefixes,
                            is_last,
                            label,
                        )

                    child_prefixes = (
                        prefixes
                        if depth == 0
                        else prefixes + (not is_last,)
                    )

                    active.add(current_id)

                    stack.append((
                        "exit",
                        current,
                        0,
                        (),
                        True,
                        None,
                    ))

                    children = [
                        (
                            ansi_manager.apply_properties_to_text({
                                "text": name,
                                "ansi_properties": (
                                    component_key_ansi_properties
                                )
                            }),                      
                            item,
                        )
                        for name, item in attributes.items()
                    ]

                    push_children(
                        stack,
                        children,
                        child_prefixes,
                        depth,
                    )

                    continue

                text = (
                    ansi_manager.apply_properties_to_text({
                        "text": scalar(current),
                        "ansi_properties": (
                            component_value_ansi_properties
                        )
                    })
                )

                if label is not None:
                    text = f"{label} {text}"

                print_line(
                    prefixes,
                    is_last,
                    text,
                    root=(
                        not prefixes
                        and label is None
                    ),
                )

            print()

            return True


    _ConsoleTreeDisplayManager = __ConsoleTreeDisplayManager
    _allocate = lambda: None


def ConsoleTreeDisplayManager():
    if _ConsoleTreeDisplayManager is None:
        _allocate()

    return _ConsoleTreeDisplayManager


# ConsoleTreeDisplayManager().read_singleton()
