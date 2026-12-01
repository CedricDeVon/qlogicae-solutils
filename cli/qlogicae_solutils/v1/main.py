_ApplicationManager = None
_ExternalDependencyManager = None

def main():
    global _ApplicationManager
    global _ExternalDependencyManager

    from qlogicae_cor.v3.library.external_dependency_manager import (
        ExternalDependencyManager,
    )

    _ExternalDependencyManager = (
        ExternalDependencyManager()
    )
    _ApplicationManager = (
        _ExternalDependencyManager()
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

