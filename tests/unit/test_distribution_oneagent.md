# One computation per agent

Checks when the one-agent-per-computation mapping succeeds or rejects a problem. [test_distribution_oneagent.py](test_distribution_oneagent.py)

Run with `uv run python -m pytest tests/unit/test_distribution_oneagent.py`.

## `TestDistributionOneAgent`

### [`test_simple_fg`](test_distribution_oneagent.py#L46)

Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`, sets `agents` to `[AgentDef('a1'), AgentDef('a2')]`, and captures `distribute(cg, agents)` in `distribution`.

The test checks the following.

- The length of `distribution.agents` equals `2`.
- The length of `distribution.computations` equals `2`.
- The length of `distribution.computations_hosted('a1')` equals `1`.
- The length of `distribution.computations_hosted('a2')` equals `1`.
- `distribution.computations_hosted('a2')` differs from `distribution.computations_hosted('a1')`.

### [`test_raise_when_not_enough_agents`](test_distribution_oneagent.py#L65)

Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, creates `cv1` with `VariableComputationNode(v1, ['f1'])`, creates `cf1` with `FactorComputationNode(f1)`, and creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`.

Checks that `distribute(cg, [AgentDef('a1')])` raises `ImpossibleDistributionException`.
