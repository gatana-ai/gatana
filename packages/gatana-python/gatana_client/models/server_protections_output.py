from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schema_789 import Schema789
    from ..models.schema_796 import Schema796
    from ..models.schema_797 import Schema797


T = TypeVar("T", bound="ServerProtectionsOutput")


@_attrs_define
class ServerProtectionsOutput:
    """Built-in protections of the server. A missing protection is off

    Attributes:
        secrets (Schema789 | Unset):
        pii (Schema796 | Unset):
        injection (Schema797 | Unset):
    """

    secrets: Schema789 | Unset = UNSET
    pii: Schema796 | Unset = UNSET
    injection: Schema797 | Unset = UNSET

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
        from ..models.schema_789 import Schema789
        from ..models.schema_796 import Schema796
        from ..models.schema_797 import Schema797

        d = dict(src_dict)
        _secrets = d.pop("secrets", UNSET)
        secrets: Schema789 | Unset
        if isinstance(_secrets, Unset):
            secrets = UNSET
        else:
            secrets = Schema789.from_dict(_secrets)

        _pii = d.pop("pii", UNSET)
        pii: Schema796 | Unset
        if isinstance(_pii, Unset):
            pii = UNSET
        else:
            pii = Schema796.from_dict(_pii)

        _injection = d.pop("injection", UNSET)
        injection: Schema797 | Unset
        if isinstance(_injection, Unset):
            injection = UNSET
        else:
            injection = Schema797.from_dict(_injection)

        server_protections_output = cls(
            secrets=secrets,
            pii=pii,
            injection=injection,
        )

        return server_protections_output
