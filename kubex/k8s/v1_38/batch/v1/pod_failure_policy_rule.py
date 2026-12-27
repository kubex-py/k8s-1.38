from pydantic import Field

from kubex.k8s.v1_38.batch.v1.pod_failure_policy_on_exit_codes_requirement import (
    PodFailurePolicyOnExitCodesRequirement,
)
from kubex.k8s.v1_38.batch.v1.pod_failure_policy_on_pod_conditions_pattern import (
    PodFailurePolicyOnPodConditionsPattern,
)
from kubex_core.models.base import BaseK8sModel


class PodFailurePolicyRule(BaseK8sModel):
    """PodFailurePolicyRule describes how a pod failure is handled when the requirements are met. One of onExitCodes and onPodConditions, but not both, can be used in each rule."""

    action: str = Field(
        ...,
        alias="action",
        description="action specifies the action taken on a pod failure when the requirements are satisfied. Possible values are: - FailJob: indicates that the pod's job is marked as Failed and all running pods are terminated. - FailIndex: indicates that the pod's index is marked as Failed and will not be restarted. - Ignore: indicates that the counter towards the .backoffLimit is not incremented and a replacement pod is created. - Count: indicates that the pod is handled in the default way - the counter towards the .backoffLimit is incremented. Additional values are considered to be added in the future. Clients should react to an unknown action by skipping the rule.",
    )
    name: str | None = Field(
        default=None,
        alias="name",
        description="name of the pod failure policy rule. When a rule with the FailJob action fails the Job, its name is included in the Job failure condition message. The condition reason remains PodFailurePolicy. Unnamed rules are identified by their zero-based index in the message. The name must be a non-empty DNS label of at most 63 characters, containing only lowercase alphanumeric characters or hyphens, starting and ending with an alphanumeric character, and must be unique within the Job. This field is alpha-level and is only honored by servers that enable the PodFailurePolicyName feature gate.",
    )
    on_exit_codes: PodFailurePolicyOnExitCodesRequirement | None = Field(
        default=None,
        alias="onExitCodes",
        description="onExitCodes represents the requirement on the container exit codes.",
    )
    on_pod_conditions: list[PodFailurePolicyOnPodConditionsPattern] | None = Field(
        default=None,
        alias="onPodConditions",
        description="onPodConditions represents the requirement on the pod conditions. The requirement is represented as a list of pod condition patterns. The requirement is satisfied if at least one pattern matches an actual pod condition. At most 20 elements are allowed.",
    )
