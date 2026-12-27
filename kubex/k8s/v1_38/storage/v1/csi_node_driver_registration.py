from pydantic import Field

from kubex_core.models.base import BaseK8sModel


class CSINodeDriverRegistration(BaseK8sModel):
    """CSINodeDriverRegistration holds the node ID of a CSI driver whose topology and volume attachment limit are reported by the CSI controller."""

    name: str = Field(
        ...,
        alias="name",
        description="name is the name of the CSI driver. This MUST be the same name returned by the CSI GetPluginInfo() call for that driver. This field is required.",
    )
    node_id: str = Field(
        ...,
        alias="nodeID",
        description="nodeID is the ID of the node from the driver's point of view, as returned by the driver's NodeGetInfo call. This field is required.",
    )
