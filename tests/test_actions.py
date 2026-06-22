from siper.contracts.actions import (
    Action,
    Criticality,
    CRITICAL_ACTIONS,
    criticality_of,
)


def test_critical_actions_contains_ot_critical_actions():
    assert Action.ISOLATE_CONTROL_SERVER in CRITICAL_ACTIONS
    assert Action.OPEN_BREAKER_B in CRITICAL_ACTIONS


def test_non_critical_actions_are_not_critical():
    assert Action.ANALYZE_LOG not in CRITICAL_ACTIONS
    assert Action.GENERATE_REPORT not in CRITICAL_ACTIONS


def test_criticality_of_returns_expected_values():
    assert criticality_of(Action.ISOLATE_CONTROL_SERVER) == Criticality.CRITICAL
    assert criticality_of(Action.OPEN_BREAKER_B) == Criticality.CRITICAL
    assert criticality_of(Action.ANALYZE_LOG) == Criticality.NON_CRITICAL
    assert criticality_of(Action.GENERATE_REPORT) == Criticality.NON_CRITICAL
