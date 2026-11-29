from enum import Enum


class Schema43(str, Enum):
    FULL = "full"
    LIGHT = "light"

    def __str__(self) -> str:
        return str(self.value)
