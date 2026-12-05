"""
Automated Testing — Public Technical Example

Demonstrates:
- Pytest fixtures
- Dependency mocking
- Parameterized testing
- Regression testing
- Business rule verification
- Failure-path testing

No real database or external API is required.
"""

from unittest.mock import Mock

import pytest

from service_layer import (
    WorkflowService,
    NotificationError
)


@pytest.fixture
def dependencies():
    repository = Mock()
    repository.update_status.return_value = True

    notifier = Mock()

    service = WorkflowService(
        repository,
        notifier
    )

    return service, repository, notifier


@pytest.mark.parametrize(
    "status",
    ["pending", "completed", "cancelled"]
)
def test_non_approved_status_does_not_notify(
    dependencies,
    status
):
    service, repository, notifier = dependencies

    result = service.update_status(1, status)

    assert result.updated is True
    assert result.notification_sent is False
    assert result.notification_failed is False

    repository.update_status.assert_called_once_with(
        1,
        status
    )

    notifier.send.assert_not_called()


def test_approved_status_sends_notification(
    dependencies
):
    service, repository, notifier = dependencies

    result = service.update_status(1, "approved")

    assert result.updated is True
    assert result.notification_sent is True
    assert result.notification_failed is False

    notifier.send.assert_called_once_with(
        1,
        "Your request has been approved."
    )


def test_notification_failure_preserves_update(
    dependencies
):
    service, repository, notifier = dependencies

    notifier.send.side_effect = NotificationError(
        "Provider unavailable"
    )

    result = service.update_status(1, "approved")

    assert result.updated is True
    assert result.notification_sent is False
    assert result.notification_failed is True

    notifier.send.assert_called_once()


def test_missing_record_does_not_notify(
    dependencies
):
    service, repository, notifier = dependencies

    repository.update_status.return_value = False

    result = service.update_status(999, "approved")

    assert result.updated is False
    assert result.notification_sent is False

    notifier.send.assert_not_called()


def test_invalid_status_is_rejected(
    dependencies
):
    service, repository, notifier = dependencies

    with pytest.raises(ValueError):
        service.update_status(1, "invalid")

    repository.update_status.assert_not_called()
    notifier.send.assert_not_called()


def test_invalid_record_id_is_rejected(
    dependencies
):
    service, repository, notifier = dependencies

    with pytest.raises(ValueError):
        service.update_status(0, "approved")

    repository.update_status.assert_not_called()
    notifier.send.assert_not_called()
