from pydantic import Field

from kubex_core.models.base import BaseK8sModel


class NodeRuntimeHandlerFeatures(BaseK8sModel):
    """NodeRuntimeHandlerFeatures is a set of features implemented by the runtime handler."""

    cgroup_namespaces: bool | None = Field(
        default=None,
        alias="cgroupNamespaces",
        description="cgroupNamespaces is set to true if the runtime handler supports specifying whether to use the host cgroup namespace for privileged and non-privileged containers.",
    )
    recursive_read_only_mounts: bool | None = Field(
        default=None,
        alias="recursiveReadOnlyMounts",
        description="recursiveReadOnlyMounts is set to true if the runtime handler supports RecursiveReadOnlyMounts.",
    )
    user_namespaces: bool | None = Field(
        default=None,
        alias="userNamespaces",
        description="userNamespaces is set to true if the runtime handler supports UserNamespaces, including for volumes.",
    )
