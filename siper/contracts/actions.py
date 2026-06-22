from enum import Enum


class Criticality(str, Enum):
    CRITICAL = "CRITICAL"
    NON_CRITICAL = "NON_CRITICAL"


class Action(str, Enum):
    ISOLATE_CONTROL_SERVER = "ISOLATE_CONTROL_SERVER"
    OPEN_BREAKER_B = "OPEN_BREAKER_B"
    ANALYZE_LOG = "ANALYZE_LOG"
    GENERATE_REPORT = "GENERATE_REPORT"


CRITICAL_ACTIONS: frozenset[Action] = frozenset(
    {
        Action.ISOLATE_CONTROL_SERVER,
        Action.OPEN_BREAKER_B,
    }
)


def criticality_of(action: Action) -> Criticality:
    if action in CRITICAL_ACTIONS:
        return Criticality.CRITICAL
    return Criticality.NON_CRITICAL
