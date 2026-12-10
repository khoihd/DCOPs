# Factor-graph ILP distribution

Checks factor-graph placement, the construction of the placement model, and the resulting costs and constraints. [test_distribution_ilp_fgdp.py](test_distribution_ilp_fgdp.py)

Run with `uv run python -m pytest tests/unit/test_distribution_ilp_fgdp.py`.

## `TestDistributionLPFactorGraphWithHints`

### [`test_raises_if_methods_not_given`](test_distribution_ilp_fgdp.py#L83)

Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, creates `cv1` with `VariableComputationNode(v1, ['f1'])`, creates `cf1` with `FactorComputationNode(f1)`, and creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`.

Checks that `distribute(cg, [Agent('a1'), Agent('a2')], hints=None)` raises `ImpossibleDistributionException`.

### [`test_respect_must_host_for_var`](test_distribution_ilp_fgdp.py#L92)

- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Creates `a1` with `AgentDef('a1', capacity=200, default_hosting_cost=1, hosting_costs={'v1': 0})`.
- Creates `a2` with `AgentDef('a2', capacity=200, default_hosting_cost=1)`.
- Captures `distribute(cg, [a1, a2], hints=None, memory_footprint_estimate=ms.memory_footprint_estimate, communication_load=ms.communication_load)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('v1')` equals `'a1'`.

### [`test_respect_must_host_for_fac`](test_distribution_ilp_fgdp.py#L110)

- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Creates `a1` with `AgentDef('a1', capacity=200, default_hosting_cost=1, hosting_costs={'f1': 0})`.
- Creates `a2` with `AgentDef('a2', capacity=200, default_hosting_cost=1)`.
- Captures `distribute(cg, [a1, a2], hints=None, memory_footprint_estimate=ms.memory_footprint_estimate, communication_load=ms.communication_load)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('f1')` equals `'a1'`.

### [`test_respect_must_host_for_fac_and_var`](test_distribution_ilp_fgdp.py#L128)

- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Creates `a1` with `AgentDef('a1', capacity=200, default_hosting_cost=1, hosting_costs={'f1': 0})`.
- Creates `a2` with `AgentDef('a2', capacity=200, default_hosting_cost=1, hosting_costs={'v1': 0})`.
- Captures `distribute(cg, [a1, a2], hints=None, memory_footprint_estimate=ms.memory_footprint_estimate, communication_load=ms.communication_load)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('f1')` equals `'a1'` and `agent_mapping.agent_for('v1')` equals `'a2'`.

### [`test_respect_must_host_for_fac_and_var_same_agent`](test_distribution_ilp_fgdp.py#L148)

- Captures `relation_from_str('f1', 'v1 * 0.5 + v2', [v1, v2])` in `f1`.
- Creates `a1` with `AgentDef('a1', capacity=200, default_hosting_cost=1, hosting_costs={'f1': 0, 'v1': 0})`.
- Creates `a2` with `AgentDef('a2', capacity=200, default_hosting_cost=1)`.
- Captures `distribute(cg, [a1, a2], hints=None, memory_footprint_estimate=ms.memory_footprint_estimate, communication_load=ms.communication_load)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('f1')` equals `'a1'` and `agent_mapping.agent_for('v1')` equals `'a1'`.

### [`test_respect_must_host_all_computation_fixed`](test_distribution_ilp_fgdp.py#L168)

- Captures `relation_from_str('f1', 'v1 * 0.5 + v2', [v1, v2])` in `f1`.
- Creates `a1` with `AgentDef('a1', capacity=200, default_hosting_cost=1, hosting_costs={'f1': 0, 'v1': 0})`.
- Creates `a2` with `AgentDef('a2', capacity=200, default_hosting_cost=1, hosting_costs={'v2': 0})`.
- Captures `distribute(cg, [a1, a2], hints=None, memory_footprint_estimate=ms.memory_footprint_estimate, communication_load=ms.communication_load)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('f1')` equals `'a1'`, `agent_mapping.agent_for('v1')` equals `'a1'`, and `agent_mapping.agent_for('v2')` equals `'a2'`.

### [`test_respect_must_host_all_computation_invalid`](test_distribution_ilp_fgdp.py#L190)

- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`.
- Creates `a1` with `AgentDef('a1', capacity=200, default_hosting_cost=1, hosting_costs={'f1': 0, 'v1': 0})`.
- Creates `a2` with `AgentDef('a2', capacity=200, default_hosting_cost=1)`.

Checks that `distribute(cg, [a1, a2], hints=None, memory_footprint_estimate=ms.memory_footprint_estimate, communication_load=ms.communication_load)` raises `ImpossibleDistributionException`.

## `ILPFGDP`

### [`test_comm`](test_distribution_ilp_fgdp.py#L223)

- Captures `relation_from_str('f1', 'v1 * 0.5 + v2 + v3', [v1, v2, v3])` in `f1`.
- Creates `a1` with `AgentDef('a1', capacity=200, default_hosting_cost=1, hosting_costs={'v1': 0, 'v2': 0})`.
- Creates `a2` with `AgentDef('a2', capacity=200, default_hosting_cost=1)`.
- Captures `distribute(cg, [a1, a2], hints=None, memory_footprint_estimate=ms.memory_footprint_estimate, communication_load=ms.communication_load)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('f1')` equals `'a1'` and `agent_mapping.agent_for('v3')` equals `'a2'`.

### [`test_comm_not_enough_place`](test_distribution_ilp_fgdp.py#L248)

- Captures `relation_from_str('f1', 'v1 * 0.5 + v2 + v3', [v1, v2, v3])` in `f1`.
- Creates `a2` with `AgentDef('a2', capacity=200, default_hosting_cost=1)`.
- Sets `a1.capacity` to `15`.
- Captures `distribute(cg, [a1, a2], hints=None, memory_footprint_estimate=ms.memory_footprint_estimate, communication_load=ms.communication_load)` in `agent_mapping`.

Checks that `agent_mapping.agent_for('f1')` equals `'a2'` and `agent_mapping.agent_for('v3')` equals `'a2'`.

## `DynamicDistributionRepair`

### [`test_remove_repair_reports_unsupported`](test_distribution_ilp_fgdp.py#L274)

Checks that `distribute_remove(None, None, 'a1')` raises `ImpossibleDistributionException` with a message matching `'does not support dynamic distribution repair after agent removal'`.

### [`test_add_repair_reports_unsupported`](test_distribution_ilp_fgdp.py#L284)

Checks that `distribute_add(None, 'a1', None)` raises `ImpossibleDistributionException` with a message matching `'does not support dynamic distribution repair after agent addition'`.

## `UtilityFunctions`

### [`test_build_alphaijk_one_var_one_fac`](test_distribution_ilp_fgdp.py#L308)

Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, creates `cf1` with `FactorComputationNode(f1)`, creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`, and captures `_build_alphaijk_binvars(cg, agents_names)` in `alphas`.

Checks that the length of `alphas` equals `2`, `alphas` contains `(('v1', 'f1'), 'a1')`, and `alphas` contains `(('v1', 'f1'), 'a2')`.

### [`test_build_alphaijk_one_var_two_fac`](test_distribution_ilp_fgdp.py#L323)

- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Captures `relation_from_str('f2', 'v1 * 0.5', [v1])` in `f2`.
- Creates `cg` with `ComputationsFactorGraph([cv1], [cf1, cf2])`.
- Captures `_build_alphaijk_binvars(cg, agents_names)` in `alphas`.

The test checks the following.

- The length of `alphas` equals `4`.
- `alphas` contains `(('v1', 'f1'), 'a1')`.
- `alphas` contains `(('v1', 'f2'), 'a1')`.
- `alphas` contains `(('v1', 'f1'), 'a2')`.
- `alphas` contains `(('v1', 'f2'), 'a2')`.

### [`test_obj_function`](test_distribution_ilp_fgdp.py#L342)

- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`.
- Captures `_build_alphaijk_binvars(cg, agents_names)` in `alphas`.
- Captures `_objective_function(cg, communication_load, alphas, agents_names)` in `obj`.

Checks that the length of `obj.sorted_keys()` equals `2`.

## `ComputationMemory`

### [`test_var_fac_nolink`](test_distribution_ilp_fgdp.py#L372)

Captures `relation_from_str('f1', '0.5', [])` in `f1`, creates `cv1` with `VariableComputationNode(v1, [])`, creates `cf1` with `FactorComputationNode(f1)`, and creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`.

Checks that `_memory_footprint_estimate_in_cg('v1', cg, memory_footprint_estimate)` equals `0` and `_memory_footprint_estimate_in_cg('f1', cg, memory_footprint_estimate)` equals `0`.

### [`test_var_fac_link`](test_distribution_ilp_fgdp.py#L384)

Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, creates `cv1` with `VariableComputationNode(v1, ['f1'])`, creates `cf1` with `FactorComputationNode(f1)`, and creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`.

Checks that `_memory_footprint_estimate_in_cg('v1', cg, memory_footprint_estimate)` equals `4 * VARIABLE_UNIT_SIZE` and `_memory_footprint_estimate_in_cg('f1', cg, memory_footprint_estimate)` equals `4`.

### [`test_fac_2var`](test_distribution_ilp_fgdp.py#L398)

Captures `relation_from_str('f1', 'v1 * 0.5+v2', [v1, v2])` in `f1`, creates `cv2` with `VariableComputationNode(v2, ['f1'])`, creates `cf1` with `FactorComputationNode(f1)`, and creates `cg` with `ComputationsFactorGraph([cv1, cv2], [cf1])`.

Checks that `_memory_footprint_estimate_in_cg('f1', cg, memory_footprint_estimate)` equals `8`.
