"""What InfluxDB needs to start."""

import pytest
from pytest_homeassistant_app import AppDefaults


@pytest.fixture
def app_defaults() -> AppDefaults:
    """Port 8088 is only used when the `remote_backup` option is on."""
    return {"ports": {"8088/tcp": None}}
