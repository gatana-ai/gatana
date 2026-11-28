from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1495 import Schema1495
    from ..models.schema_1497 import Schema1497


T = TypeVar("T", bound="GetMcpServerSkillFileResponse")


@_attrs_define
class GetMcpServerSkillFileResponse:
    """
    Attributes:
        file (None | Schema1495): The file, verified against the skill entry of the server. null when credentials are
            missing
        credential_prompt (None | Schema1497): Set when the server needs credentials before the caller can read the file
    """

    file: None | Schema1495
    credential_prompt: None | Schema1497

    def to_dict(self) -> dict[str, Any]:
        from ..models.schema_1495 import Schema1495
        from ..models.schema_1497 import Schema1497

        file: dict[str, Any] | None
        if isinstance(self.file, Schema1495):
            file = self.file.to_dict()
        else:
            file = self.file

        credential_prompt: dict[str, Any] | None
        if isinstance(self.credential_prompt, Schema1497):
            credential_prompt = self.credential_prompt.to_dict()
        else:
            credential_prompt = self.credential_prompt

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "file": file,
                "credentialPrompt": credential_prompt,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_1495 import Schema1495
        from ..models.schema_1497 import Schema1497

        d = dict(src_dict)

        def _parse_file(data: object) -> None | Schema1495:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema1494_type_0 = Schema1495.from_dict(data)

                return componentsschemas_schema1494_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema1495, data)

        file = _parse_file(d.pop("file"))

        def _parse_credential_prompt(data: object) -> None | Schema1497:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema1496_type_0 = Schema1497.from_dict(data)

                return componentsschemas_schema1496_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema1497, data)

        credential_prompt = _parse_credential_prompt(d.pop("credentialPrompt"))

        get_mcp_server_skill_file_response = cls(
            file=file,
            credential_prompt=credential_prompt,
        )

        return get_mcp_server_skill_file_response
