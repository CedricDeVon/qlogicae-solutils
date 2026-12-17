__all__ = (
    "AbstractPluginDataManager",
)

_AbstractPluginDataManager = None
_ImportManager = None

_PluginDataManager = None


def _allocate():
    global _allocate
    global _AbstractPluginDataManager

    from .abstract_manager import AbstractManager

    class __AbstractPluginDataManager(AbstractManager()):
        __slots__ = (
            "_main_root_key_path",
            "_sub_root_key_path",
        )

        def __init__(self, kwargs):
            super().__init__()

            self.base_construct(kwargs)

        @property
        @AbstractManager().apply_method_decorator()
        def main_root_key_path(self):
            return self._main_root_key_path

        @main_root_key_path.setter
        @AbstractManager().apply_method_decorator()
        def main_root_key_path(self, value):
            self.throw_if_invalid_instance(value, (tuple, list))

            self._main_root_key_path = value

        @property
        @AbstractManager().apply_method_decorator()
        def sub_root_key_path(self):
            return self._sub_root_key_path

        @sub_root_key_path.setter
        @AbstractManager().apply_method_decorator()
        def sub_root_key_path(self, value):
            self.throw_if_invalid_instance(value, (tuple, list))

            self._sub_root_key_path = value

        @AbstractManager().apply_method_decorator()
        def read_root_key_path(self):
            return (
                f"{self._main_root_key_path}_{self._sub_root_key_path}"
            )

        @AbstractManager().apply_method_decorator()
        def base_construct(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _PluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _PluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.plugin_data_manager",
                            member="PluginDataManager",
                            is_member_callable=True,
                        )
                )

            self._main_root_key_path = (
                kwargs.get(
                    "main_root_key_path",
                    "qlogicae_cor_v3"
                ) or "qlogicae_cor_v3"
            )
            self._sub_root_key_path = (
                kwargs.get(
                    "sub_root_key_path",
                    "base"
                ) or "base"
            )

            return True

        @AbstractManager().apply_method_decorator()
        def base_setup_plugin_data(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

            plugin_data_manager = (
                _PluginDataManager()
                    .read_singleton()
            )

            return (
                plugin_data_manager
                    .setup_plugin_data({
                        "root_key_path": self.read_root_key_path(),
                        **kwargs,
                    })
            )

        @AbstractManager().apply_method_decorator()
        def read_callback(self, callback_name):
            data = (
                self.read_one_data(
                    (callback_name,)
                )
            )

            return (
                data
            )

        @AbstractManager().apply_method_decorator()
        def read_all_data(
            self
        ):
            data = (
                _PluginDataManager()
                    .read_singleton()
                    .read_all_data(
                        self.read_root_key_path()
                    )
            )

            return (
                data
            )

        @AbstractManager().apply_method_decorator()
        def read_one_data(
            self,
            key_path,
        ):
            self.throw_if_invalid_instance(key_path, (tuple, list))

            data = (
                _PluginDataManager()
                    .read_singleton()
                    .read_one_data(
                        self.read_root_key_path(),
                        key_path
                    )
            )

            return (
                data
            )

        @AbstractManager().apply_method_decorator()
        def write_all_data(
            self,
            value
        ):
            result = True
            result = (
                _PluginDataManager()
                    .read_singleton()
                    .write_all_data(
                        self.read_root_key_path(),
                        value
                    ) and result
            )

            return (
                result
            )

        @AbstractManager().apply_method_decorator()
        def write_one_data(
            self,
            key_path,
            value,
        ):
            self.throw_if_invalid_instance(key_path, (tuple, list))

            result = True
            result = (
                _PluginDataManager()
                    .read_singleton()
                    .write_one_data(
                        self.read_root_key_path(),
                        key_path,
                        value
                    ) and result
            )

            return (
                result
            )

        @AbstractManager().apply_method_decorator()
        def remove_one_data(
            self,
            key_path,
        ):
            self.throw_if_invalid_instance(key_path, (tuple, list))

            result = True
            result = (
                _PluginDataManager()
                    .read_singleton()
                    .remove_one_data(
                        self.read_root_key_path(),
                        key_path,
                    ) and result
            )

            return (
                result
            )

        @AbstractManager().apply_method_decorator()
        def remove_all_data(
            self,
        ):
            result = True
            result = (
                _PluginDataManager()
                    .read_singleton()
                    .remove_all_data(
                        self.read_root_key_path(),
                    ) and result
            )

            return (
                result
            )


    _AbstractPluginDataManager = __AbstractPluginDataManager
    _allocate = lambda: None


def AbstractPluginDataManager():
    if _AbstractPluginDataManager is None:
        _allocate()

    return _AbstractPluginDataManager
