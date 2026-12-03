from typing import Self


class ExtensionDepModule:
    @classmethod
    def get_from_current_app(cls) -> Self:
        from io_flask_toolkit import IoFlaskToolkit

        extension = IoFlaskToolkit.get_from_current_app()
        module: Self | None = extension.modules.get(cls.__name__) # type: ignore

        if not module:
            raise Exception(f"no available module for {cls.__name__}")

        return module
