# Runtime agents

Checks computation hosting, lifecycle, events, and behavior of local agents and their computations. [test_infra_agents.py](test_infra_agents.py)

Run with `uv run python -m pytest tests/unit/test_infra_agents.py`.

## Tests

### [`test_create`](test_infra_agents.py#L118)

Creates `comm` with `InProcessCommunicationLayer()` and creates `agent` with `Agent('agt1', comm)`.

The test checks the following.

- The name of `agent` equals `'agt1'`.
- `agent.computations()` evaluates to false.
- `agent.is_running` evaluates to false.
- `agent.communication` equals `comm`.
- `agent.address` equals `comm.address`.

### [`test_start`](test_infra_agents.py#L129)

Calls `agent.start()`.

Checks that `agent.is_running` evaluates to true, `agent.computations()` evaluates to false, and `set((c.name for c in agent.computations(include_technical=True)))` equals `{'_discovery_agt1'}`.

### [`test_stop`](test_infra_agents.py#L139)

Calls `agent.start()`.
Checks that `agent.is_running` evaluates to true.

Calls `agent.stop()`.
Checks that `agent.is_stopping` evaluates to true.

Calls `wait_run()`.
Checks that `agent.is_running` evaluates to false and `agent._on_stop` is called exactly once with no arguments.

### [`test_add_computation_before_start`](test_infra_agents.py#L155)

Creates `ping` with `PingComputation('agt1')` and calls `agent.add_computation(ping)`.

Checks that `agent.computation(ping.name)` equals `ping`, `agent.computation(ping.name).is_running` evaluates to false, and `agent.computation('foo')` raises `UnknownComputation`.

### [`test_add_computation_after_start`](test_infra_agents.py#L166)

Calls `agent.start()`, creates `ping` with `PingComputation('agt1')`, and calls `agent.add_computation(ping)`.

Checks that `agent.computation(ping.name)` equals `ping` and `agent.computation(ping.name).is_running` evaluates to false.

### [`test_run_computation`](test_infra_agents.py#L176)

Creates `ping` with `PingComputation('agt1')` and calls `agent.add_computation(ping)`.
Checks that `agent.run()` raises `AgentException`, `agent.computation(ping.name).is_running` evaluates to false, and `ping.on_start` receives no calls.

Calls `agent.start()`, calls `agent.run()`, and calls `wait_run()`.
Checks that `agent.computation(ping.name).is_running` evaluates to true and `ping.on_start` is called exactly once with no arguments.

Calls `agent.run()` and calls `wait_run()`.
Checks that `ping.on_start` receives no calls.

### [`test_run_computation_by_name`](test_infra_agents.py#L201)

Calls `agent.add_computation(ping2)`, calls `agent.start()`, calls `agent.run(ping1.name)`, and calls `wait_run()`.
Checks that `agent.computation(ping1.name).is_running` evaluates to true, `agent.computation(ping2.name).is_running` evaluates to false, and `ping1.on_start` is called exactly once with no arguments.

Calls `agent.run(ping1.name)`.
Checks that `agent.run('bar')` raises `UnknownComputation`.

### [`test_remove_computation`](test_infra_agents.py#L225)

Creates `ping1` with `PingComputation('p1')` and calls `agent.add_computation(ping1)`.
Checks that `agent.computations()` contains `ping1`.

Calls `agent.remove_computation(ping1.name)`.
Checks that `ping1` is absent from `agent.computations()` and `ping1.on_stop` receives no calls.

### [`test_remove_running_computation`](test_infra_agents.py#L237)

Creates `ping1` with `PingComputation('p1')` and calls `agent.add_computation(ping1)`.
Checks that `agent.computations()` contains `ping1`.

Calls `agent.run()`, calls `wait_run()`, and calls `agent.remove_computation(ping1.name)`.
Checks that `ping1` is absent from `agent.computations()`, `ping1.is_running` evaluates to false, and `ping1.on_stop` is called exactly once with no arguments.

### [`test_resilient_agent_replicates_regular_computation_starting_with_b`](test_infra_agents.py#L254)

- Creates `agent_def` with `AgentDef('agt1')`.
- Creates `agent` with `ResilientAgent('agt1', InProcessCommunicationLayer(), agent_def, replication=None)`.
- Captures `computation_with_def('Bregular', footprint=3)` in `computation`.
- Calls `agent.add_computation(computation)`.

Checks that `agent.replication_comp.add_computation` is called exactly once with `computation.computation_def, 3`.

### [`test_resilient_agent_does_not_replicate_repair_computations`](test_infra_agents.py#L267)

- Creates `agent` with `ResilientAgent('agt1', InProcessCommunicationLayer(), agent_def, replication=None)`.
- Captures `computation_with_def('repair_choice', footprint=3)` in `computation`.
- Calls `agent.add_computation(computation)`.
- Calls `agent.remove_computation(computation.name)`.

Checks that `agent.replication_comp.add_computation` receives no calls and `agent.replication_comp.remove_computation` receives no calls.

### [`test_pause_computation`](test_infra_agents.py#L282)

Creates `ping1` with `PingComputation('p1')` and calls `agent.add_computation(ping1)`.
Checks that `ping1.is_paused` evaluates to false and `agent.pause_computations(ping1.name)` raises `AgentException`.

Calls `agent.start()`, calls `wait_run()`, and calls `agent.pause_computations(ping1.name)`.
Checks that `ping1.is_paused` evaluates to true.

Calls `agent.unpause_computations(ping1.name)`.
Checks that `ping1.is_paused` evaluates to false.

### [`test_pause_several_computations`](test_infra_agents.py#L302)

Calls `agent.start()`, calls `wait_run()`, calls `agent.pause_computations(ping1.name)`, and calls `agent.pause_computations(ping2.name)`.
Checks that `ping1.is_paused` evaluates to true and `ping2.is_paused` evaluates to true.

Calls `agent.unpause_computations(None)`.
Checks that `ping1.is_paused` evaluates to false and `ping2.is_paused` evaluates to false.

### [`test_periodic_action`](test_infra_agents.py#L323)

Calls `agent.set_periodic_action(0.1, cb)`, calls `agent.start()`, and calls `sleep(0.25)`.

Checks that `2` is at most `len(list(mock.mock_calls))` and the length of `list(mock.mock_calls)` is at most `3`.

### [`test_periodic_action_not_called`](test_infra_agents.py#L336)

Calls `agent.set_periodic_action(1, cb)`, calls `agent.start()`, and calls `sleep(0.25)`.

Checks that `list(mock.mock_calls)` evaluates to false.

### [`test_several_periodic_action`](test_infra_agents.py#L348)

Calls `agent.set_periodic_action(0.1, cb1)`, calls `agent.set_periodic_action(0.1, cb2)`, calls `agent.start()`, and calls `sleep(0.25)`.

Checks that `2` is at most `len(list(mock1.mock_calls))` and the length of `list(mock1.mock_calls)` is at most `3` and `2` is at most `len(list(mock2.mock_calls))` and the length of `list(mock2.mock_calls)` is at most `3`.

### [`test_several_actions_different_period`](test_infra_agents.py#L368)

Calls `agent.set_periodic_action(0.1, cb1)`, calls `agent.set_periodic_action(0.2, cb2)`, calls `agent.start()`, and calls `sleep(0.5)`.

Checks that `4` is at most `len(list(mock1.mock_calls))` and the length of `list(mock1.mock_calls)` is at most `5` and `2` is at most `len(list(mock2.mock_calls))` and the length of `list(mock2.mock_calls)` is at most `3`.

### [`test_remove_action`](test_infra_agents.py#L388)

Captures `agent.set_periodic_action(0.1, cb1)` in `handle`, calls `agent.start()`, and calls `sleep(0.5)`.
Checks that `4` is at most `len(list(mock1.mock_calls))` and the length of `list(mock1.mock_calls)` is at most `5`.

Calls `agent.remove_periodic_action(handle)` and calls `sleep(0.5)`.
Checks that `mock1` receives no calls.
