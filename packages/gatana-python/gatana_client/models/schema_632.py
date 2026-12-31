from enum import Enum


class Schema632(str, Enum):
    RFC8693 = "rfc8693"

    def __str__(self) -> str:
        return str(self.value)
