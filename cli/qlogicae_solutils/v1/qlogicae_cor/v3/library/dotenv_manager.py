__all__ = (
    "DotenvManager",
)

_DotenvManager = None
_ExternalDependencyManager = None

_os = None
_pathlib = None
_DotenvDataManager = None
_TextEncodingDataManager = None


def _allocate():
    global _allocate
    global _DotenvManager

    from .abstract_manager import AbstractManager

    class __DotenvManager(AbstractManager()):        
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager
                
                global _os
                global _DotenvDataManager
                global _TextEncodingDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )

                _os = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="os"
                    )
                )
                _pathlib = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="pathlib"
                    )
                )
                _DotenvDataManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.dotenv_data_manager",
                        member="DotenvDataManager",
                        is_member_callable=True
                    )
                )
                _TextEncodingDataManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.text_encoding_data_manager",
                        member="TextEncodingManager",
                        is_member_callable=True,
                    )
                )

            return True

        def setup(self, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")            

            dotenv_data_manager = (
                _DotenvDataManager()
                    .read_singleton()
            )
            is_override_enabled = (
                dotenv_data_manager
                    .read_is_override_enabled()
            )
            target_filesystem_paths = (
                dotenv_data_manager
                    .read_target_filesystem_paths()
            )

            data = (
                self.read_all_values_from_os()
            )
            if target_filesystem_paths:            
                for target_filesystem_path in target_filesystem_paths:
                    if not isinstance(target_filesystem_path, (str)):
                        raise TypeError("")

                    values = self.read_raw_values_from_filesystem_path(
                        target_filesystem_path,
                    )
                    for key, value in values.items():
                        if not key:
                            continue

                        if is_override_enabled or key not in data:
                            _os().environ[key] = value
                            data[key] = value


            dotenv_data_manager.write_environment_variables(
                data
            )

            return True

        def read_raw_values_from_filesystem_path(
            self,
            target_filesystem_path,
        ):
            if not isinstance(target_filesystem_path, (str)):
                raise TypeError("")

            text_encoding_data_manager = (
                _TextEncodingDataManager()
                    .read_singleton()
            )

            text_encoding = (
                text_encoding_data_manager
                    .read_selected_encoding_type()
            )

            file_path = _pathlib()._Path(target_filesystem_path)
            text = file_path.read_text(
                encoding=text_encoding
            )
            return self.parse(text)

        def read_all_values_from_os(
            self,
        ):
            data = {}
            for key, item in _os().environ.items():
                data[key] = item

            return data

        def strip_inline_comment(
            self,
            value
        ):
            idx = None
            for i, ch in enumerate(value):
                if not i or not ch:
                    continue

                if ch == "#" and (i == 0 or value[i - 1].isspace()):
                    idx = i
                    break
            if idx is not None:
                value = value[:idx]
            return value.rstrip()


        def unescape_double_quoted(
            self,
            value
        ):
            result = []
            i = 0
            n = len(value)
            while i < n:
                ch = value[i]
                if ch == "\\" and i + 1 < n:
                    nxt = value[i + 1]
                    mapping = {"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\"}
                    if nxt in mapping:
                        result.append(mapping[nxt])
                        i += 2
                        continue
                result.append(ch)
                i += 1

            return "".join(result)


        def is_valid_key(
            self,
            key
        ):
            if not key:
                return False
            if not (key[0].isalpha() or key[0] == "_"):
                return False

            return all(c.isalnum() or c == "_" for c in key)


        def parse(
            self,
            text
        ):
            values = {}

            normalized = text.replace("\r\n", "\n").replace("\r", "\n")

            for raw_line in normalized.split("\n"):
                if not raw_line:
                    continue

                line = raw_line.strip()

                if not line or line.startswith("#"):
                    continue

                if line.startswith("export "):
                    line = line[len("export "):].lstrip()

                if "=" not in line:
                    continue

                key, _, rest = line.partition("=")
                key = key.strip()

                if not self.is_valid_key(key):
                    continue

                rest = rest.strip()

                if len(rest) >= 2 and rest[0] == '"' and rest.endswith('"'):
                    value = self.unescape_double_quoted(rest[1:-1])
                elif len(rest) >= 2 and rest[0] == "'" and rest.endswith("'"):
                    value = rest[1:-1]
                else:
                    value = self.strip_inline_comment(rest).strip()

                values[key] = value

            return values


    _DotenvManager = __DotenvManager
    _allocate = lambda: None


def DotenvManager():
    if _DotenvManager is None:
        _allocate()

    return _DotenvManager

# DotenvManager().read_singleton()

