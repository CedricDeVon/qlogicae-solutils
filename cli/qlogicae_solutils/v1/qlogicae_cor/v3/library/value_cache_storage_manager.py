
__all__ = (
    "ValueCacheStorageManager",
)

_ValueCacheStorageManager = None
_ImportManager = None

_json = None


def _allocate():
    global _allocate
    global _ValueCacheStorageManager

    from .abstract_manager import AbstractManager

    class __ValueCacheStorageManager(AbstractManager()):
        __slots__ = (
            "_values",
            "_defaults",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _json

                _ImportManager = ImportManager

                _json = (
                    _ImportManager().read_singleton()
                        .import_module(path="json")
                )


            self._values = {}
            self._defaults = {}

            return True

        @AbstractManager().apply_method_decorator()
        def setup(self, kwargs):
            values = (
                kwargs.get("values", {}) or {}
            )
            defaults = (
                kwargs.get("defaults", {}) or {}
            )

            if values is None:
                values = {}

            if defaults is None:
                defaults = {}

            self.throw_if_invalid_instance(values, dict)
            self.throw_if_invalid_instance(defaults, dict)
            self._values = values
            self._defaults = defaults

            return True

        @property
        @AbstractManager().apply_method_decorator()
        def values(self):
            return self._values

        @values.setter
        @AbstractManager().apply_method_decorator()
        def values(self, value):
            self.throw_if_invalid_instance(value, dict)

            self._values = value

        @property
        @AbstractManager().apply_method_decorator()
        def defaults(self):
            return self._defaults

        @defaults.setter
        @AbstractManager().apply_method_decorator()
        def defaults(self, value):
            self.throw_if_invalid_instance(value, dict)

            self._defaults = value

        @AbstractManager().apply_method_decorator()
        def _normalize_keys(self, key_path):
            if isinstance(key_path, str):
                return (key_path,)

            if isinstance(key_path, (tuple, list)):
                if not key_path:
                    raise ValueError("'key_path' cannot be empty")

                return tuple(key_path)

            raise ValueError(
                "'key_path' must be a string, tuple, or list"
            )

        @AbstractManager().apply_method_decorator()
        def _normalize_typename(self, typename="values"):
            if typename not in ("values", "defaults"):
                raise ValueError("")

            return typename

        @AbstractManager().apply_method_decorator()
        def read_specified_cache(self, typename="values"):
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)

            typename = self._normalize_typename(typename)

            if typename == "values":
                return self._values

            return self._defaults

        @AbstractManager().apply_method_decorator()
        def _get_item_from_cache(self, key_path, typename):
            self.throw_if_invalid_instance(key_path, (tuple, list))
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)

            cache = self.read_specified_cache(typename)

            for key in key_path:
                if isinstance(cache, dict):
                    if key not in cache:
                        return False, None

                elif isinstance(cache, (list, tuple)):
                    if not isinstance(key, int):
                        return False, None

                    if key < 0 or key >= len(cache):
                        return False, None

                else:
                    return False, None

                cache = cache[key]

            return True, cache

        @AbstractManager().apply_method_decorator()
        def _get_item(self, key_path, typename="values"):
            self.throw_if_invalid_instance(key_path, (tuple, list))
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)

            key_path = self._normalize_keys(key_path)
            typename = self._normalize_typename(typename)

            found, item = self._get_item_from_cache(
                key_path,
                typename,
            )

            if found or typename == "defaults":
                return found, item

            return self._get_item_from_cache(
                key_path,
                "defaults",
            )

        @AbstractManager().apply_method_decorator()
        def is_key_found(self, key_path, typename="values"):
            self.throw_if_invalid_instance(key_path, (tuple, list))
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)

            found, _ = self._get_item(
                key_path,
                typename,
            )

            return found

        @AbstractManager().apply_method_decorator()
        def read_one_data(self, key_path, typename="values"):
            self.throw_if_invalid_instance(key_path, (tuple, list))
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)

            found, item = self._get_item(
                key_path,
                typename,
            )

            return item if found else None

        @AbstractManager().apply_method_decorator()
        def _get_parent(
            self,
            key_path,
            typename="values",
            create_missing=True,
        ):
            self.throw_if_invalid_instance(key_path, (tuple, list))
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)
            self.throw_if_invalid_instance(create_missing, (bool))

            key_path = self._normalize_keys(key_path)
            typename = self._normalize_typename(typename)

            cache = self.read_specified_cache(typename)

            for key in key_path[:-1]:
                if isinstance(cache, dict):
                    if key not in cache:
                        if not create_missing:
                            return None, None

                        cache[key] = {}

                    elif not isinstance(cache[key], (dict, list)):
                        return None, None

                    cache = cache[key]

                elif isinstance(cache, list):
                    if not isinstance(key, int):
                        raise TypeError(
                            f"expected an index, got "
                            f"'{type(key).__name__}'"
                        )

                    if key < 0 or key >= len(cache):
                        raise IndexError(
                            f"Index '{key}' is out of range"
                        )

                    cache = cache[key]

                else:
                    return None, None

            return cache, key_path[-1]

        @AbstractManager().apply_method_decorator()
        def write_one_data(
            self,
            key_path,
            value=None,
            typename="values",
            create_missing=True,
        ):
            self.throw_if_invalid_instance(key_path, (tuple, list))
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)
            self.throw_if_invalid_instance(create_missing, (bool))

            typename = self._normalize_typename(typename)

            parent, key = self._get_parent(
                key_path,
                typename,
                create_missing,
            )

            if parent is None:
                return False

            if isinstance(parent, dict):
                parent[key] = value

            elif isinstance(parent, list):
                if not isinstance(key, int):
                    raise TypeError(
                        f"expected an index, got "
                        f"'{type(key).__name__}'"
                    )

                if key < 0 or key >= len(parent):
                    raise IndexError(
                        f"Index '{key}' is out of range"
                    )

                parent[key] = value

            else:
                return False

            return True

        @AbstractManager().apply_method_decorator()
        def read_all_data(self):
            return self._values or {}

        @AbstractManager().apply_method_decorator()
        def write_all_data(self, values=None):
            value = values or {}

            self.throw_if_invalid_instance(value, (dict))

            self._values = value

            return True

        @AbstractManager().apply_method_decorator()
        def remove_one_data(self, key_path, typename="values"):
            self.throw_if_invalid_instance(key_path, (tuple, list))
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)

            typename = self._normalize_typename(typename)

            parent, key = self._get_parent(
                key_path,
                typename,
                False,
            )

            if parent is None:
                return False

            if isinstance(parent, dict):
                if key not in parent:
                    return False

                del parent[key]

            elif isinstance(parent, list):
                if not isinstance(key, int):
                    raise TypeError(
                        f"expected an index, got "
                        f"'{type(key).__name__}'"
                    )

                if key < 0 or key >= len(parent):
                    return False

                del parent[key]

            else:
                return False

            return True

        @AbstractManager().apply_method_decorator()
        def remove_all_data(self, typename="values"):
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)

            cache = self.read_specified_cache(typename)

            cache.clear()

            return True

        @AbstractManager().apply_method_decorator()
        def display_one_data(self, key_path, typename="values"):
            self.throw_if_invalid_instance(key_path, (tuple, list))

            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)

            found, item = self._get_item(
                key_path,
                typename,
            )

            if not found:
                return True

            print(
                _json().dumps(
                    item,
                    indent=2,
                    sort_keys=False,
                    ensure_ascii=False,
                    default=str,
                )
            )

            return True

        @AbstractManager().apply_method_decorator()
        def display_all_data(self, typename="values"):
            self.throw_if_invalid_instance(typename, (str))
            self.throw_if_undefined(typename)

            cache = self.read_specified_cache(typename)

            print(
                _json().dumps(
                    cache,
                    indent=2,
                    sort_keys=False,
                    ensure_ascii=False,
                    default=str,
                )
            )

            return True

    _ValueCacheStorageManager = __ValueCacheStorageManager
    _allocate = lambda: None


def ValueCacheStorageManager():
    if _ValueCacheStorageManager is None:
        _allocate()

    return _ValueCacheStorageManager
