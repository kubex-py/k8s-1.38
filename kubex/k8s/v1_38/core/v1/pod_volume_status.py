from pydantic import Field

from kubex.k8s.v1_38.core.v1.volume_health_status import VolumeHealthStatus
from kubex_core.models.base import BaseK8sModel


class PodVolumeStatus(BaseK8sModel):
    """PodVolumeStatus represents the status of an individual volume used by a pod."""

    health_status: VolumeHealthStatus | None = Field(
        default=None,
        alias="healthStatus",
        description="healthStatus contains health reported by the CSI node plugin for this volume on the pod's node. Populated by the kubelet. This is an alpha field and requires enabling the CSIVolumeHealth feature gate.",
    )
    host_phase: str | None = Field(
        default=None,
        alias="hostPhase",
        description="hostPhase represents the host-level preparation phase of the volume: Pending, HostMounted, Unmounting. Currently populated only for node-local ephemeral volume types supported for dynamic updates (configMap, secret, projected, emptyDir, and image). This is an alpha field and requires enabling the DynamicNodeLocalEphemeralVolumes feature gate.",
    )
    name: str = Field(
        ...,
        alias="name",
        description="name matches an entry in pod.spec.volumes, or the name of a dynamically removed volume that is still unmounting on the node.",
    )
