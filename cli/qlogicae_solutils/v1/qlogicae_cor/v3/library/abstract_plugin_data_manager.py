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
        def main_root_key_path(self):
            return self._main_root_key_path

        @main_root_key_path.setter
        def main_root_key_path(self, value):
            if not isinstance(value, (tuple, list)):
                raise ValueError("")

            self._main_root_key_path = value

        @property
        def sub_root_key_path(self):
            return self._sub_root_key_path

        @sub_root_key_path.setter
        def sub_root_key_path(self, value):
            if not isinstance(value, (tuple, list)):
                raise ValueError("")

            self._sub_root_key_path = value

        def read_root_key_path(self):
            return (
                f"{self._main_root_key_path}_{self._sub_root_key_path}"
            )

        def base_construct(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _PluginDataManager

                _ImportManager = (
                    ImportManager()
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

        def base_setup_plugin_data(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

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

        def read_callback(self, callback_name):
            data = (
                self.read_one_data(
                    (callback_name,)
                )
            )

            return (
                data
            )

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

        def read_one_data(
            self,
            key_path,
        ):
            if not isinstance(key_path, (tuple, list)):
                raise TypeError("")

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

        def write_one_data(
            self,
            key_path,
            value,
        ):
            if not isinstance(key_path, (tuple, list)):
                raise TypeError("")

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

        def remove_one_data(
            self,
            key_path,
        ):
            if not isinstance(key_path, (tuple, list)):
                raise TypeError("")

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
