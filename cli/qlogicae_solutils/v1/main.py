_ApplicationManager = None
_ImportManager = None

def main():
    global _ApplicationManager
    global _ImportManager

    from qlogicae_cor.v3.library.import_manager import (
        ImportManager,
    )

    _ImportManager = (
        ImportManager()
    )
    _ApplicationManager = (
        _ImportManager()
            .read_singleton()
            .import_module(
                path="qlogicae_solutils.v1.library.application_manager",
                member="ApplicationManager",
                is_member_callable=True,
            )
    )

    result = (
        _ApplicationManager()
            .read_singleton()
            .run()
    )

    return result


if __name__ == "__main__":
    raise SystemExit(main())

