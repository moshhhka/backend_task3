from types import SimpleNamespace
from unittest.mock import Mock

from schemas.task import TaskCreate
from services.task_service import TaskService


def test_create_task_calls_repository_with_expected_values():
    mock_repository = Mock()
    expected_task = SimpleNamespace(id=1, title="Task title", description="Task description", owner_id=42)
    mock_repository.create.return_value = expected_task

    service = TaskService(repository=mock_repository)

    payload = TaskCreate(title="Task title", description="Task description")
    user = SimpleNamespace(id=42)

    result = service.create_task(payload, user)

    mock_repository.create.assert_called_once_with(
        title="Task title",
        description="Task description",
        owner_id=42,
    )
    assert result == expected_task
