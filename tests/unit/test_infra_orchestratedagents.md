# Orchestrated agents

Checks the agent-side handling and reporting of orchestration work. [test_infra_orchestratedagents.py](test_infra_orchestratedagents.py)

Run with `uv run python -m pytest tests/unit/test_infra_orchestratedagents.py`.

## Tests

### [`test_start_orchestrated_agent_starts_mgt`](test_infra_orchestratedagents.py#L67)

Checks that `orchestrated_agent.is_running` evaluates to false.

Calls `orchestrated_agent.start()` and calls `sleep(0.1)`.
The test checks the following.

- `orchestrated_agent.is_running` evaluates to true.
- `orchestrated_agent._mgt_computation.is_running` evaluates to true.
- The name of `orchestrated_agent._mgt_computation` equals `'_mgt_a1'`.
- `orchestrated_agent._mgt_computation.footprint()` equals `0`.

### [`test_deploy_computation_request`](test_infra_orchestratedagents.py#L79)

- Calls `orchestrated_agent.start()`.
- Creates `comp_def` with `ComputationDef(comp_node, AlgorithmDef.build_with_default_param('dsa'))`.
- Calls `mgt.on_message('orchestrator', DeployMessage(comp_def), 0)`.
- Sets `calls` from `orchestrated_agent.add_computation.mock_calls`.

Checks that the length of `calls` equals `1`.

Sets `computation` from `args[0]`.
Checks that `computation` is an instance of `MessagePassingComputation` and `computation.is_running` evaluates to false.

### [`test_run_computations`](test_infra_orchestratedagents.py#L99)

Calls `orchestrated_agent.start()` and calls `mgt.on_message('orchestrator', RunAgentMessage(computations), 0)`.

Checks that `orchestrated_agent.run` is called exactly once with `['c1', 'c2', 'c3']`.

### [`test_pause_computations`](test_infra_orchestratedagents.py#L111)

Calls `orchestrated_agent.start()` and calls `mgt.on_message('orchestrator', PauseMessage(computations), 0)`.

Checks that `orchestrated_agent.pause_computations` is called exactly once with `['c1', 'c2', 'c3']`.

### [`test_stop_agent`](test_infra_orchestratedagents.py#L123)

Calls `orchestrated_agent.start()`, calls `mgt.on_message('orchestrator', StopAgentMessage(), 0)`, and calls `sleep(0.1)`.

Checks that `orchestrated_agent.is_running` evaluates to false.
