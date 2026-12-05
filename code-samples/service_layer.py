"""
Service Layer — Public Technical Example

Demonstrates:
- Business workflow orchestration
- Dependency injection
- Input validation
- Separation of concerns
- External service failure handling
- Structured operation results
"""

from dataclasses import dataclass
import logging


logger = logging.getLogger(__name__)


class NotificationError(Exception):
    """Expected notification provider failure."""


@dataclass
class OperationResult:
    record_id: int
    status: str
    updated: bool = False
    notification_sent: bool = False
    notification_failed: bool = False


class WorkflowService:

    VALID_STATUSES = {
        "pending",
        "approved",
        "completed",
        "cancelled"
    }

    def __init__(self, repository, notifier):
        self._repository = repository
        self._notifier = notifier

    def update_status(
        self,
        record_id: int,
        status: str
    ) -> OperationResult:

        if record_id <= 0:
            raise ValueError("Invalid record ID")

        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid status")

        result = OperationResult(
            record_id=record_id,
            status=status
        )

        result.updated = self._repository.update_status(
            record_id,
            status
        )

        if not result.updated:
            return result

        if status == "approved":
            try:
                self._notifier.send(
                    record_id,
                    "Your request has been approved."
                )

                result.notification_sent = True

            except NotificationError:
                result.notification_failed = True

                logger.warning(
                    "Notification failed for record %s",
                    record_id
                )

        return result
