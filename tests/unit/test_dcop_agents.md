# Agent model objects

Checks agent capacity and the communication and hosting costs assigned to agents and computations. [test_dcop_agents.py](test_dcop_agents.py)

Run with `uv run python -m pytest tests/unit/test_dcop_agents.py`.

## Tests

### [`test_name_only`](test_dcop_agents.py#L35)

Creates `a` with `AgentDef('a1')`.

Checks that the name of `a` equals `'a1'`.

### [`test_with_capacity`](test_dcop_agents.py#L40)

Creates `a` with `AgentDef('a1', capacity=10)`.

Checks that the name of `a` equals `'a1'` and `a.capacity` equals `10`.

### [`test_with_arbitrary_attr`](test_dcop_agents.py#L47)

Creates `a` with `AgentDef('a1', foo=15)`.

Checks that the name of `a` equals `'a1'` and `a.foo` equals `15`.

### [`test_with_various_attr`](test_dcop_agents.py#L54)

Creates `a` with `AgentDef('a1', foo=15, bar='bar')`.

Checks that the name of `a` equals `'a1'`, `a.foo` equals `15`, and `a.bar` equals `'bar'`.

### [`test_with_default_hosting_cost`](test_dcop_agents.py#L62)

Creates `a` with `AgentDef('a1', default_hosting_cost=15)`.

Checks that the name of `a` equals `'a1'` and `a.hosting_cost('foo')` equals `15`.

### [`test_with_hosting_cost`](test_dcop_agents.py#L69)

Creates `a` with `AgentDef('a1', hosting_costs={'foo': 5, 'bar': 7})`.

The test checks the following.

- The name of `a` equals `'a1'`.
- `a.hosting_cost('foo')` equals `5`.
- `a.hosting_cost('bar')` equals `7`.
- `a.hosting_cost('pouet')` equals `0`.

### [`test_with_default_route`](test_dcop_agents.py#L78)

Creates `a` with `AgentDef('a1', default_route=12)`.

Checks that the name of `a` equals `'a1'`, `a.route('foo')` equals `12`, and `a.route('bar')` equals `12`.

### [`test_with_routes`](test_dcop_agents.py#L86)

Creates `a` with `AgentDef('a1', routes={'psycho': 5, 'killer': 7})`.

The test checks the following.

- The name of `a` equals `'a1'`.
- `a.route('psycho')` equals `5`.
- `a.route('killer')` equals `7`.
- `a.route('ahahah')` equals `1`.

### [`test_create_agents_from_range`](test_dcop_agents.py#L95)

Captures `create_agents('a', range(20), default_route=2, default_hosting_costs=7)` in `agts`.

Checks that `agts['a08']` is an instance of `AgentDef` and the length of `agts` equals `20`.

### [`test_create_agents_with_capacity`](test_dcop_agents.py#L101)

Captures `create_agents('a', range(20), capacity=100)` in `agts`.

Checks that `agts['a18']` is an instance of `AgentDef`, `agts['a05'].capacity` equals `100`, and the length of `agts` equals `20`.
