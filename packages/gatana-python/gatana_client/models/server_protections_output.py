from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schema_784 import Schema784
    from ..models.schema_791 import Schema791
    from ..models.schema_792 import Schema792


T = TypeVar("T", bound="ServerProtectionsOutput")


@_attrs_define
class ServerProtectionsOutput:
    """Built-in protections of the server. A missing protection is off

    Attributes:
        secrets (Schema784 | Unset):
        pii (Schema791 | Unset):
        injection (Schema792 | Unset):
    """

    secrets: Schema784 | Unset = UNSET
    pii: Schema791 | Unset = UNSET
    injection: Schema792 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        secrets: dict[str, Any] | Unset = UNSET
        if not isinstance(self.secrets, Unset):
            secrets = self.secrets.to_dict()

        pii: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pii, Unset):
            pii = self.pii.to_dict()

        injection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.injection, Unset):
            injection = self.injection.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if secrets is not UNSET:
            field_dict["secrets"] = secrets
        if pii is not UNSET:
            field_dict["pii"] = pii
        if injection is not UNSET:
            field_dict["injection"] = injection

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_784 import Schema784
        from ..models.schema_791 import Schema791
        from ..models.schema_792 import Schema792

        d = dict(src_dict)
        _secrets = d.pop("secrets", UNSET)
        secrets: Schema784 | Unset
        if isinstance(_secrets, Unset):
            secrets = UNSET
        else:
            secrets = Schema784.from_dict(_secrets)

        _pii = d.pop("pii", UNSET)
        pii: Schema791 | Unset
        if isinstance(_pii, Unset):
            pii = UNSET
        else:
            pii = Schema791.from_dict(_pii)

        _injection = d.pop("injection", UNSET)
        injection: Schema792 | Unset
        if isinstance(_injection, Unset):
            injection = UNSET
        else:
            injection = Schema792.from_dict(_injection)

        server_protections_output = cls(
            secrets=secrets,
            pii=pii,
            injection=injection,
        )

        return server_protections_output
