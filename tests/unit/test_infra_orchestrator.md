# Orchestrator messages and behavior

Checks control messages, serialization, and the orchestrator’s handling of runtime events. [test_infra_orchestrator.py](test_infra_orchestrator.py)

Run with `uv run python -m pytest tests/unit/test_infra_orchestrator.py`.

## Tests

### [`test_serialize_RepairReadyMessage`](test_infra_orchestrator.py#L16)

Creates `msg` with `RepairReadyMessage('a1', ['c1', 'c2', 'c3'])`, converts `msg` to its simple representation in `msg_repr`, and calls `json.dumps(msg_repr)`.
This is a smoke check. The test requires the operation to complete without raising and makes no explicit assertion about the result.

### [`test_global_metrics_cycle_change_uses_completed_cycle`](test_infra_orchestrator.py#L48)

Captures `_metrics_manager('cycle_change').global_metrics('RUNNING', 12)` in `metrics`.

Checks that the `'cycle'` entry in `metrics` equals `3`.

### [`test_global_metrics_period_uses_agent_cycle_count`](test_infra_orchestrator.py#L54)

Captures `_metrics_manager('period').global_metrics('RUNNING', 12)` in `metrics`.

Checks that the `'cycle'` entry in `metrics` equals `5`.

### [`test_computation_finished_message_stops_when_all_finished`](test_infra_orchestrator.py#L68)

Captures `_end_message_manager()` in `mgt`, sets `mgt._computation_status['c1']` to `'finished'`, and calls `mgt._on_computation_end_msg('a2', ComputationFinishedMessage('a2', 'c2', 'finished'), 0)`.

Checks that `mgt._computation_status` equals `{'c1': 'finished', 'c2': 'finished'}` and `mgt._orchestrator_stop_agents` is called exactly once with no arguments.

### [`test_computation_running_status_resets_finished_state`](test_infra_orchestrator.py#L80)

Captures `_end_message_manager()` in `mgt`, sets `mgt._computation_status` to `{'c1': 'finished', 'c2': 'finished'}`, and calls `mgt._on_computation_end_msg('a2', ComputationFinishedMessage('a2', 'c2', 'running'), 0)`.

Checks that `mgt._computation_status` equals `{'c1': 'finished', 'c2': 'running'}` and `mgt._orchestrator_stop_agents` receives no calls.

### [`test_process_event_waits_for_current_event_completion`](test_infra_orchestrator.py#L104)

Creates `first` with `DcopEvent('e1', actions=[])`, captures `_scenario_orchestrator([first, second])` in `orchestrator`, calls `orchestrator._process_event()`, and calls `orchestrator._process_event()`.
Checks that `orchestrator._mgt_method` is called exactly once with `'_orchestrator_scenario_event', first`.

Calls `orchestrator._on_scenario_event_completed()`.
Checks that the call count of `orchestrator._mgt_method` equals `2` and the most recent call to `orchestrator._mgt_method` uses `'_orchestrator_scenario_event', second`.

### [`test_add_agent_event_uses_arrival_path_without_removal_repair`](test_infra_orchestrator.py#L134)

Captures `_scenario_manager()` in `mgt`, creates `event` with `DcopEvent('e1', actions=[EventAction('add_agent', agent='a_new')])`, and calls `mgt._orchestrator_scenario_event(Message('scenario_event', event), 0)`.

The test checks the following.

- `mgt._request_pause` is called exactly once with no arguments.
- `mgt._agents_arrival` is called exactly once with `['a_new']`.
- `mgt._agents_removal` receives no calls.
- `mgt._request_resume` is called exactly once with no arguments.
- `mgt._orchestrator._on_scenario_event_completed` is called exactly once with no arguments.

### [`test_event_with_add_and_remove_runs_removal_repair_once`](test_infra_orchestrator.py#L147)

- Captures `_scenario_manager()` in `mgt`.
- Creates `event` with `DcopEvent('e1', actions=[EventAction('add_agent', agent='a_new'), EventAction('remove_agent', agent='a_old')])`.
- Calls `mgt._orchestrator_scenario_event(Message('scenario_event', event), 0)`.

The test checks the following.

- `mgt._agents_arrival` is called exactly once with `['a_new']`.
- `mgt._agents_removal` is called exactly once with `['a_old']`.
- `mgt._request_resume` receives no calls.
- `mgt._orchestrator._on_scenario_event_completed` receives no calls.

### [`test_agents_arrival_records_registered_agent_state`](test_infra_orchestrator.py#L165)

Captures `object.__new__(AgentsMgt)` in `mgt`, sets `mgt.discovery.agents.return_value` to `['a1']`, sets `mgt._agts_state` to `{}`, and calls `mgt._agents_arrival(['a1', 'a2'])`.

Checks that `mgt._agts_state` equals `{'a1': 'running'}`, `mgt.logger.info` is called exactly once, and `mgt.logger.warning` is called exactly once.
