from pydantic import Field

from kubex.k8s.v1_38.storage.v1.storage_health_condition import StorageHealthCondition
from kubex_core.models.base import BaseK8sModel


class StorageHealth(BaseK8sModel):
    """StorageHealth contains storage backend health reported by a CSI driver on a node."""

    health_conditions: list[StorageHealthCondition] | None = Field(
        default=None,
        alias="healthConditions",
        description="healthConditions are the storage backend conditions reported by the CSI driver. At most 16 conditions may be reported. An empty list means the CSI driver either does not support storage health or has not reported it yet. If the driver supports storage health and its storage backend is healthy, the kubelet reports a StorageHealthy condition.",
    )
    name: str = Field(
        ...,
        alias="name",
        description="name is the CSI driver name, matching CSINodeDriver.name.",
    )
