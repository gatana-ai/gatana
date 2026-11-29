from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schema_996 import Schema996


T = TypeVar("T", bound="GetSubscriptionResponse")


@_attrs_define
class GetSubscriptionResponse:
    """
    Attributes:
        subscription_plan (str): Name of the subscription plan
        subscription_seats (float): Number of seats in the subscription
        subscription (None | Schema996): Details of the Stripe subscription, or null when there is none
    """

    subscription_plan: str
    subscription_seats: float
    subscription: None | Schema996

    def to_dict(self) -> dict[str, Any]:
        from ..models.schema_996 import Schema996

        subscription_plan = self.subscription_plan

        subscription_seats = self.subscription_seats

        subscription: dict[str, Any] | None
        if isinstance(self.subscription, Schema996):
            subscription = self.subscription.to_dict()
        else:
            subscription = self.subscription

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "subscriptionPlan": subscription_plan,
                "subscriptionSeats": subscription_seats,
                "subscription": subscription,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schema_996 import Schema996

        d = dict(src_dict)
        subscription_plan = d.pop("subscriptionPlan")

        subscription_seats = d.pop("subscriptionSeats")

        def _parse_subscription(data: object) -> None | Schema996:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_schema995_type_0 = Schema996.from_dict(data)

                return componentsschemas_schema995_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Schema996, data)

        subscription = _parse_subscription(d.pop("subscription"))

        get_subscription_response = cls(
            subscription_plan=subscription_plan,
            subscription_seats=subscription_seats,
            subscription=subscription,
        )

        return get_subscription_response
