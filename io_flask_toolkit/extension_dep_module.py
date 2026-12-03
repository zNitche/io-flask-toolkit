from typing import Self


class ExtensionDepModule:
    @classmethod
    def get_from_current_app(cls) -> Self:
        from io_flask_toolkit import IoFlaskToolkit

        extension = IoFlaskToolkit.get_from_current_app()
        return extension.get_module_from_current_app(cls)
