from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1048 import Schema1048
    from ..models.schema_1053 import Schema1053
    from ..models.schema_1054 import Schema1054
    from ..models.schema_1060 import Schema1060


T = TypeVar("T", bound="DeploymentMetricsResponse")


@_attrs_define
class DeploymentMetricsResponse:
    """
    Attributes:
        cpu (Schema1048):
        memory (Schema1053):
        resource_limits (Schema1054):
        storage (None | Schema1060): Usage of the server's persistent volume, or null when it keeps no state or reports
            no usage
    """

    cpu: Schema1048
    memory: Schema1053
    resource_limits: Schema1054
    storage: None | Schema1060

    def to_dict(self) -> dict[str, Any]:
        from ..models.schema_1060 import Schema1060

        cpu = self.cpu.to_dict()

        memory = self.memory.to_dict()

        resource_limits = self.resource_limits.to_dict()

        storage: dict[str, Any] | None
        if isinstance(self.storage, Schema1060):
            storage = self.storage.to_dict()
        else:
            storage = self.storage

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cpu": cpu,
                "memory": memory,
                "resourceLimits": resource_limits,
                "storage": storage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_1048 import Schema1048
        from ..models.schema_1053 import Schema1053
        from ..models.schema_1054 import Schema1054
        from ..models.schema_1060 import Schema1060

        d = dict(src_dict)
        cpu = Schema1048.from_dict(d.pop("cpu"))

        memory = Schema1053.from_dict(d.pop("memory"))

        resource_limits = Schema1054.from_dict(d.pop("resourceLimits"))

        def _parse_storage(data: object) -> None | Schema1060:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema1059_type_0 = Schema1060.from_dict(data)

                return componentsschemas_schema1059_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema1060, data)

        storage = _parse_storage(d.pop("storage"))

        deployment_metrics_response = cls(
            cpu=cpu,
            memory=memory,
            resource_limits=resource_limits,
            storage=storage,
        )

        return deployment_metrics_response
