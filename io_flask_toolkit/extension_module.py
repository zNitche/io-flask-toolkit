from typing import Self


class ExtensionModule:
    @classmethod
    def get_from_current_app(cls) -> Self:
        from io_flask_toolkit import IoFlaskToolkit

        extension = IoFlaskToolkit.get_from_current_app()

        for module in extension.modules:
            if isinstance(module, cls):
                return module
            
        raise Exception(f"no available module for {cls.__name__}")
