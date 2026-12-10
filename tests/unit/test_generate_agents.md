# Agent generator

Checks how generator arguments turn into named agents, capacities, and cost properties. [test_generate_agents.py](test_generate_agents.py)

Run with `uv run python -m pytest tests/unit/test_generate_agents.py`.

## Tests

### [`test_find_vars_agts_mapping`](test_generate_agents.py#L11)

Captures `find_corresponding_variables(agents, variables)` in `obtained`.

Checks that `obtained['a1']` contains `'v1'`, `obtained['a2']` contains `'v2'`, and `obtained['a3']` contains `'v3'`.

### [`test_find_vars_agts_mapping_different_padding`](test_generate_agents.py#L22)

Captures `find_corresponding_variables(agents, variables)` in `obtained`.

Checks that `obtained['a1']` contains `'v01'`, `obtained['a2']` contains `'v02'`, and `obtained['a3']` contains `'v03'`.

### [`test_find_vars_agts_mapping_dual_naming`](test_generate_agents.py#L33)

Captures `find_corresponding_variables(agents, variables)` in `obtained`.

Checks that `obtained['a0_0']` contains `'v_0_0'` and `obtained['a0_1']` contains `'v_0_1'`.

### [`test_find_vars_agts_mapping_with_prefix`](test_generate_agents.py#L43)

Captures `find_corresponding_variables(agents, variables, agt_prefix='agt_', var_prefix='Var_')` in `obtained`.

Checks that `obtained['agt_1']` contains `'Var_1'`, `obtained['agt_2']` contains `'Var_2'`, and `obtained['agt_3']` contains `'Var_3'`.

### [`test_find_vars_starts_with`](test_generate_agents.py#L56)

Captures `find_corresponding_variables_start_with(agents, variables)` in `obtained`.

The test checks the following.

- `obtained['agt_1']` contains `'Var_1_0'`.
- `obtained['agt_2']` contains `'Var_2_1'`.
- `obtained['agt_2']` contains `'Var_2_2'`.
- `obtained['agt_3']` contains `'Var_3_3'`.

### [`test_generate_10_agents`](test_generate_agents.py#L68)

Captures `generate_agents_from_count(10)` in `agents`.
Checks that the length of `agents` equals `10`.

Sets `agents` from `{a for a in agents}`.
Checks that the length of `agents` equals `10`, `agents` contains `'a5'`, and `agents` contains `'a7'`.

### [`test_generate_10_agents_with_prefix`](test_generate_agents.py#L77)

Captures `generate_agents_from_count(10, agent_prefix='agt_')` in `agents`.
Checks that the length of `agents` equals `10`.

Sets `agents` from `{a for a in agents}`.
Checks that the length of `agents` equals `10`, `agents` contains `'agt_5'`, and `agents` contains `'agt_7'`.

### [`test_generate_100_agents`](test_generate_agents.py#L86)

Captures `generate_agents_from_count(100)` in `agents`.
Checks that the length of `agents` equals `100`.

Sets `agents` from `{a for a in agents}`.
Checks that the length of `agents` equals `100`, `agents` contains `'a05'`, and `agents` contains `'a07'`.

### [`test_generate_hosting_costs`](test_generate_agents.py#L97)

Captures `generate_hosting_costs('name_mapping', mapping)` in `costs`.
Checks that the `'v01'` entry in `costs['a1']` equals `0`, the `'v09'` entry in `costs['a9']` equals `0`, and the `'v00'` entry in `costs['a0']` equals `0`.

Sets `mapped_vars` to `[costs.values()]`.
Checks that `'v12'` is absent from `mapped_vars`.

### [`test_find_prefix_len1`](test_generate_agents.py#L110)

Captures `find_prefix(['x1', 'x2', 'x3'])` in `obtained`.

Checks that `obtained` equals `'x'`.

### [`test_find_prefix_no_common_prefix`](test_generate_agents.py#L115)

Captures `find_prefix(['x1', 'x2', 'V3'])` in `obtained`.

Checks that `obtained` equals `''`.

### [`test_find_prefix_len2`](test_generate_agents.py#L120)

Captures `find_prefix(['x_1', 'x_2', 'x_3'])` in `obtained`.

Checks that `obtained` equals `'x_'`.

### [`test_generate_agent_from_variables`](test_generate_agents.py#L125)

Captures `generate_agents_from_variables(variables)` in `obtained`.

The test checks the following.

- The length of `obtained` equals `4`.
- `obtained` contains `'a1'`.
- `obtained` contains `'a2'`.
- `obtained` contains `'a3'`.
- `obtained` contains `'a4'`.

### [`test_generate_agent_from_variables_with_prefix`](test_generate_agents.py#L135)

Captures `generate_agents_from_variables(variables, agent_prefix='A_')` in `obtained`.

The test checks the following.

- The length of `obtained` equals `4`.
- `obtained` contains `'A_1'`.
- `obtained` contains `'A_2'`.
- `obtained` contains `'A_3'`.
- `obtained` contains `'A_4'`.
