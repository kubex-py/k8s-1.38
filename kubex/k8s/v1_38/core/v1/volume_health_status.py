from pydantic import Field

from kubex.k8s.v1_38.core.v1.volume_health_condition import VolumeHealthCondition
from kubex_core.models.base import BaseK8sModel
from kubex_core.models.types import Time


class VolumeHealthStatus(BaseK8sModel):
    """VolumeHealthStatus contains health information for a volume reported by a CSI controller or node plugin."""

    health_conditions: list[VolumeHealthCondition] | None = Field(
        default=None,
        alias="healthConditions",
        description="healthConditions is the set of health conditions reported by a CSI plugin. At most 16 conditions may be reported. An empty list means the CSI driver either does not support volume health or has not reported it yet. If the driver supports volume health and the volume is healthy, a Healthy condition is reported.",
    )
    last_transition_time: Time | None = Field(
        default=None,
        alias="lastTransitionTime",
        description="lastTransitionTime is when the current set of (status, reason) pairs first appeared. lastTransitionTime remains unchanged when only message associated with healthConditions change.",
    )
