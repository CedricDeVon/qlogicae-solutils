__all__ = (
    "run_script",
)

_sys = None
_pathlib = None
_subprocess = None


def run_script(
    script_filesystem_path,
    executable_filesystem_path,
):
    global _sys
    global _pathlib
    global _subprocess

    if (
        not script_filesystem_path or
        not isinstance(script_filesystem_path, (object))
    ):
        raise TypeError("")

    if (
        not isinstance(executable_filesystem_path, (tuple, list)) or
        not executable_filesystem_path
    ):
        raise TypeError("")

    if not _sys:
        import pathlib
        import subprocess  # nosec B404
        import sys  # nosec B404

        _sys = (
            sys
        )
        _subprocess = (
            subprocess
        )
        _pathlib = (
            pathlib
        )

    process = None
    try:
        process = _subprocess.Popen(  # nosec B603
            [
                _sys.executable,
                str(
                    _pathlib.Path(script_filesystem_path).resolve().parent
                    / _pathlib.Path(*executable_filesystem_path)
                ),
                *_sys.argv[1:],
            ],
            shell=False,
        )

        return process.wait()

    except KeyboardInterrupt:
        if process is not None and process.poll() is None:
            process.terminate()

            try:
                process.wait(timeout=5)
                
            except _subprocess.TimeoutExpired:
                process.kill()
                process.wait()

        return 130

    except (OSError, ValueError, RuntimeError) as error:
        print(f"{error}", file=_sys.stderr)
        return 1


