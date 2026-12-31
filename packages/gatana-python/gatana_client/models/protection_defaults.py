from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schema_995 import Schema995
    from ..models.schema_1000 import Schema1000
    from ..models.schema_1001 import Schema1001


T = TypeVar("T", bound="ProtectionDefaults")


@_attrs_define
class ProtectionDefaults:
    """Organization protection defaults. Actions and settings apply to servers without their own values. An update replaces
    all defaults

        Attributes:
            secrets (Schema995 | Unset):
            pii (Schema1000 | Unset):
            injection (Schema1001 | Unset):
    """

    secrets: Schema995 | Unset = UNSET
    pii: Schema1000 | Unset = UNSET
    injection: Schema1001 | Unset = UNSET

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
        from ..models.schema_995 import Schema995
        from ..models.schema_1000 import Schema1000
        from ..models.schema_1001 import Schema1001

        d = dict(src_dict)
        _secrets = d.pop("secrets", UNSET)
        secrets: Schema995 | Unset
        if isinstance(_secrets, Unset):
            secrets = UNSET
        else:
            secrets = Schema995.from_dict(_secrets)

        _pii = d.pop("pii", UNSET)
        pii: Schema1000 | Unset
        if isinstance(_pii, Unset):
            pii = UNSET
        else:
            pii = Schema1000.from_dict(_pii)

        _injection = d.pop("injection", UNSET)
        injection: Schema1001 | Unset
        if isinstance(_injection, Unset):
            injection = UNSET
        else:
            injection = Schema1001.from_dict(_injection)

        protection_defaults = cls(
            secrets=secrets,
            pii=pii,
            injection=injection,
        )

        return protection_defaults
