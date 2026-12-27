from enum import Enum


class FeatureUnavailableReason(str, Enum):
    INSTALLATION_SWITCH_OFF = "installation-switch-off"
    NO_CODE_MODE_WORKER = "no-code-mode-worker"
    NO_GATEHOUSE = "no-gatehouse"
    NO_KUBERNETES = "no-kubernetes"
    NO_OBJECT_STORAGE = "no-object-storage"
    NO_SHARED_OBJECT_STORAGE = "no-shared-object-storage"
    NO_STORAGE_CLASS = "no-storage-class"
    NO_TAILSCALE_IMAGE = "no-tailscale-image"
    ORGANIZATION_SWITCH_OFF = "organization-switch-off"

    def __str__(self) -> str:
        return str(self.value)
