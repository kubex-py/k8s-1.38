from pydantic import Field

from kubex_core.models.base import BaseK8sModel
from kubex_core.models.types import NullAsEmptyDict, Quantity


class CounterSetConsumption(BaseK8sModel):
    """CounterSetConsumption records one allocation's resolved valueFrom consumption from one counter set. The containing DeviceRequestAllocationResult identifies the allocated device and its pool. For example, two allocations sharing a device may consume 2Gi and 3Gi from a \"memory\" counter. Each result records only its own amount; together they consume 5Gi. Releasing the first allocation leaves 3Gi charged. If the device also consumes one fixed \"slots\" counter, that charge is accounted for separately from current ResourceSlices. With unchanged slice definitions, the fixed charge remains until the last non-admin allocation is released."""

    counter_set: str = Field(
        ...,
        alias="counterSet",
        description="counterSet identifies a counter set in the pool named by the containing allocation result.",
    )
    counters: NullAsEmptyDict[Quantity] = Field(
        ...,
        alias="counters",
        description="counters records this allocation's resolved quantity for each counter in the set. The map contains at most 32 counters; each quantity must be non-negative.",
    )
