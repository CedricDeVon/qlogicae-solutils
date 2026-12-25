__all__ = (
    "ConsoleDisplayManager",
)

_ConsoleDisplayManager = None
_ExternalDependencyManager = None

_collections = None
_ScriptProcessDataManager = None
_ConsoleLogDataManager = None


def _allocate():
    global _allocate
    global _ConsoleDisplayManager

    from .abstract_manager import AbstractManager

    class __ConsoleDisplayManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

    _ConsoleDisplayManager = __ConsoleDisplayManager
    _allocate = lambda: None


def ConsoleDisplayManager():
    if _ConsoleDisplayManager is None:
        _allocate()

    return _ConsoleDisplayManager

# ConsoleDisplayManager().read_singleton()



        # def construct(self):
        #     global _ExternalDependencyManager

        #     if not _ExternalDependencyManager:
        #         from .external_dependency_manager import ExternalDependencyManager

        #         global _collections
        #         global _ScriptProcessDataManager
        #         global _ConsoleLogDataManager

        #         _ExternalDependencyManager = (
        #             ExternalDependencyManager
        #         )

        #         _collections = (
        #             _ExternalDependencyManager().read_singleton().import_module(
        #                 path="collections",
        #             )
        #         )
        #         _ConsoleLogDataManager = (
        #             _ExternalDependencyManager().read_singleton().import_module(
        #                 path="qlogicae_cor.v3.library.console_display_data_manager",
        #                 member="ConsoleLogDataManager",
        #                 is_member_callable=True
        #             )
        #         )
        #         _ScriptProcessDataManager = (
        #             _ExternalDependencyManager().read_singleton().import_module(
        #                 path="qlogicae_cor.v3.library.script_process_data_manager",
        #                 member="ScriptProcessDataManager",
        #                 is_member_callable=True,
        #             )
        #         )

        #     return True

        # def clear_console_lines(self, count):
        #     if not isinstance(count, (int)):
        #         raise TypeError("")

        #     script_process_data_manager = (
        #         _ScriptProcessDataManager()
        #             .read_singleton()
        #     )
        #     if (
        #         not script_process_data_manager
        #             .read_is_terminal_connection_enabled()
        #     ):
        #         return True

        #     for _ in range(count):
        #         print("\033[1A\033[2K", end="", flush=True)

        #     return True

        # def clear_console_screen(self):
        #     script_process_data_manager = (
        #         _ScriptProcessDataManager()
        #             .read_singleton()
        #     )
        #     if (
        #         not script_process_data_manager
        #             .read_is_terminal_connection_enabled()
        #     ):
        #         return True

        #     print("\033[2J\033[H", end="", flush=True)

        #     return True

        # def format_text_color(self, color, value, reset):
        #     return f"{color}{value}{reset}"

        # def format_object_tree_item_key_color(self, value):
        #     console_display_data_manager = (
        #         _ConsoleLogDataManager()
        #             .read_singleton()
        #     )

        #     return (
        #         self.format_text_color(
        #             console_display_data_manager.read_theme_style_option({
        #                 "option_name": "base_1"
        #             }),
        #             value,
        #             console_display_data_manager.read_color_code(
        #                 "reset"
        #             )
        #         )
        #     )

        # def format_object_tree_item_value_color(self, value):
        #     console_display_data_manager = (
        #         _ConsoleLogDataManager()
        #             .read_singleton()
        #     )

        #     return (
        #         self.format_text_color(
        #             console_display_data_manager.read_theme_style_option({
        #                 "option_name": "highlight_1"
        #             }),
        #             value,
        #             console_display_data_manager.read_color_code(
        #                 "reset"
        #             )
        #         )
        #     )

        # def format_object_tree_branch(self, value):
        #     console_display_data_manager = (
        #         _ConsoleLogDataManager()
        #             .read_singleton()
        #     )

        #     return (
        #         self.format_text_color(
        #             console_display_data_manager.read_theme_style_option({
        #                 "option_name": "base_2"
        #             }),
        #             value,
        #             console_display_data_manager.read_color_code(
        #                 "reset"
        #             )
        #         )
        #     )

        # def display_object_tree(self, kwargs):
        #     if not isinstance(kwargs, dict):
        #         raise TypeError("'kwargs' must be a dictionary")

        #     value = kwargs.get("data", {}) or {}
        #     if not value:
        #         return True

        #     console_display_data_manager = (
        #         _ConsoleLogDataManager()
        #             .read_singleton()
        #     )

        #     is_skipped = (
        #         console_display_data_manager
        #             .read_theme_object_tree_option({
        #                 "option_name": "is_skipped"
        #             })
        #     )

        #     indent_count = (
        #         console_display_data_manager
        #             .read_theme_object_tree_option({
        #                 "option_name": "indent_count"
        #             })
        #     )

        #     maximum_depth = (
        #         console_display_data_manager
        #             .read_theme_object_tree_option({
        #                 "option_name": "maximum_depth"
        #             })
        #     )

        #     vertical_space_count = (
        #         console_display_data_manager
        #             .read_theme_object_tree_option({
        #                 "option_name": "vertical_space_count"
        #             })
        #     )

        #     special_characters = (
        #         console_display_data_manager
        #             .read_special_characters()
        #     )

        #     active = set()

        #     def scalar(value):
        #         if value is None:
        #             return "null"

        #         if value is True:
        #             return "true"

        #         if value is False:
        #             return "false"

        #         if isinstance(value, str):
        #             if not value:
        #                 return "''"

        #             if "\n" in value:
        #                 return repr(value)

        #             if any(
        #                 character in value
        #                 for character in special_characters
        #             ):
        #                 return repr(value)

        #             return value

        #         if isinstance(value, bytes):
        #             return repr(value)

        #         if isinstance(value, (int, float, complex)):
        #             return str(value)

        #         try:
        #             return repr(value)
        #         except Exception as exception:
        #             return (
        #                 f"<{type(value).__name__}: "
        #                 f"repr failed ({type(exception).__name__})>"
        #             )

        #     def is_set(value):
        #         return isinstance(value, (set, frozenset))

        #     def is_sequence(value):
        #         return (
        #             isinstance(value, _collections().abc.Sequence)
        #             and not isinstance(
        #                 value,
        #                 (str, bytes, bytearray)
        #             )
        #         )

        #     def get_attributes(value):
        #         attributes = {}

        #         try:
        #             attributes.update(vars(value))
        #         except (TypeError, AttributeError):
        #             pass

        #         for cls in type(value).__mro__:
        #             slots = getattr(cls, "__slots__", ())

        #             if isinstance(slots, str):
        #                 slots = (slots,)

        #             for name in slots:
        #                 if name in ("__dict__", "__weakref__"):
        #                     continue

        #                 attributes[name] = getattr(value, name, None)

        #         return attributes

        #     def tree_prefix(prefixes):
        #         result = ""

        #         for has_next in prefixes:
        #             if has_next:
        #                 result += self.format_object_tree_branch(
        #                     "│" + " " * max(indent_count - 1, 0)
        #                 )
        #             else:
        #                 result += " " * indent_count

        #         return result

        #     def tree_branch(is_last):
        #         return self.format_object_tree_branch(
        #             "└── " if is_last else "├── "
        #         )

        #     def print_line(
        #         prefixes,
        #         is_last,
        #         text,
        #         *,
        #         root=False
        #     ):
        #         if root:
        #             if is_skipped:
        #                 print(text)
        #             else:
        #                 input(text)

        #             return

        #         output = (
        #             tree_prefix(prefixes)
        #             + tree_branch(is_last)
        #             + text
        #         )

        #         if is_skipped:
        #             print(output)
        #         else:
        #             input(output)

        #     def print_spacing(prefixes):
        #         for _ in range(max(vertical_space_count, 0)):
        #             print(
        #                 tree_prefix(prefixes)
        #                 + self.format_object_tree_branch("│")
        #             )

        #     def push_spacing(stack, prefixes):
        #         if vertical_space_count <= 0:
        #             return

        #         stack.append((
        #             "space",
        #             None,
        #             0,
        #             prefixes,
        #             True,
        #             None,
        #         ))

        #     def push_children(
        #         stack,
        #         items,
        #         prefixes,
        #         depth,
        #     ):
        #         for index in range(len(items) - 1, -1, -1):
        #             label, item = items[index]

        #             child_is_last = index == len(items) - 1

        #             if not child_is_last:
        #                 push_spacing(stack, prefixes)

        #             stack.append((
        #                 "render",
        #                 item,
        #                 depth + 1,
        #                 prefixes,
        #                 child_is_last,
        #                 label,
        #             ))

        #     stack = [
        #         (
        #             "render",
        #             value,
        #             0,
        #             (),
        #             True,
        #             None,
        #         )
        #     ]

        #     while stack:
        #         (
        #             action,
        #             current,
        #             depth,
        #             prefixes,
        #             is_last,
        #             label,
        #         ) = stack.pop()

        #         if action == "space":
        #             print_spacing(prefixes)
        #             continue

        #         if action == "exit":
        #             active.remove(id(current))
        #             continue

        #         if (
        #             maximum_depth is not None
        #             and depth > maximum_depth
        #         ):
        #             text = self.format_object_tree_branch("...")

        #             if label is not None:
        #                 text = f"{label} {text}"

        #             print_line(
        #                 prefixes,
        #                 is_last,
        #                 text,
        #             )

        #             continue

        #         current_id = id(current)

        #         if current_id in active:
        #             text = self.format_object_tree_item_value_color(
        #                 f"'{type(current).__name__} recursive'"
        #             )

        #             if label is not None:
        #                 text = f"{label} {text}"

        #             print_line(
        #                 prefixes,
        #                 is_last,
        #                 text,
        #             )

        #             continue

        #         if isinstance(current, _collections().abc.Mapping):
        #             items = list(current.items())

        #             if not items:
        #                 text = self.format_object_tree_item_value_color("{}")

        #                 if label is not None:
        #                     text = f"{label} {text}"

        #                 print_line(
        #                     prefixes,
        #                     is_last,
        #                     text,
        #                 )

        #                 continue

        #             if label is not None:
        #                 print_line(
        #                     prefixes,
        #                     is_last,
        #                     label,
        #                 )

        #             child_prefixes = (
        #                 prefixes
        #                 if depth == 0
        #                 else prefixes + (not is_last,)
        #             )

        #             active.add(current_id)

        #             stack.append((
        #                 "exit",
        #                 current,
        #                 0,
        #                 (),
        #                 True,
        #                 None,
        #             ))

        #             children = [
        #                 (
        #                     self.format_object_tree_item_key_color(
        #                         scalar(key)
        #                     ),
        #                     item,
        #                 )
        #                 for key, item in items
        #             ]

        #             push_children(
        #                 stack,
        #                 children,
        #                 child_prefixes,
        #                 depth,
        #             )

        #             continue

        #         if is_sequence(current):
        #             if not current:
        #                 text = self.format_object_tree_item_value_color("[]")

        #                 if label is not None:
        #                     text = f"{label} {text}"

        #                 print_line(
        #                     prefixes,
        #                     is_last,
        #                     text,
        #                 )

        #                 continue

        #             if label is not None:
        #                 print_line(
        #                     prefixes,
        #                     is_last,
        #                     label,
        #                 )

        #             child_prefixes = (
        #                 prefixes
        #                 if depth == 0
        #                 else prefixes + (not is_last,)
        #             )

        #             active.add(current_id)

        #             stack.append((
        #                 "exit",
        #                 current,
        #                 0,
        #                 (),
        #                 True,
        #                 None,
        #             ))

        #             children = [
        #                 (None, item)
        #                 for item in current
        #             ]

        #             push_children(
        #                 stack,
        #                 children,
        #                 child_prefixes,
        #                 depth,
        #             )

        #             continue

        #         if is_set(current):
        #             if not current:
        #                 text = self.format_object_tree_item_value_color("set()")

        #                 if label is not None:
        #                     text = f"{label} {text}"

        #                 print_line(
        #                     prefixes,
        #                     is_last,
        #                     text,
        #                 )

        #                 continue

        #             if label is not None:
        #                 print_line(
        #                     prefixes,
        #                     is_last,
        #                     label,
        #                 )

        #             child_prefixes = (
        #                 prefixes
        #                 if depth == 0
        #                 else prefixes + (not is_last,)
        #             )

        #             active.add(current_id)

        #             stack.append((
        #                 "exit",
        #                 current,
        #                 0,
        #                 (),
        #                 True,
        #                 None,
        #             ))

        #             children = [
        #                 (None, item)
        #                 for item in current
        #             ]

        #             push_children(
        #                 stack,
        #                 children,
        #                 child_prefixes,
        #                 depth,
        #             )

        #             continue

        #         attributes = get_attributes(current)

        #         if attributes:
        #             if label is not None:
        #                 print_line(
        #                     prefixes,
        #                     is_last,
        #                     label,
        #                 )

        #             child_prefixes = (
        #                 prefixes
        #                 if depth == 0
        #                 else prefixes + (not is_last,)
        #             )

        #             active.add(current_id)

        #             stack.append((
        #                 "exit",
        #                 current,
        #                 0,
        #                 (),
        #                 True,
        #                 None,
        #             ))

        #             children = [
        #                 (
        #                     self.format_object_tree_item_key_color(name),
        #                     item,
        #                 )
        #                 for name, item in attributes.items()
        #             ]

        #             push_children(
        #                 stack,
        #                 children,
        #                 child_prefixes,
        #                 depth,
        #             )

        #             continue

        #         text = self.format_object_tree_item_value_color(
        #             scalar(current)
        #         )

        #         if label is not None:
        #             text = f"{label} {text}"

        #         print_line(
        #             prefixes,
        #             is_last,
        #             text,
        #             root=(
        #                 not prefixes
        #                 and label is None
        #             ),
        #         )

        #     print()

        #     return True

