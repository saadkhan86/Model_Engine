class CustomException(Exception):
    """Custom application exception with an HTTP status code."""

    def __init__(self, message: str, status_code: int = 500):
        super().__init__(message)
        self.message = message
        self.status_code = status_code

    def __repr__(self) -> str:
        return f"CustomException(message={self.message!r}, status_code={self.status_code})"
 