from enum import Enum


class Schema591(str, Enum):
    EXTERNAL_OIDC = "external-oidc"
    EXTERNAL_SAML = "external-saml"
    IDENTITY_ASSERTION = "identity-assertion"
    NATIVE = "native"

    def __str__(self) -> str:
        return str(self.value)
