from enum import Enum


class Schema627(str, Enum):
    RFC8693 = "rfc8693"

    def __str__(self) -> str:
        return str(self.value)
