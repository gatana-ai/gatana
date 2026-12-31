from enum import Enum


class Schema1561(str, Enum):
    DNS_ERROR = "dns-error"
    RECORD_NOT_FOUND = "record-not-found"
    WRONG_VALUE = "wrong-value"

    def __str__(self) -> str:
        return str(self.value)
