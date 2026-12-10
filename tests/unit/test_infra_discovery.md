# Runtime discovery

Checks how computations, agents, and replicas register and how subscribers learn about changes. [test_infra_discovery.py](test_infra_discovery.py)

Run with `uv run python -m pytest tests/unit/test_infra_discovery.py`.

## Tests

### [`test_register_agent_without_publish`](test_infra_discovery.py#L87)

Calls `standalone_discovery.register_agent('agt1', 'addr1', publish=False)`.

Checks that `standalone_discovery.agents()` contains `'agt1'` and `standalone_discovery.agent_address('agt1')` equals `'addr1'`.

### [`test_register_agent_publish_with_no_directory`](test_infra_discovery.py#L94)

Calls `standalone_discovery.register_agent('agt1', 'addr1')`.

Checks that `standalone_discovery.agents()` contains `'agt1'` and `standalone_discovery.agent_address('agt1')` equals `'addr1'`.

### [`test_unregister_agent_without_publish`](test_infra_discovery.py#L101)

Calls `standalone_discovery.register_agent('agt1', 'addr1', publish=False)` and calls `standalone_discovery.unregister_agent('agt1', publish=False)`.

Checks that `'agt1'` is absent from `standalone_discovery.agents()` and `standalone_discovery.agent_address('agt1')` raises `UnknownAgent`.

### [`test_raises_on_address_for_unknown_agent`](test_infra_discovery.py#L110)

Calls `standalone_discovery.register_agent('agt1', 'addr1', publish=False)`.

Checks that `standalone_discovery.agent_address('agt2')` raises `UnknownAgent`.

### [`test_register_agent_publish_on_directory`](test_infra_discovery.py#L117)

Sets `(agt_dir, agt_dis, _)` from `directory_discovery`, calls `agt_dis.discovery.register_agent('agt1', 'addr1')`, and calls `wait_run()`.

Checks that `agt_dir.discovery.agent_address('agt1')` equals `'addr1'` and `agt_dis.discovery.agent_address('agt1')` equals `'addr1'`.

### [`test_unregister_agent_publish_on_directory`](test_infra_discovery.py#L128)

Calls `agt_dis.discovery.register_agent('agt_new', 'addr_new')`, calls `wait_run()`, calls `agt_dis.discovery.unregister_agent('agt_new', 'addr_new')`, and calls `wait_run()`.

Checks that `agt_dir.discovery.agent_address('agt_new')` raises `UnknownAgent` and `agt_dis.discovery.agent_address('agt_new')` raises `UnknownAgent`.

### [`test_unregister_agent_with_computation_fails`](test_infra_discovery.py#L143)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`, calls `agt1.discovery.register_agent('agt_new', 'addr_new')`, and calls `agt1.discovery.register_computation('comp_new', 'agt_new')`.

Checks that `agt1.discovery.unregister_agent('agt_new')` raises `DiscoveryException`.

### [`test_subscribe_agent_cb`](test_infra_discovery.py#L155)

Calls `agt_dir.discovery.register_agent('agt_new', 'addr_new')`, calls `wait_run()`, captures `agt_dis.discovery.subscribe_agent('agt_new', MagicMock())` in `cb`, and calls `wait_run()`.

Checks that `cb` is called exactly once with `'agent_added', 'agt_new', 'addr_new'`.

### [`test_subscribe_agent_cb_one_shot`](test_infra_discovery.py#L165)

Calls `wait_run()`, captures `agt2.discovery.subscribe_agent('agt_new', MagicMock(), one_shot=True)` in `cb`, calls `agt1.discovery.unregister_agent('agt_new', 'addr_new')`, and calls `wait_run()`.

Checks that `cb` is called exactly once with `'agent_added', 'agt_new', 'addr_new'`.

### [`test_subscribe_agent_cb_several`](test_infra_discovery.py#L179)

Calls `agt1.discovery.register_agent('agt_new', 'addr_new')`, calls `wait_run()`, captures `agt2.discovery.subscribe_agent('agt_new', MagicMock(), one_shot=False)` in `cb`, and calls `wait_run()`.
Checks that the most recent call to `cb` uses `'agent_added', 'agt_new', 'addr_new'`.

Calls `agt1.discovery.unregister_agent('agt_new', 'addr_new')` and calls `wait_run()`.
Checks that the most recent call to `cb` uses `'agent_removed', 'agt_new', None`.

### [`test_subscribe_agent_cb_called_once`](test_infra_discovery.py#L194)

Calls `agt2.discovery.subscribe_agent('agt_new')`, calls `wait_run()`, calls `agt1.discovery.register_agent('agt_new', 'addr_new2')`, and calls `wait_run()`.

Checks that `cb` is called exactly once with `'agent_added', 'agt_new', 'addr_new2'`.

### [`test_subscribe_agent_on_second_agt`](test_infra_discovery.py#L211)

Calls `wait_run()`, captures `agt2.discovery.subscribe_agent('agt_new', MagicMock())` in `cb`, calls `wait_run()`, and calls `wait_run()`.

Checks that `agt_dir.discovery.agent_address('agt_new')` equals `'addr_new'`, `agt2.discovery.agent_address('agt_new')` equals `'addr_new'`, and `cb` is called exactly once with `'agent_added', 'agt_new', 'addr_new'`.

### [`test_unsubscribe_all_cb`](test_infra_discovery.py#L226)

Calls `agt1.discovery.register_agent('agt_new', 'addr_new')`, captures `agt2.discovery.subscribe_agent('agt_new', MagicMock())` in `cb`, captures `agt2.discovery.subscribe_agent('agt_new', MagicMock())` in `cb2`, and calls `wait_run()`.
Checks that the most recent call to `cb` uses `'agent_added', 'agt_new', 'addr_new'` and the most recent call to `cb2` uses `'agent_added', 'agt_new', 'addr_new'`.

Captures `agt2.discovery.unsubscribe_agent('agt_new')` in `removed`.
Checks that `removed` equals `2`.

Calls `agt1.discovery.unregister_agent('agt_new', 'addr_new')` and calls `wait_run()`.
Checks that `cb` receives no calls and `cb2` receives no calls.

### [`test_unsubscribe_one_cb`](test_infra_discovery.py#L247)

Calls `agt1.discovery.register_agent('agt_new', 'addr_new')`, captures `agt2.discovery.subscribe_agent('agt_new', MagicMock())` in `cb2`, calls `wait_run()`, and captures `agt2.discovery.unsubscribe_agent('agt_new', cb)` in `removed`.
Checks that `removed` equals `1`.

Calls `agt1.discovery.unregister_agent('agt_new', 'addr_new')` and calls `wait_run()`.
Checks that `cb` receives no calls and the most recent call to `cb2` uses `'agent_removed', 'agt_new', None`.

### [`test_subscribe_all_agents`](test_infra_discovery.py#L266)

Calls `agt2.discovery.subscribe_all_agents()`, calls `agt1.discovery.register_agent('agt_new1', 'addr_new')`, calls `agt1.discovery.register_agent('agt_new2', 'addr_new')`, and calls `wait_run()`.
Checks that `agt2.discovery.agents()` contains `'agt_new1'` and `agt2.discovery.agents()` contains `'agt_new2'`.

Calls `agt1.discovery.unregister_agent('agt_new2')` and calls `wait_run()`.
Checks that `'agt_new2'` is absent from `agt2.discovery.agents()`.

### [`test_subscribe_all_agents_after`](test_infra_discovery.py#L283)

Calls `agt1.discovery.register_agent('agt_new2', 'addr_new2')`, calls `wait_run()`, captures `agt2.discovery.subscribe_all_agents(MagicMock())` in `cb`, and calls `wait_run()`.
The test checks the following.

- `agt2.discovery.agents()` contains `'agt_new1'`.
- `agt2.discovery.agents()` contains `'agt_new2'`.
- `cb` receives `[call('agent_added', 'agt_new1', 'addr_new1'), call('agent_added', 'agt_new2', 'addr_new2'), call('agent_added', 'agt1', agt1.address)]` in any order.

Calls `agt1.discovery.unregister_agent('agt_new2')` and calls `wait_run()`.
Checks that `'agt_new2'` is absent from `agt2.discovery.agents()`.

### [`test_subscribe_all_agents_with_cb`](test_infra_discovery.py#L308)

Captures `agt2.discovery.subscribe_all_agents(MagicMock())` in `cb`, calls `agt1.discovery.register_agent('agt_new1', 'addr_new1')`, calls `agt1.discovery.register_agent('agt_new2', 'addr_new2')`, and calls `wait_run()`.
Checks that `agt2.discovery.agents()` contains `'agt_new1'`, `agt2.discovery.agents()` contains `'agt_new2'`, and `cb` receives `[call('agent_added', 'agt_new1', 'addr_new1'), call('agent_added', 'agt_new2', 'addr_new2')]` in that order.

Calls `agt1.discovery.unregister_agent('agt_new2')` and calls `wait_run()`.
Checks that `'agt_new2'` is absent from `agt2.discovery.agents()`.

### [`test_list_computations`](test_infra_discovery.py#L329)

Creates `discovery` with `Discovery('test', 'addr_test')`, calls `discovery.register_agent('a1', 'addr1')`, calls `discovery.register_computation('c1', 'a1')`, and calls `discovery.register_computation('c2', 'a1')`.

Checks that `set(discovery.computations())` equals `{'c1', 'c2'}`.

### [`test_list_computations_filter`](test_infra_discovery.py#L338)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`.

Checks that `agt1.discovery.computations()` evaluates to false and `set(agt1.discovery.computations(include_technical=True))` equals `{'_directory', '_discovery_agt1'}`.

### [`test_computation_agent`](test_infra_discovery.py#L347)

Creates `discovery` with `Discovery('test', 'addr_test')`, calls `discovery.register_agent('a1', 'addr1')`, calls `discovery.register_computation('c1', 'a1')`, and calls `discovery.register_computation('c2', 'a1')`.

Checks that `discovery.computation_agent('c1')` equals `'a1'`, `discovery.computation_agent('c2')` equals `'a1'`, and `discovery.computation_agent('c3')` raises `UnknownComputation`.

### [`test_agent_computations`](test_infra_discovery.py#L360)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`.
Checks that `agt1.discovery.agent_computations(agt1.name)` evaluates to false and `set(agt1.discovery.agent_computations(agt1.name, include_technical=True))` equals `{'_discovery_agt1'}`.

Calls `agt1.discovery.register_agent(agt1.name, 'addr1')`, calls `agt1.discovery.register_computation('c1', agt1.name)`, and calls `agt1.discovery.register_computation('c2', agt1.name)`.
Checks that `set(agt1.discovery.agent_computations(agt1.name))` equals `{'c1', 'c2'}` and `set(agt1.discovery.agent_computations(agt1.name, include_technical=True))` equals `{'_discovery_agt1', 'c1', 'c2'}`.

### [`test_register_computation`](test_infra_discovery.py#L378)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`.
Checks that `agt1.discovery.register_computation('c1', 'agt_test')` raises `UnknownAgent`.

Calls `wait_run()`, calls `agt1.discovery.register_computation('c1', 'agt_test')`, and calls `wait_run()`.
The test checks the following.

- `agt1.discovery.computation_agent('c1')` equals `'agt_test'`.
- `agt2.discovery.computation_agent('c1')` raises `UnknownComputation`.
- `agt_dir.discovery.agent_address('agt_test')` equals `'address'`.
- `agt_dir.discovery.computation_agent('c1')` equals `'agt_test'`.

### [`test_register_own_computation`](test_infra_discovery.py#L400)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`, calls `agt1.discovery.register_computation('c1')`, and calls `wait_run()`.

Checks that `agt1.discovery.computation_agent('c1')` equals `agt1.name` and `agt_dir.discovery.computation_agent('c1')` equals `agt1.name`.

### [`test_register_computation_with_agent_address`](test_infra_discovery.py#L410)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`, calls `agt1.discovery.register_computation('c1', 'agt_test', 'addr_test')`, and calls `wait_run()`.

Checks that `agt1.discovery.agent_address('agt_test')` equals `'addr_test'` and `agt_dir.discovery.agent_address('agt_test')` equals `'addr_test'`.

### [`test_unregister_computation`](test_infra_discovery.py#L420)

Calls `agt1.discovery.register_computation('c1', 'agt_test', 'addr_test')`, calls `wait_run()`, calls `agt1.discovery.unregister_computation('c1')`, and calls `wait_run()`.

Checks that `agt_dir.discovery.computation_agent('c1')` raises `UnknownComputation` and `agt1.discovery.computation_agent('c1')` raises `UnknownComputation`.

### [`test_unregister_computation_with_agent`](test_infra_discovery.py#L435)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`, calls `agt1.discovery.register_computation('c1', 'agt_test', 'addr_test')`, and calls `wait_run()`.
Checks that `agt1.discovery.unregister_computation('c1', 'agt_test2')` raises `ValueError`.

Calls `agt1.discovery.unregister_computation('c2', 'agt_test')`, calls `agt1.discovery.unregister_computation('c1', 'agt_test')`, and calls `wait_run()`.
Checks that `agt_dir.discovery.computation_agent('c1')` raises `UnknownComputation` and `agt1.discovery.computation_agent('c1')` raises `UnknownComputation`.

### [`test_subscribe_computation_no_cb`](test_infra_discovery.py#L458)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`, calls `agt1.discovery.register_computation('c1', 'agt1')`, calls `agt2.discovery.subscribe_computation('c1')`, and calls `wait_run()`.

Checks that `agt2.discovery.computation_agent('c1')` equals `'agt1'`.

### [`test_subscribe_computation_one_cb`](test_infra_discovery.py#L468)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`, calls `agt1.discovery.register_computation('c1')`, captures `agt2.discovery.subscribe_computation('c1', MagicMock())` in `cb`, and calls `wait_run()`.

Checks that `cb` is called exactly once with `'computation_added', 'c1', agt1.name` and `agt2.discovery.computation_agent('c1')` equals `'agt1'`.

### [`test_unsubscribe_computation_cb`](test_infra_discovery.py#L480)

Calls `agt1.discovery.register_computation('c1')`, captures `agt2.discovery.subscribe_computation('c1', MagicMock())` in `cb`, calls `wait_run()`, and calls `agt2.discovery.unsubscribe_computation('c1', cb)`.
Checks that `cb` receives no calls.

Calls `agt1.discovery.register_computation('c1', 'agt_new', 'addr_new')`.
Checks that `agt2.discovery.computation_agent('c1')` equals `agt1.name`.

### [`test_unsubscribe_computation_no_cb`](test_infra_discovery.py#L494)

Calls `agt1.discovery.register_computation('c1')`, captures `agt2.discovery.subscribe_computation('c1', MagicMock())` in `cb`, calls `wait_run()`, and calls `agt2.discovery.unsubscribe_computation('c1', cb)`.
Checks that `cb` receives no calls.

Calls `agt1.discovery.register_computation('c1', 'agt_new', 'addr_new')`.
Checks that `agt2.discovery.computation_agent('c1')` equals `agt1.name`.

### [`test_register_replica_for_unknown_replication_should_raise`](test_infra_discovery.py#L508)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`.

Checks that `agt1.discovery.register_replica('c1', agt1.name)` raises `UnknownComputation`.

### [`test_register_replica_local`](test_infra_discovery.py#L516)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`, calls `agt1.discovery.register_computation('c1')`, calls `agt1.discovery.register_replica('c1', agt1.name)`, and calls `wait_run()`.

Checks that `agt1.discovery.replica_agents('c1')` equals `{agt1.name}`.

### [`test_replica_should_be_visible_for_subscribed_agents`](test_infra_discovery.py#L527)

Calls `agt1.discovery.register_replica('c1', agt1.name)`, calls `agt2.discovery.subscribe_computation('c1')`, calls `agt2.discovery.subscribe_replica('c1')`, and calls `wait_run()`.

Checks that `agt2.discovery.computation_agent('c1')` equals `agt1.name` and `agt2.discovery.replica_agents('c1')` equals `{agt1.name}`.

### [`test_replica_is_not_visible_for_not_subscribed_agents`](test_infra_discovery.py#L543)

Sets `(agt_dir, agt1, agt2)` from `directory_discovery`, calls `agt1.discovery.register_computation('c1')`, calls `agt1.discovery.register_replica('c1', agt1.name)`, and calls `wait_run()`.
Checks that `agt2.discovery.replica_agents('c1')` raises `UnknownComputation`.

Calls `agt2.discovery.subscribe_computation('c1')` and calls `wait_run()`.
Checks that `agt2.discovery.replica_agents('c1')` equals an empty set.

### [`test_replica_removal_must_be_sent`](test_infra_discovery.py#L563)

Calls `agt1.discovery.register_replica('c1', agt1.name)`, calls `agt2.discovery.subscribe_computation('c1')`, calls `agt2.discovery.subscribe_replica('c1')`, and calls `wait_run()`.
Checks that `agt2.discovery.replica_agents('c1')` equals `{agt1.name}`.

Calls `agt1.discovery.unregister_replica('c1', agt1.name)` and calls `wait_run()`.
Checks that `agt2.discovery.replica_agents('c1')` equals an empty set.

### [`test_replica_removal_callback`](test_infra_discovery.py#L580)

Calls `agt2.discovery.subscribe_replica('c1', rep_cb)`, calls `wait_run()`, calls `agt1.discovery.register_replica('c1', agt1.name)`, and calls `wait_run()`.
Checks that `rep_cb` is called exactly once with `'replica_added', 'c1', agt1.name`.

Calls `agt1.discovery.unregister_replica('c1', agt1.name)` and calls `wait_run()`.
Checks that `rep_cb` is called exactly once with `'replica_removed', 'c1', agt1.name`.

### [`test_replica_unsubscribe`](test_infra_discovery.py#L605)

Calls `agt1.discovery.register_replica('c1', agt1.name)`, calls `agt2.discovery.subscribe_computation('c1')`, calls `agt2.discovery.subscribe_replica('c1')`, and calls `wait_run()`.
Checks that `agt2.discovery.replica_agents('c1')` equals `{agt1.name}`.

Calls `agt2.discovery.unsubscribe_replica('c1')`, calls `agt1.discovery.unregister_replica('c1', agt1.name)`, and calls `wait_run()`.
Checks that `agt2.discovery.replica_agents('c1')` equals an empty set.
