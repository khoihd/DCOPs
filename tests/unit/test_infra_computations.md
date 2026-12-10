# Runtime computations

Checks message handling, lifecycle, value selection, and periodic actions at the computation layer. [test_infra_computations.py](test_infra_computations.py)

Run with `uv run python -m pytest tests/unit/test_infra_computations.py`.

## Tests

### [`test_message`](test_infra_computations.py#L53)

Creates `msg` with `Message('msg_type', 'foo')`.

Checks that the type of `msg` equals `'msg_type'` and `msg.content` equals `'foo'`.

### [`test_message_serialization`](test_infra_computations.py#L59)

Creates `msg` with `Message('msg_type')`, converts `msg` to its simple representation in `r`, and reconstructs `obtained` from `r`.

Checks that `msg` equals `obtained`.

### [`test_message_factory`](test_infra_computations.py#L66)

Captures `message_type('my_msg', ['foo', 'bar'])` in `MyMessage` and creates `msg` with `MyMessage(42, 21)`.

The test checks the following.

- The type of `msg` equals `'my_msg'`.
- `msg.foo` equals `42`.
- `msg.bar` equals `21`.
- `MyMessage(1, 2, 3)` raises `ValueError`.

### [`test_message_factory_kwargs`](test_infra_computations.py#L77)

Captures `message_type('my_msg', ['foo', 'bar'])` in `MyMessage` and creates `msg` with `MyMessage(bar=42, foo=21)`.

The test checks the following.

- The type of `msg` equals `'my_msg'`.
- `msg.foo` equals `21`.
- `msg.bar` equals `42`.
- `msg = MyMessage(bar=42, pouet=21)` raises `ValueError`.

### [`test_message_factory_serialization`](test_infra_computations.py#L88)

Captures `message_type('my_msg', ['foo', 'bar'])` in `MyMessage`, creates `msg` with `MyMessage(42, 21)`, converts `msg` to its simple representation in `r`, and reconstructs `obtained` from `r`.

Checks that `msg` equals `obtained`.

### [`test_setting_message_sender_on_computation`](test_infra_computations.py#L97)

Creates `c` with `MessagePassingComputation('c')`, creates `msg` with `Message('type')`, and calls `c.post_msg('target', msg)`.

Checks that the most recent call to `c.message_sender` uses `'c', 'target', msg, None, None`.

### [`test_setting_message_sender_only_works_once`](test_infra_computations.py#L108)

Creates `c` with `MessagePassingComputation('c')`.

Checks that `c.message_sender = MagicMock()` raises `AttributeError`.

### [`test_periodic_action_on_computation`](test_infra_computations.py#L116)

Calls `a.start()`, calls `a.run()`, calls `sleep(0.25)`, and calls `a.stop()`.

Checks that the call count of `c.mock` equals `2`.

### [`test_remove_periodic_action_on_computation`](test_infra_computations.py#L141)

Calls `a.add_computation(c)`, calls `a.start()`, calls `a.run()`, and calls `sleep(0.25)`.
Checks that the call count of `c.mock` equals `2`.

Calls `c.test_remove()` and calls `sleep(0.5)`.
Checks that `c.mock` receives no calls.

### [`test_oneshot_delayed_action_on_computation`](test_infra_computations.py#L176)

Calls `a.add_computation(c)`, calls `a.start()`, calls `a.run()`, and calls `sleep(0.25)`.
Checks that the call count of `c.mock` equals `1`.

Calls `sleep(0.2)`.
Checks that `c.mock` receives no calls.

### [`test_several_periodic_action_on_computation`](test_infra_computations.py#L210)

Calls `a.start()`, calls `a.run()`, calls `sleep(0.25)`, and calls `a.stop()`.

Checks that `1` is at most `c.mock1.call_count` and the call count of `c.mock1` is at most `2` and the call count of `c.mock2` equals `1`.

### [`test_periodic_action_not_called_when_paused`](test_infra_computations.py#L241)

Calls `a.add_computation(c)`, calls `a.start()`, calls `a.run()`, and calls `sleep(0.25)`.
Checks that `1` is at most `c.mock.call_count` and the call count of `c.mock` is at most `2`.

Calls `a.pause_computations('test')` and calls `sleep(0.25)`.
Checks that the call count of `c.mock` equals `0`.

### [`test_register_handler_decorator`](test_infra_computations.py#L271)

Creates `c` with `TestComputation()`.

Checks that `c._decorated_handlers` contains `'test_type'`.

### [`test_handler_decorator`](test_infra_computations.py#L286)

Creates `c` with `TestComputation()`, calls `c.start()`, creates `msg` with `Message('test_type')`, and calls `c.on_message('foo', msg, 0)`.

Checks that `c.mock` is called exactly once with `'foo', msg, 0`.

### [`test_handler_decorator_not_called_before_start`](test_infra_computations.py#L306)

Creates `c` with `TestComputation()`, creates `msg` with `Message('test_type')`, and calls `c.on_message('foo', msg, 0)`.

Checks that `c.mock` receives no calls.

### [`test_memory_footprint`](test_infra_computations.py#L325)

- Captures `load_algorithm_module('amaxsum')` in `maxsum_module`.
- Creates `v1` with `Variable('v1', [1, 2])`.
- Creates `comp_def` with `ComputationDef(FGVariableComputationNode(v1, []), AlgorithmDef.build_with_default_param('amaxsum'))`.
- Creates `comp` with `maxsum_module.MaxSumVariableComputation(comp_def=comp_def)`.

Checks that `comp.footprint()` equals `0`.

### [`test_memory_footprint_from_import_module`](test_infra_computations.py#L343)

- Captures `import_module('pydcop.algorithms.amaxsum')` in `maxsum_module`.
- Creates `v1` with `Variable('v1', [1, 2])`.
- Creates `comp_def` with `ComputationDef(FGVariableComputationNode(v1, []), AlgorithmDef.build_with_default_param('amaxsum'))`.
- Creates `comp` with `maxsum_module.MaxSumVariableComputation(comp_def=comp_def)`.

Checks that `comp.footprint()` equals `0`.

### [`test_memory_footprint_from_classic_import`](test_infra_computations.py#L361)

- Creates `v1` with `Variable('v1', [1, 2])`.
- Creates `comp_def` with `ComputationDef(FGVariableComputationNode(v1, []), AlgorithmDef.build_with_default_param('amaxsum'))`.
- Creates `comp` with `maxsum_module.MaxSumVariableComputation(comp_def=comp_def)`.

Checks that `comp.footprint()` equals `0`.

### [`test_fallback_memory_footprint`](test_infra_computations.py#L379)

Creates `v1` with `Variable('v1', [1, 2])`, creates `comp_def` with `ComputationDef(VariableComputationNode(v1, []), AlgorithmDef('no_footprint', {}))`, and creates `comp` with `NoFootprintComputation(v1, comp_def)`.

Checks that `comp.footprint()` equals `1`.

### [`test_fix_delayed_message_on_start`](test_infra_computations.py#L393)

Calls `a2.add_computation(c2)`, calls `a1.discovery.register_computation('c2', 'a2', a2.address)`, calls `a2.discovery.register_computation('c1', 'a1', a1.address)`, and calls `sleep(0.5)`.

Checks that `c2.received` evaluates to true.
