from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_489 import Schema489
    from ..models.schema_492 import Schema492
    from ..models.schema_493 import Schema493
    from ..models.schema_494 import Schema494
    from ..models.schema_495 import Schema495
    from ..models.schema_496 import Schema496
    from ..models.schema_497 import Schema497
    from ..models.schema_498 import Schema498


T = TypeVar("T", bound="Features")


@_attrs_define
class Features:
    """
    Attributes:
        stdio (Schema489):
        hosted (Schema492):
        code_mode (Schema493):
        sandbox (Schema494):
        storage (Schema495):
        tailscale (Schema496):
        server_files (Schema497):
        gatehouse (Schema498):
    """

    stdio: Schema489
    hosted: Schema492
    code_mode: Schema493
    sandbox: Schema494
    storage: Schema495
    tailscale: Schema496
    server_files: Schema497
    gatehouse: Schema498

    def to_dict(self) -> dict[str, Any]:
        stdio = self.stdio.to_dict()

        hosted = self.hosted.to_dict()

        code_mode = self.code_mode.to_dict()

        sandbox = self.sandbox.to_dict()

        storage = self.storage.to_dict()

        tailscale = self.tailscale.to_dict()

        server_files = self.server_files.to_dict()

        gatehouse = self.gatehouse.to_dict()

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
                "gatehouse": gatehouse,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_489 import Schema489
        from ..models.schema_492 import Schema492
        from ..models.schema_493 import Schema493
        from ..models.schema_494 import Schema494
        from ..models.schema_495 import Schema495
        from ..models.schema_496 import Schema496
        from ..models.schema_497 import Schema497
        from ..models.schema_498 import Schema498

        d = dict(src_dict)
        stdio = Schema489.from_dict(d.pop("stdio"))

        hosted = Schema492.from_dict(d.pop("hosted"))

        code_mode = Schema493.from_dict(d.pop("codeMode"))

        sandbox = Schema494.from_dict(d.pop("sandbox"))

        storage = Schema495.from_dict(d.pop("storage"))

        tailscale = Schema496.from_dict(d.pop("tailscale"))

        server_files = Schema497.from_dict(d.pop("serverFiles"))

        gatehouse = Schema498.from_dict(d.pop("gatehouse"))

        features = cls(
            stdio=stdio,
            hosted=hosted,
            code_mode=code_mode,
            sandbox=sandbox,
            storage=storage,
            tailscale=tailscale,
            server_files=server_files,
            gatehouse=gatehouse,
        )

        return features
