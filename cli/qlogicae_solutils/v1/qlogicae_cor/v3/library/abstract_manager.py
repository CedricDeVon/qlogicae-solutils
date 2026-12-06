__all__ = (
    "AbstractManager",
)

_AbstractManager = None

def _allocate():
    global _allocate
    global _AbstractManager

    class __AbstractManager:
        __slots__ = ()

        # def __init__(self):
        #     self.construct()

        # def __enter__(self):
        #     return self

        # def __exit__(self, exc_type, exc_value, traceback):
        #     self.shutdown()

        # def construct(self):
        #     return True

        # def shutdown(self):
        #     return True

        # def setup(self, kwargs):
        #     if not isinstance(kwargs, (dict)):
        #         return True

        #     return True

        @classmethod
        def read_singleton(cls):
            if cls.__dict__.get("_singleton") is None:
                cls._singleton = cls()

            return cls._singleton

        @classmethod
        def throw_if_undefined(
            cls,
            value,
        ):
            if not value:
                raise ValueError("'defined' type required")

            return False

        @classmethod
        def throw_if_empty(
            cls,
            value,
        ):
            if not value:
                raise ValueError("collection must contain at least 1 item")

            return False

        @classmethod
        def throw_if_empty_collection(
            cls,
            value,
        ):
            if not value:
                raise ValueError("collection must contain at least 1 item")

            return False

        @classmethod
        def throw_if_invalid_instance(
            cls,
            value,
            types,
        ):
            if not isinstance(value, types):
                raise TypeError(
                    f"'{type(value)}' type must match with '{types}' type(s)"
                )

            return False

        @classmethod
        def throw_if_unequal_collection_count(
            cls,
            collection_1,
            collection_2,
        ):
            if len(collection_1) != len(collection_2):
                raise ValueError(
                    f"unequal length"
                )

            return False

        @classmethod
        def throw_if_not_item(
            cls,
            value,
            types,
        ):
            if value not in types:
                raise AttributeError(
                    f"'{types}' options(s) required"
                )

            return False

        @classmethod
        def throw_if_not_collection_item(
            cls,
            value,
            types,
        ):
            if value not in types:
                raise AttributeError(
                    f"'{types}' options(s) required"
                )

            return False

        @classmethod
        def throw_if_invalid_callable(
            cls,
            value,
        ):
            if not callable(value):
                raise TypeError(
                    "'function' type required"
                )

            return False

        @classmethod
        def throw_if_invalid(
            cls,
            condition,
            message,
        ):
            if not condition:
                raise ValueError(
                    message
                )

            return False


    _AbstractManager = __AbstractManager
    _allocate = lambda: None


def AbstractManager():
    if _AbstractManager is None:
        _allocate()

    return _AbstractManager


# AbstractManager()

