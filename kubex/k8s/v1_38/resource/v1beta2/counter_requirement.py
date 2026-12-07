from pydantic import Field

from kubex.k8s.v1_38.resource.v1beta2.counter_value_from import CounterValueFrom
from kubex_core.models.base import BaseK8sModel
from kubex_core.models.types import Quantity


class CounterRequirement(BaseK8sModel):
    """CounterRequirement describes how much of a counter a device consumes."""

    value: Quantity | None = Field(
        default=None,
        alias="value",
        description="value defines the statically consumed amount. Exactly one of value or valueFrom must be specified.",
    )
    value_from: CounterValueFrom | None = Field(
        default=None,
        alias="valueFrom",
        description="valueFrom looks up the requested capacity value in a ResourceClaim via the capacity name. That value is then consumed from the counter instead of using a static value defined by the driver. Exactly one of value or valueFrom must be specified.",
    )
