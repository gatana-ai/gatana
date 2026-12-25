from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1068 import Schema1068
    from ..models.schema_1073 import Schema1073
    from ..models.schema_1074 import Schema1074
    from ..models.schema_1080 import Schema1080


T = TypeVar("T", bound="DeploymentMetricsResponse")


@_attrs_define
class DeploymentMetricsResponse:
    """
    Attributes:
        cpu (Schema1068):
        memory (Schema1073):
        resource_limits (Schema1074):
        storage (None | Schema1080): Usage of the server's persistent volume, or null when it keeps no state or reports
            no usage
    """

    cpu: Schema1068
    memory: Schema1073
    resource_limits: Schema1074
    storage: None | Schema1080

    def to_dict(self) -> dict[str, Any]:
        from ..models.schema_1080 import Schema1080

        cpu = self.cpu.to_dict()

        memory = self.memory.to_dict()

        resource_limits = self.resource_limits.to_dict()

        storage: dict[str, Any] | None
        if isinstance(self.storage, Schema1080):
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
        from ..models.schema_1068 import Schema1068
        from ..models.schema_1073 import Schema1073
        from ..models.schema_1074 import Schema1074
        from ..models.schema_1080 import Schema1080

        d = dict(src_dict)
        cpu = Schema1068.from_dict(d.pop("cpu"))

        memory = Schema1073.from_dict(d.pop("memory"))

        resource_limits = Schema1074.from_dict(d.pop("resourceLimits"))

        def _parse_storage(data: object) -> None | Schema1080:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema1079_type_0 = Schema1080.from_dict(data)

                return componentsschemas_schema1079_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema1080, data)

        storage = _parse_storage(d.pop("storage"))

        deployment_metrics_response = cls(
            cpu=cpu,
            memory=memory,
            resource_limits=resource_limits,
            storage=storage,
        )

        return deployment_metrics_response
