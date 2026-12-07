from pydantic import Field

from kubex.k8s.v1_38.scheduling.v1.workload_pod_group_disruption_mode import (
    WorkloadPodGroupDisruptionMode,
)
from kubex.k8s.v1_38.scheduling.v1.workload_pod_group_resource_claim import (
    WorkloadPodGroupResourceClaim,
)
from kubex.k8s.v1_38.scheduling.v1.workload_pod_group_scheduling_constraints import (
    WorkloadPodGroupSchedulingConstraints,
)
from kubex.k8s.v1_38.scheduling.v1.workload_pod_group_scheduling_policy import (
    WorkloadPodGroupSchedulingPolicy,
)
from kubex_core.models.base import BaseK8sModel


class DeploymentSchedulingConfiguration(BaseK8sModel):
    """DeploymentSchedulingConfiguration composes the reusable scheduling building blocks from scheduling.k8s.io for use on a Deployment."""

    disruption_mode: WorkloadPodGroupDisruptionMode | None = Field(
        default=None,
        alias="disruptionMode",
        description="disruptionMode defines the mode in which the Deployment's pods can be disrupted. One of Single or All. If omitted, standard per-pod disruption behavior is used. The All mode requires a gang schedulingPolicy. disruptionMode affects scheduler preemption only. It does not affect eviction or PodDisruptionBudgets.",
    )
    resource_claims: list[WorkloadPodGroupResourceClaim] | None = Field(
        default=None,
        alias="resourceClaims",
        description="resourceClaims defines which ResourceClaims may be shared among Pods in the Deployment. Pods consume the devices allocated to a PodGroup's claim by defining a claim in its own Spec.ResourceClaims that matches the PodGroup's claim exactly. The claim must have the same name and refer to the same ResourceClaim or ResourceClaimTemplate. At most 4 claims may be set, matching the limit on the resulting PodGroup.",
    )
    scheduling_constraints: WorkloadPodGroupSchedulingConstraints | None = Field(
        default=None,
        alias="schedulingConstraints",
        description="schedulingConstraints defines optional scheduling constraints (e.g. topology) for the Deployment's pods.",
    )
    scheduling_policy: WorkloadPodGroupSchedulingPolicy | None = Field(
        default=None,
        alias="schedulingPolicy",
        description="schedulingPolicy defines the scheduling policy for this Deployment. If spec.scheduling.schedulingPolicy is omitted, the Basic policy is used. Otherwise, exactly one of Basic or Gang must be set. For Gang, minCount may be omitted to derive it from replicas.",
    )
