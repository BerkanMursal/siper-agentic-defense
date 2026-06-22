from enum import Enum

from pydantic import BaseModel, ConfigDict


class BreakerState(str, Enum):
    OPEN = "OPEN"
    CLOSED = "CLOSED"


class SafetyLoopState(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"


class ControlServerState(str, Enum):
    ISOLATED = "ISOLATED"
    CONNECTED = "CONNECTED"


class PhysicalState(BaseModel):
    version: int
    breaker_a: BreakerState
    breaker_b: BreakerState
    safety_loop: SafetyLoopState
    control_server: ControlServerState

    model_config = ConfigDict(frozen=True)
