from pydantic import Field

from kubex.k8s.v1_38.resource.v1beta2.capacity_request_policy import (
    CapacityRequestPolicy,
)
from kubex_core.models.base import BaseK8sModel
from kubex_core.models.types import Quantity


class Counter(BaseK8sModel):
    """Counter describes a quantity that is available in a counter set."""

    consumption_policy: CapacityRequestPolicy | None = Field(
        default=None,
        alias="consumptionPolicy",
        description="consumptionPolicy defines how devices consume this counter. The consumed amount is rounded up according to the policy and must satisfy its limits. If unset, devices can consume any amount up to the available counter value. If and only if the required amount is unspecified, then the policy default is used (if set) or the full counter value (if not set). Fixed consumption of already allocated devices is resolved using the current policy and counted even if it violates the policy's limits.",
    )
    value: Quantity = Field(
        ...,
        alias="value",
        description="value defines how much of a certain device counter is available.",
    )
