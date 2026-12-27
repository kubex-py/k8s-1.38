from pydantic import Field

from kubex.k8s.v1_38.storage.v1.csi_node_driver import CSINodeDriver
from kubex.k8s.v1_38.storage.v1.csi_node_driver_registration import (
    CSINodeDriverRegistration,
)
from kubex_core.models.base import BaseK8sModel


class CSINodeSpec(BaseK8sModel):
    """CSINodeSpec holds information about the specification of all CSI drivers installed on a node"""

    driver_registrations: list[CSINodeDriverRegistration] | None = Field(
        default=None,
        alias="driverRegistrations",
        description="driverRegistrations lists CSI drivers on this node whose topology and volume attachment limit are reported by the CSI controller instead of the node. kubelet adds an entry with the node ID returned by the driver's NodeGetInfo call, and external-attacher then adds the driver to drivers using ControllerGetNodeInfo. An entry's nodeID must match the nodeID of the drivers entry with the same name, if one exists. This is an alpha field and requires enabling the CSIControllerGetNodeInfo feature gate.",
    )
    drivers: list[CSINodeDriver] | None = Field(
        default=None,
        alias="drivers",
        description="drivers is a list of information of all CSI Drivers existing on a node. If all drivers in the list are uninstalled, this can become empty. A driver in driverRegistrations may be missing from this list until external-attacher adds it.",
    )
