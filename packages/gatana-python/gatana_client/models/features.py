from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_476 import Schema476
    from ..models.schema_479 import Schema479
    from ..models.schema_480 import Schema480
    from ..models.schema_481 import Schema481
    from ..models.schema_482 import Schema482
    from ..models.schema_483 import Schema483
    from ..models.schema_484 import Schema484


T = TypeVar("T", bound="Features")


@_attrs_define
class Features:
    """
    Attributes:
        stdio (Schema476):
        hosted (Schema479):
        code_mode (Schema480):
        sandbox (Schema481):
        storage (Schema482):
        tailscale (Schema483):
        server_files (Schema484):
    """

    stdio: Schema476
    hosted: Schema479
    code_mode: Schema480
    sandbox: Schema481
    storage: Schema482
    tailscale: Schema483
    server_files: Schema484

    def to_dict(self) -> dict[str, Any]:
        stdio = self.stdio.to_dict()

        hosted = self.hosted.to_dict()

        code_mode = self.code_mode.to_dict()

        sandbox = self.sandbox.to_dict()

        storage = self.storage.to_dict()

        tailscale = self.tailscale.to_dict()

        server_files = self.server_files.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "stdio": stdio,
                "hosted": hosted,
                "codeMode": code_mode,
                "sandbox": sandbox,
                "storage": storage,
                "tailscale": tailscale,
                "serverFiles": server_files,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_476 import Schema476
        from ..models.schema_479 import Schema479
        from ..models.schema_480 import Schema480
        from ..models.schema_481 import Schema481
        from ..models.schema_482 import Schema482
        from ..models.schema_483 import Schema483
        from ..models.schema_484 import Schema484

        d = dict(src_dict)
        stdio = Schema476.from_dict(d.pop("stdio"))

        hosted = Schema479.from_dict(d.pop("hosted"))

        code_mode = Schema480.from_dict(d.pop("codeMode"))

        sandbox = Schema481.from_dict(d.pop("sandbox"))

        storage = Schema482.from_dict(d.pop("storage"))

        tailscale = Schema483.from_dict(d.pop("tailscale"))

        server_files = Schema484.from_dict(d.pop("serverFiles"))

        features = cls(
            stdio=stdio,
            hosted=hosted,
            code_mode=code_mode,
            sandbox=sandbox,
            storage=storage,
            tailscale=tailscale,
            server_files=server_files,
        )

        return features
