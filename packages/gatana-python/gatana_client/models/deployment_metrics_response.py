from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_1070 import Schema1070
    from ..models.schema_1075 import Schema1075
    from ..models.schema_1076 import Schema1076
    from ..models.schema_1082 import Schema1082


T = TypeVar("T", bound="DeploymentMetricsResponse")


@_attrs_define
class DeploymentMetricsResponse:
    """
    Attributes:
        cpu (Schema1070):
        memory (Schema1075):
        resource_limits (Schema1076):
        storage (None | Schema1082): Usage of the server's persistent volume, or null when it keeps no state or reports
            no usage
    """

    cpu: Schema1070
    memory: Schema1075
    resource_limits: Schema1076
    storage: None | Schema1082

    def to_dict(self) -> dict[str, Any]:
        from ..models.schema_1082 import Schema1082

        cpu = self.cpu.to_dict()

        memory = self.memory.to_dict()

        resource_limits = self.resource_limits.to_dict()

        storage: dict[str, Any] | None
        if isinstance(self.storage, Schema1082):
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
        from ..models.schema_1070 import Schema1070
        from ..models.schema_1075 import Schema1075
        from ..models.schema_1076 import Schema1076
        from ..models.schema_1082 import Schema1082

        d = dict(src_dict)
        cpu = Schema1070.from_dict(d.pop("cpu"))

        memory = Schema1075.from_dict(d.pop("memory"))

        resource_limits = Schema1076.from_dict(d.pop("resourceLimits"))

        def _parse_storage(data: object) -> None | Schema1082:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema1081_type_0 = Schema1082.from_dict(data)

                return componentsschemas_schema1081_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema1082, data)

        storage = _parse_storage(d.pop("storage"))

        deployment_metrics_response = cls(
            cpu=cpu,
            memory=memory,
            resource_limits=resource_limits,
            storage=storage,
        )

        return deployment_metrics_response
