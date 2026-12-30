from enum import Enum


class Schema1486ItemType(str, Enum):
    BUILTIN = "builtin"
    ORGANIZATION = "organization"
    SERVER = "server"

    def __str__(self) -> str:
        return str(self.value)
