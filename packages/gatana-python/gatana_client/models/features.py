from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_487 import Schema487
    from ..models.schema_490 import Schema490
    from ..models.schema_491 import Schema491
    from ..models.schema_492 import Schema492
    from ..models.schema_493 import Schema493
    from ..models.schema_494 import Schema494
    from ..models.schema_495 import Schema495
    from ..models.schema_496 import Schema496


T = TypeVar("T", bound="Features")


@_attrs_define
class Features:
    """
    Attributes:
        stdio (Schema487):
        hosted (Schema490):
        code_mode (Schema491):
        sandbox (Schema492):
        storage (Schema493):
        tailscale (Schema494):
        server_files (Schema495):
        gatehouse (Schema496):
    """

    stdio: Schema487
    hosted: Schema490
    code_mode: Schema491
    sandbox: Schema492
    storage: Schema493
    tailscale: Schema494
    server_files: Schema495
    gatehouse: Schema496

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
        from ..models.schema_487 import Schema487
        from ..models.schema_490 import Schema490
        from ..models.schema_491 import Schema491
        from ..models.schema_492 import Schema492
        from ..models.schema_493 import Schema493
        from ..models.schema_494 import Schema494
        from ..models.schema_495 import Schema495
        from ..models.schema_496 import Schema496

        d = dict(src_dict)
        stdio = Schema487.from_dict(d.pop("stdio"))

        hosted = Schema490.from_dict(d.pop("hosted"))

        code_mode = Schema491.from_dict(d.pop("codeMode"))

        sandbox = Schema492.from_dict(d.pop("sandbox"))

        storage = Schema493.from_dict(d.pop("storage"))

        tailscale = Schema494.from_dict(d.pop("tailscale"))

        server_files = Schema495.from_dict(d.pop("serverFiles"))

        gatehouse = Schema496.from_dict(d.pop("gatehouse"))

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
