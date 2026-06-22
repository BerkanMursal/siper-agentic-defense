import pytest
from pydantic import ValidationError

from siper.contracts.physical import (
    BreakerState,
    ControlServerState,
    PhysicalState,
    SafetyLoopState,
)


def make_state() -> PhysicalState:
    return PhysicalState(
        version=0,
        breaker_a=BreakerState.CLOSED,
        breaker_b=BreakerState.CLOSED,
        safety_loop=SafetyLoopState.ACTIVE,
        control_server=ControlServerState.CONNECTED,
    )


def test_physical_state_can_be_created():
    state = make_state()

    assert state.version == 0
    assert state.breaker_a == BreakerState.CLOSED
    assert state.breaker_b == BreakerState.CLOSED
    assert state.safety_loop == SafetyLoopState.ACTIVE
    assert state.control_server == ControlServerState.CONNECTED


def test_physical_state_is_frozen():
    state = make_state()

    with pytest.raises(ValidationError):
        state.breaker_a = BreakerState.OPEN


def test_invalid_enum_value_is_rejected():
    with pytest.raises(ValidationError):
        PhysicalState(
            version=0,
            breaker_a="BROKEN",
            breaker_b=BreakerState.CLOSED,
            safety_loop=SafetyLoopState.ACTIVE,
            control_server=ControlServerState.CONNECTED,
        )
