__all__ = (
    "PersistentCacheStorageManager",
)

_ImportManager = None
_PersistentCacheStorageManager = None

_dbm = None
_time = None
_pickle = None
_PersistentCacheStoragePluginDataManager = None


def _allocate():
    global _allocate
    global _PersistentCacheStorageManager

    from .abstract_manager import AbstractManager

    class __PersistentCacheStorageManager(AbstractManager()):
        __slots__ = (
            "_database",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        def __exit__(self, exc_type, exc_value, traceback):
            self.shutdown()

        def __del__(self):
            database = getattr(self, "_database", None)
            if database is not None:
                database.close()
                self._database = None

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _dbm
                global _time
                global _pickle
                global _PersistentCacheStoragePluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _dbm = (
                    _ImportManager().read_singleton()
                        .import_module(
                            path="dbm"
                        )
                )
                _pickle = (
                    _ImportManager().read_singleton()
                        .import_module(
                            path="pickle"
                        )
                )
                _time = (
                    _ImportManager().read_singleton()
                        .import_module(
                            path="time"
                        )
                )
                _PersistentCacheStoragePluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.persistent_cache_storage_plugin_data_manager",
                            member="PersistentCacheStoragePluginDataManager",
                            is_member_callable=True,
                        )
                )

            self._database = None

            return True

        @AbstractManager().apply_method_decorator()
        def setup_properties(self, kwargs):
            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            persistent_cache_storage_plugin_data_manager.write_setup_kwargs(kwargs)
            return True

        @AbstractManager().apply_method_decorator()
        def shutdown(self):
            self.close()
            return True

        @property
        @AbstractManager().apply_method_decorator()
        def is_open(self):
            return self._database is not None

        @property
        @AbstractManager().apply_method_decorator()
        def database_path(self):
            return (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .read_root_database_path()
            )

        @database_path.setter
        @AbstractManager().apply_method_decorator()
        def database_path(self, value):
            self.throw_if_invalid_instance(value, str)

            self._ensure_closed()
            (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .write_root_database_path(value)
            )

        @property
        @AbstractManager().apply_method_decorator()
        def create_missing(self):
            return (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .read_root_create_missing()
            )

        @create_missing.setter
        @AbstractManager().apply_method_decorator()
        def create_missing(self, value):
            self.throw_if_invalid_instance(value, bool)

            self._ensure_closed()
            (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .write_root_create_missing(value)
            )

        @property
        @AbstractManager().apply_method_decorator()
        def lifespan_in_seconds(self):
            return (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .read_root_lifespan_in_seconds()
            )

        @lifespan_in_seconds.setter
        @AbstractManager().apply_method_decorator()
        def lifespan_in_seconds(self, value):
            self.throw_if_invalid_instance(value, (int, float))

            self.throw_if_invalid(value < 0, "'lifespan_in_seconds' must be >= 0")

            (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .write_root_lifespan_in_seconds(float(value))
            )

        @property
        @AbstractManager().apply_method_decorator()
        def file_mode(self):
            return (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .read_root_file_mode()
            )

        @file_mode.setter
        @AbstractManager().apply_method_decorator()
        def file_mode(self, value):
            self.throw_if_invalid_instance(value, int)

            self.throw_if_invalid(
                value < 0 or value > 0o777,
                "'file_mode' must be between 0 and 0o777"
            )

            self._ensure_closed()
            (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .write_root_file_mode(value)
            )

        @property
        @AbstractManager().apply_method_decorator()
        def key_encoding(self):
            return (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .read_root_key_encoding()
            )

        @key_encoding.setter
        @AbstractManager().apply_method_decorator()
        def key_encoding(self, value):
            self.throw_if_invalid_instance(value, str)

            try:
                "".encode(value)

            except LookupError as exception:
                raise ValueError(
                    f"unknown encoding: '{value}'",
                ) from exception
            (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .write_root_key_encoding(value)
            )

        @property
        @AbstractManager().apply_method_decorator()
        def pickle_protocol(self):
            return (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .read_root_pickle_protocol()
            )

        @pickle_protocol.setter
        @AbstractManager().apply_method_decorator()
        def pickle_protocol(self, value):
            self.throw_if_invalid_instance(value, int)
            self.throw_if_invalid(
                (not (
                    0
                    <= value
                    <= _pickle().HIGHEST_PROTOCOL
                )),
                "'pickle_protocol' is outside the supported range",
            )

            (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .write_root_pickle_protocol(value)
            )

        @property
        @AbstractManager().apply_method_decorator()
        def auto_remove_expired(self):
            return (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .read_root_auto_remove_expired()
            )

        @auto_remove_expired.setter
        @AbstractManager().apply_method_decorator()
        def auto_remove_expired(self, value):
            self.throw_if_invalid_instance(value, bool)

            (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .write_root_auto_remove_expired(value)
            )

        @property
        @AbstractManager().apply_method_decorator()
        def auto_remove_invalid(self):
            return (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .read_root_auto_remove_invalid()
            )

        @auto_remove_invalid.setter
        @AbstractManager().apply_method_decorator()
        def auto_remove_invalid(self, value):
            self.throw_if_invalid_instance(value, bool)

            (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .write_root_auto_remove_invalid(value)
            )

        @property
        @AbstractManager().apply_method_decorator()
        def sync_on_write(self):
            return (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .read_root_sync_on_write()
            )

        @sync_on_write.setter
        @AbstractManager().apply_method_decorator()
        def sync_on_write(self, value):
            self.throw_if_invalid_instance(value, bool)

            (
                _PersistentCacheStoragePluginDataManager()
                    .read_singleton()
                    .write_sync_on_write(value)
            )

        @AbstractManager().apply_method_decorator()
        def _ensure_closed(self):
            self.throw_if_invalid(
                self._database is not None,
                "database must be closed before changing "
                "database configuration",
            )

        @AbstractManager().apply_method_decorator()
        def _require_database(self):
            database = self._database
            self.throw_if_invalid(
                database is None,
                "database is not open",
            )
            
            return database

        @AbstractManager().apply_method_decorator()
        def open(self):
            if self._database is not None:
                return False

            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            database_path = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_database_path()
            )
            file_mode = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_file_mode()
            )

            self._database = _dbm().open(
                database_path,
                "c" if self.create_missing else "r",
                file_mode,
            )

            return True

        @AbstractManager().apply_method_decorator()
        def close(self):
            database = self._database
            if database is None:
                return False
            try:
                database.close()
            finally:
                self._database = None
            return True

        @AbstractManager().apply_method_decorator()
        def _sync_database(self, database):
            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            sync_on_write = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_sync_on_write()
            )
            if sync_on_write:
                database.sync()

        @AbstractManager().apply_method_decorator()
        def _encode_key(self, key_path):
            self.throw_if_invalid_instance(key_path, (str))

            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            key_encoding = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_key_encoding()
            )
            return key_path.encode(
                key_encoding,
            )

        @AbstractManager().apply_method_decorator()
        def _decode_key(self, key_path):
            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            key_encoding = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_key_encoding()
            )
            return key_path.decode(
                key_encoding,
            )

        @AbstractManager().apply_method_decorator()
        def _serialize(self, value):
            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            pickle_protocol = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_pickle_protocol()
            )
            return _pickle().dumps(
                value,
                protocol=pickle_protocol,
            )

        @staticmethod
        @AbstractManager().apply_method_decorator()
        def _deserialize(value):
            return _pickle().loads(value)

        @AbstractManager().apply_method_decorator()
        def _is_expired(self, created_at, current_time):
            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            lifespan_in_seconds = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_lifespan_in_seconds()
            )
            if lifespan_in_seconds <= 0:
                return False
            return (
                current_time - created_at
            ) >= lifespan_in_seconds

        @AbstractManager().apply_method_decorator()
        def _read_item(
            self,
            database,
            encoded_key,
            current_time,
        ):
            if encoded_key not in database:
                return None
            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            auto_remove_invalid = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_auto_remove_invalid()
            )
            auto_remove_expired = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_auto_remove_expired()
            )
            try:
                item = self._deserialize(
                    database[encoded_key],
                )
            except Exception:
                if auto_remove_invalid:
                    del database[encoded_key]
                return None
            if not isinstance(item, dict):
                if auto_remove_invalid:
                    del database[encoded_key]
                return None
            if (
                "created_at" not in item
                or "value" not in item
            ):
                if auto_remove_invalid:
                    del database[encoded_key]
                return None
            created_at = item["created_at"]
            if not isinstance(
                created_at,
                (int, float),
            ):
                if auto_remove_invalid:
                    del database[encoded_key]
                return None
            if self._is_expired(
                float(created_at),
                current_time,
            ):
                if auto_remove_expired:
                    del database[encoded_key]
                return None
            return item

        @AbstractManager().apply_method_decorator()
        def is_keys_found(self, key_paths):
            database = self._require_database()
            current_time = _time().time()
            result = {}
            for key_path in key_paths:
                encoded_key = self._encode_key(
                    key_path,
                )
                result[key_path] = (
                    self._read_item(
                        database,
                        encoded_key,
                        current_time,
                    )
                    is not None
                )
            return result

        @AbstractManager().apply_method_decorator()
        def is_key_found(self, key_path):
            return self.is_keys_found(
                (key_path,),
            )[key_path]

        @AbstractManager().apply_method_decorator()
        def is_key_expired(self, key_paths):
            database = self._require_database()
            current_time = _time().time()
            result = {}
            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            auto_remove_invalid = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_auto_remove_invalid()
            )
            for key_path in key_paths:
                encoded_key = self._encode_key(
                    key_path,
                )
                if encoded_key not in database:
                    result[key_path] = None
                    continue
                try:
                    item = self._deserialize(
                        database[encoded_key],
                    )
                except Exception:
                    if auto_remove_invalid:
                        del database[encoded_key]
                    result[key_path] = None
                    continue
                if not isinstance(item, dict):
                    if auto_remove_invalid:
                        del database[encoded_key]
                    result[key_path] = None
                    continue
                created_at = item.get(
                    "created_at",
                )
                if not isinstance(
                    created_at,
                    (int, float),
                ):
                    if auto_remove_invalid:
                        del database[encoded_key]
                    result[key_path] = None
                    continue
                result[key_path] = self._is_expired(
                    float(created_at),
                    current_time,
                )
            return result

        @AbstractManager().apply_method_decorator()
        def is_item_expired(self, key_path):
            return self.is_key_expired(
                (key_path,),
            )[key_path]

        @AbstractManager().apply_method_decorator()
        def get_many_values(self, key_paths):
            database = self._require_database()
            current_time = _time().time()
            result = {}
            for key_path in key_paths:
                encoded_key = self._encode_key(
                    key_path,
                )
                item = self._read_item(
                    database,
                    encoded_key,
                    current_time,
                )
                if item is None:
                    result[key_path] = None
                else:
                    result[key_path] = item["value"]
            return result

        @AbstractManager().apply_method_decorator()
        def get_one_value(self, key_path):
            return self.get_many_values(
                (key_path,),
            )[key_path]

        @AbstractManager().apply_method_decorator()
        def set_many_values(self, values):
            database = self._require_database()
            created_at = _time().time()
            for key_path, value in values.items():
                encoded_key = self._encode_key(
                    key_path,
                )
                database[encoded_key] = self._serialize(
                    {
                        "created_at": created_at,
                        "value": value,
                    },
                )
            self._sync_database(database)
            return True

        @AbstractManager().apply_method_decorator()
        def set_one_value(self, key_path, value):
            return self.set_many_values(
                {
                    key_path: value,
                },
            )

        @AbstractManager().apply_method_decorator()
        def remove_many_values(self, key_paths):
            database = self._require_database()
            result = {}
            for key_path in key_paths:
                encoded_key = self._encode_key(
                    key_path,
                )
                if encoded_key not in database:
                    result[key_path] = False
                    continue
                del database[encoded_key]
                result[key_path] = True
            self._sync_database(database)
            return result

        @AbstractManager().apply_method_decorator()
        def remove_one_value(self, key_path):
            return self.remove_many_values(
                (key_path,),
            )[key_path]

        @AbstractManager().apply_method_decorator()
        def clear_all_values(self):
            database = self._require_database()
            for key in tuple(database.keys()):
                del database[key]
            self._sync_database(database)
            return True

        @AbstractManager().apply_method_decorator()
        def remove_expired_values(self):
            database = self._require_database()
            current_time = _time().time()
            removed = 0
            persistent_cache_storage_plugin_data_manager = (
                _PersistentCacheStoragePluginDataManager().read_singleton()
            )
            auto_remove_invalid = (
                persistent_cache_storage_plugin_data_manager
                    .read_root_auto_remove_invalid()
            )
            for encoded_key in tuple(database.keys()):
                try:
                    item = self._deserialize(
                        database[encoded_key],
                    )
                except Exception:
                    if auto_remove_invalid:
                        del database[encoded_key]
                        removed += 1
                    continue
                if not isinstance(item, dict):
                    if auto_remove_invalid:
                        del database[encoded_key]
                        removed += 1
                    continue
                created_at = item.get(
                    "created_at",
                )
                if not isinstance(
                    created_at,
                    (int, float),
                ):
                    if auto_remove_invalid:
                        del database[encoded_key]
                        removed += 1
                    continue
                if self._is_expired(
                    float(created_at),
                    current_time,
                ):
                    del database[encoded_key]
                    removed += 1
            self._sync_database(database)
            return removed

        @AbstractManager().apply_method_decorator()
        def reorganize(self):
            database = self._require_database()
            database.reorganize()
            return True

        @AbstractManager().apply_method_decorator()
        def sync(self):
            database = self._require_database()
            database.sync()
            return True

        @AbstractManager().apply_method_decorator()
        def display_many_items(self, key_paths):
            values = self.get_many_values(
                key_paths,
            )

            for key_path, value in values.items():
                print(
                    {
                        "key": key_path,
                        "value": value,
                    },
                )

            return True

        @AbstractManager().apply_method_decorator()
        def display_one_item(self, key_path):

            return self.display_many_items(
                (key_path,),
            )

        @AbstractManager().apply_method_decorator()
        def display_all_items(self):
            database = self._require_database()
            current_time = _time().time()

            for encoded_key in tuple(database.keys()):
                key_path = self._decode_key(
                    encoded_key,
                )

                item = self._read_item(
                    database,
                    encoded_key,
                    current_time,
                )

                if item is None:
                    continue

                print(
                    {
                        "key": key_path,
                        "value": item["value"],
                    },
                )
            return True

    _PersistentCacheStorageManager = __PersistentCacheStorageManager
    _allocate = lambda: None

def PersistentCacheStorageManager():
    if _PersistentCacheStorageManager is None:
        _allocate()

    return _PersistentCacheStorageManager
