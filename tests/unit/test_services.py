"""Unit test example for services"""

from unittest.mock import MagicMock

import pytest

from src.services.user_service import UserService


@pytest.fixture
def mock_repository():
    """Create a mock repository"""
    return MagicMock()


@pytest.fixture
def user_service(mock_repository):
    """Create user service with mock repository"""
    return UserService(mock_repository)


def test_create_user(user_service, mock_repository):
    """Test user creation"""
    user_data = {"name": "Test User", "email": "test@example.com"}
    mock_repository.create.return_value = {"id": 1, **user_data}

    result = user_service.create_user(user_data)

    mock_repository.create.assert_called_once_with(user_data)
    assert result["id"] == 1
