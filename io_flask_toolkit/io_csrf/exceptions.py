class CSRFValidationException(Exception):
    def __init__(self, *args: object):
        super().__init__(*args)

    def __str__(self) -> str:
        return f"[IoCSRF] {super().__str__()}"
