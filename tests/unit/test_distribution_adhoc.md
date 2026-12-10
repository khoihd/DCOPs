# Ad hoc computation distribution

Checks how the heuristic assigns computations to agents given topology, resource limits, and hosting information. [test_distribution_adhoc.py](test_distribution_adhoc.py)

Run with `uv run python -m pytest tests/unit/test_distribution_adhoc.py`.

## `TestDistributionAdHocFactorGraph`

### [`test_no_hints`](test_distribution_adhoc.py#L47)

- Creates `v1` with `Variable('v1', d1)`.
- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`.
- Captures `distribute(cg, agents, hints=None, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `agent_mapping.is_hosted(['v1', 'f1'])` evaluates to true.

### [`test_must_host_one`](test_distribution_adhoc.py#L60)

- Creates `v1` with `Variable('v1', d1)`.
- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`.
- Captures `distribute(cg, agents, hints, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `agent_mapping.computations_hosted('a1')` contains `'v1'` and `is_all_hosted(cg, agent_mapping)` evaluates to true.

### [`test_must_host_two_vars`](test_distribution_adhoc.py#L77)

- Creates `v1` with `Variable('v1', d1)`.
- Creates `v2` with `Variable('v2', d1)`.
- Creates `cg` with `ComputationsFactorGraph([cv1, cv2], [cf1])`.
- Captures `distribute(cg, agents, hints, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `agent_mapping.computations_hosted('a1')` contains `'v1'`, `agent_mapping.computations_hosted('a1')` contains `'v2'`, and `is_all_hosted(cg, agent_mapping)` evaluates to true.

### [`test_must_host_two_agents`](test_distribution_adhoc.py#L97)

- Creates `v1` with `Variable('v1', d1)`.
- Creates `v2` with `Variable('v2', d1)`.
- Creates `cg` with `ComputationsFactorGraph([cv1, cv2], [cf1])`.
- Captures `distribute(cg, agents, hints, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `agent_mapping.computations_hosted('a1')` contains `'v1'`, `agent_mapping.computations_hosted('a2')` contains `'v2'`, and `is_all_hosted(cg, agent_mapping)` evaluates to true.

### [`test_host_with`](test_distribution_adhoc.py#L118)

- Creates `v1` with `Variable('v1', d1)`.
- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Creates `cg` with `ComputationsFactorGraph([cv1, cv2], [cf1])`.
- Captures `distribute(cg, agents, hints, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('v1')` equals `agent_mapping.agent_for('f1')` and `is_all_hosted(cg, agent_mapping)` evaluates to true.

### [`test_host_on_highest_dependent_agent`](test_distribution_adhoc.py#L140)

- Captures `relation_from_str('f1', 'v1 + v2', [v1, v2])` in `f1`.
- Captures `relation_from_str('f2', 'v1 - v2 + v3', [v1, v2, v3])` in `f2`.
- Creates `cg` with `ComputationsFactorGraph([cv1, cv2, cv3], [cf1, cf2])`.
- Captures `distribute(cg, agents, hints, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('f1')` equals `'a1'`, `agent_mapping.agent_for('f2')` equals `'a2'`, and `is_all_hosted(cg, agent_mapping)` evaluates to true.

## `TestDistributionAdHocFactorGraphSecp`

In the shared setup, `self.cg` comes from `ComputationsFactorGraph([cv1, cv2, cv3, cm1], [cmf1, cr1, cr2])`.

### [`test_model_on_single_agent`](test_distribution_adhoc.py#L193)

Creates `hints` with `DistributionHints(must_host={'a1': ['v1'], 'a2': ['v2']}, host_with={'m1': ['mf1']})` and captures `distribute(self.cg, agents, hints, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('m1')` equals `agent_mapping.agent_for('mf1')` and `is_all_hosted(self.cg, agent_mapping)` evaluates to true.

### [`test_model_on_dependent_light`](test_distribution_adhoc.py#L208)

Creates `hints` with `DistributionHints(must_host={'a1': ['v1'], 'a2': ['v2']}, host_with={'m1': ['mf1']})` and captures `distribute(self.cg, agents, hints, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `['a1', 'a2']` contains `agent_mapping.agent_for('m1')`, `['a1', 'a2']` contains `agent_mapping.agent_for('mf1')`, and `is_all_hosted(self.cg, agent_mapping)` evaluates to true.

### [`test_rule_with_model`](test_distribution_adhoc.py#L223)

Creates `hints` with `DistributionHints(must_host={'a1': ['v1'], 'a3': ['v2']}, host_with={'m1': ['mf1']})` and captures `distribute(self.cg, agents, hints, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('r1')` equals `agent_mapping.agent_for('v2')` or `agent_mapping.agent_for('m1')` equals `agent_mapping.agent_for('r1')` and `is_all_hosted(self.cg, agent_mapping)` evaluates to true.

### [`test_rule_with_light`](test_distribution_adhoc.py#L243)

Creates `hints` with `DistributionHints(must_host={'a1': ['v1'], 'a3': ['v2']}, host_with={'m1': ['mf1']})` and captures `distribute(self.cg, agents, hints, memory_footprint_estimate=lambda x: 10)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('v3')` equals `agent_mapping.agent_for('r2')` and `is_all_hosted(self.cg, agent_mapping)` evaluates to true.

## `TestDynamicDistributionRepair`

### [`test_remove_repair_reports_unsupported`](test_distribution_adhoc.py#L259)

Checks that `distribute_remove(None, None, 'a1')` raises `ImpossibleDistributionException` with a message matching `'does not support dynamic distribution repair after agent removal'`.

### [`test_add_repair_reports_unsupported`](test_distribution_adhoc.py#L269)

Checks that `distribute_add(None, 'a1', None)` raises `ImpossibleDistributionException` with a message matching `'does not support dynamic distribution repair after agent addition'`.
