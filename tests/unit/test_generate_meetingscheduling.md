# Meeting-scheduling generator

Checks scheduling models, shared-resource conflicts, and that intentional and table-based constraints agree. [test_generate_meetingscheduling.py](test_generate_meetingscheduling.py)

Run with `uv run python -m pytest tests/unit/test_generate_meetingscheduling.py`.

## Tests

### [`test_generate_resources`](test_generate_meetingscheduling.py#L25)

Captures `generate_resources(count=3, max_value=5, slots=[1, 2, 3])` in `resources`.

The test checks the following.

- The length of `resources` equals `3`.
- For each `(id, resource)` in `resources.items()`, `id` equals `resource.id`, the length of `resource.value_free` equals `3`, and for each `value` in `resource.value_free`, `0` is at most `value` and `value` is at most `5`.

### [`test_generate_events`](test_generate_meetingscheduling.py#L36)

Captures `generate_resources(count=3, max_value=5, slots=[1, 2, 3])` in `resources` and captures `generate_events(count=20, max_value=5, max_length=2, resources=list(resources.values()), max_resources_count=3)` in `events`.

The test checks the following.

- The length of `events` equals `20`.
- For each `(id, event)` in `events.items()`, `event.id` equals `id`, `1` is at most `event.length` and `event.length` is at most `5`, `1` is at most `len(event.resources)` and the length of `event.resources` is at most `3`, the length of `set(event.resources)` equals `len(event.resources)`, and for each `(resource, value)` in `event.resources.items()`, `0` is at most `value` and `value` is at most `5`.

### [`test_generate_variables`](test_generate_meetingscheduling.py#L56)

- Captures `generate_problem_definition(slots_count=slots_count, resources_count=5, max_resource_value=10, events_count=3, max_length_event=2, max_resources_event=3)` in `(slots, events, resources)`.
- Captures `resources.popitem()` in `(_, resource)`.
- Captures `peav_variables_for_resource(resource, events, slots_count)` in `variables`.
- Sets `events_with_resource` from `[evt for evt in events.values() if resource.id in evt.resources]`.

Checks that the length of `variables` equals `len(events_with_resource)`.

### [`test_seed_makes_problem_definition_reproducible`](test_generate_meetingscheduling.py#L75)

- Captures `generate_problem_definition(slots_count=5, resources_count=4, max_resource_value=10, events_count=6, max_length_event=2, max_resources_event=3, random_generator=Random(12))` in `problem1`.
- Captures `generate_problem_definition(slots_count=5, resources_count=4, max_resource_value=10, events_count=6, max_length_event=2, max_resources_event=3, random_generator=Random(12))` in `problem2`.

Checks that `problem1` equals `problem2`.

### [`test_cli_parser_accepts_intentional`](test_generate_meetingscheduling.py#L98)

- Creates `parser` with `argparse.ArgumentParser()`.
- Captures `parser.add_subparsers()` in `subparsers`.
- Calls `init_cli_parser(subparsers)`.
- Captures `parser.parse_args(['meetings', '--slots_count', '3', '--events_count', '2', '--resources_count', '2', '--max_resources_event', '2', '--intentional'])` in `args`.

Checks that `args.intentional` evaluates to true and `args.model` equals `'peav'`.

### [`test_cli_parser_accepts_model`](test_generate_meetingscheduling.py#L122)

- Creates `parser` with `argparse.ArgumentParser()`.
- Captures `parser.add_subparsers()` in `subparsers`.
- Calls `init_cli_parser(subparsers)`.
- Captures `parser.parse_args(['meetings', '--slots_count', '3', '--events_count', '2', '--resources_count', '2', '--max_resources_event', '2', '--model', 'tsav'])` in `args`.

Checks that `args.model` equals `'tsav'`.

### [`test_cli_parser_defaults_capacity`](test_generate_meetingscheduling.py#L146)

- Creates `parser` with `argparse.ArgumentParser()`.
- Captures `parser.add_subparsers()` in `subparsers`.
- Calls `init_cli_parser(subparsers)`.
- Captures `parser.parse_args(['meetings', '--slots_count', '3', '--events_count', '2', '--resources_count', '2', '--max_resources_event', '2'])` in `args`.

Checks that `args.capacity` equals `DEFAULT_AGENT_CAPACITY`.

### [`test_generate_stdout_serializes_dcop_and_distribution_as_yaml_documents`](test_generate_meetingscheduling.py#L168)

- Creates `args` with `SimpleNamespace(slots_count=2, events_count=1, resources_count=2, max_resources_event=2, max_length_event=1, max_resource_value=5, seed=3, no_agents=False, routes_default=None, hosting_default=None, capacity=DEFAULT_AGENT_CAPACITY, model='peav', intentional=False, output=None)`.
- Calls `generate(args)`.
- Captures `list(yaml.safe_load_all(capsys.readouterr().out))` in `documents`.

The test checks the following.

- The length of `documents` equals `2`.
- The `'name'` entry in `documents[0]` equals `'MeetingSceduling'`.
- The `'capacity'` entry in `documents[0]['agents']['a_0']` equals `DEFAULT_AGENT_CAPACITY`.
- The `'dist_algo'` entry in `documents[1]['inputs']` equals `'peav'`.
- The `'dcop'` entry in `documents[1]['inputs']` equals `'NA'`.
- `documents[1]` contains `'distribution'`.

### [`test_peav_intentional_constraints_match_extensive_constraints`](test_generate_meetingscheduling.py#L197)

Captures `peav_model(slots, events, resources, penalty)` in `(_, extensive_constraints, _)` and captures `peav_model(slots, events, resources, penalty, intentional=True)` in `(_, intentional_constraints, _)`.

Checks that both models have the same relation names, every intentional relation is a function relation, and the two versions evaluate equally on every assignment to that relation’s scope.

### [`test_eav_intentional_constraints_match_extensive_constraints`](test_generate_meetingscheduling.py#L219)

Captures `eav_model(slots, events, resources, penalty)` in `(_, extensive_constraints, _)` and captures `eav_model(slots, events, resources, penalty, intentional=True)` in `(_, intentional_constraints, _)`.

Checks that both models have the same relation names, every intentional relation is a function relation, and the two versions evaluate equally on every assignment to that relation’s scope.

### [`test_eav_and_tsav_models_have_same_best_value_as_peav`](test_generate_meetingscheduling.py#L241)

- Captures `peav_model(slots, events, resources, penalty)` in `(peav_variables, peav_constraints, _)`.
- Captures `eav_model(slots, events, resources, penalty)` in `(eav_variables, eav_constraints, _)`.
- Captures `tsav_model(slots, events, resources, penalty)` in `(tsav_variables, tsav_constraints, _)`.

Checks that `_best_value(eav_variables, eav_constraints)` equals `_best_value(peav_variables, peav_constraints)` and `_best_value(tsav_variables, tsav_constraints)` equals `_best_value(peav_variables, peav_constraints)`.

### [`test_tsav_event_constraint_requires_contiguous_matching_resource_slots`](test_generate_meetingscheduling.py#L269)

- Sets `penalty` to `20`.
- Captures `tsav_model(slots, events, resources, penalty)` in `(_, constraints, _)`.
- Sets `partial` from `assignment | {'t_00_01': 1, 't_00_02': 1}`.
- Sets `non_contiguous` from `assignment | {'t_00_01': 1, 't_00_03': 1, 't_01_01': 1, 't_01_03': 1}`.

The test checks the following.

- `constraint(**assignment)` equals `0`.
- `constraint(**scheduled)` equals `18`.
- `constraint(**partial)` equals `-penalty`.
- `constraint(**non_contiguous)` equals `-penalty`.
