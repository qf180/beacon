import asyncio
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from src import main as cli
from src.mcp.errors import BeaconMcpError
from src.mcp.service import BeaconPipelineService
from src.models import CollectionConfig
from src.orchestrator import BeaconOrchestrator
from src.processing.collection_window import collection_hours


@pytest.mark.parametrize("hours", [0, -1, True])
def test_boundary_rejects_nonpositive_collection_windows(hours):
    with pytest.raises(ValueError, match="hours must be greater than 0"):
        collection_hours(hours)


def test_boundary_accepts_positive_collection_windows():
    assert collection_hours(1) == 1
    assert collection_hours(24, None) == 24
    assert collection_hours(24, 3) == 3


def test_config_stores_a_nonpositive_window_without_checking():
    assert CollectionConfig(time_window_hours=0).time_window_hours == 0
    assert CollectionConfig(time_window_hours=-1).time_window_hours == -1


def test_config_rejects_boolean_window_before_integer_coercion():
    with pytest.raises(ValidationError, match="time_window_hours must be an integer"):
        CollectionConfig.model_validate({"time_window_hours": True})


@pytest.mark.parametrize(
    "configured, args", [(24, ["--hours", "0"]), (24, ["--hours", "-1"]), (0, [])]
)
def test_cli_rejects_nonpositive_hours_at_the_boundary(configured, args, monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["beacon", *args])
    monkeypatch.setattr(cli, "print_banner", lambda: None)
    monkeypatch.setattr(cli, "configure_logging", lambda *args, **kwargs: None)
    config = SimpleNamespace(
        display=SimpleNamespace(icon_style="ascii"),
        ai=SimpleNamespace(provider="none"),
        collection=SimpleNamespace(time_window_hours=configured),
    )
    monkeypatch.setattr(
        cli,
        "StorageManager",
        lambda *args, **kwargs: SimpleNamespace(load_config=lambda: config, config_path=Path("x")),
    )
    started = []
    monkeypatch.setattr(cli, "BeaconOrchestrator", lambda *args, **kwargs: started.append(True))
    with pytest.raises(SystemExit) as exc:
        cli.main()
    assert exc.value.code == 2
    assert started == []
    assert "hours must be greater than 0" in capsys.readouterr().err


@pytest.mark.parametrize("hours", [0, -1])
def test_mcp_fetch_routes_nonpositive_hours_through_boundary(hours, tmp_path):
    service = BeaconPipelineService(runs_root=tmp_path)
    with pytest.raises(BeaconMcpError, match="hours must be greater than 0") as exc:
        asyncio.run(service.fetch_items(hours=hours))
    assert exc.value.code == "BC_INVALID_INPUT"


def test_orchestrator_uses_the_resolved_window_without_checking_again():
    orchestrator = object.__new__(BeaconOrchestrator)
    orchestrator.config = SimpleNamespace(collection=SimpleNamespace(time_window_hours=0))
    since = orchestrator._determine_time_window(3)
    delta = datetime.now(timezone.utc) - since
    assert timedelta(hours=3) - timedelta(seconds=2) <= delta <= timedelta(hours=3) + timedelta(seconds=2)
    # A stored 0 is used as given. The boundary already ran before this call.
    since = orchestrator._determine_time_window(None)
    delta = datetime.now(timezone.utc) - since
    assert delta <= timedelta(seconds=2)
