# Dynamic MaxSum graph-coloring scenario

Builds two states of a four-variable coloring problem. An exhaustive search checks the optimum when a relation switches scope. The tests exercise the scenario model without starting MaxSum agents. [dmaxsum_graphcoloring.py](dmaxsum_graphcoloring.py)

Run with `uv run python -m pytest tests/integration/dmaxsum_graphcoloring.py`.

## Tests

### [`test_prefer_color_cost_function`](dmaxsum_graphcoloring.py#L154)

Builds a cost function with red as the preference. Red must cost zero, and green and blue must each cost the configured non-preferred-color penalty.

### [`test_dynamic_relation_states_have_expected_scopes`](dmaxsum_graphcoloring.py#L162)

Reads the variables in each active relation in both model states. In state `r1`, the changing relation uses `v1, v2, v3`. In state `r1_2`, it uses `v1, v2, v4`. The two unchanged relations must retain their scopes.

### [`test_expected_results_are_unique_optima`](dmaxsum_graphcoloring.py#L194)

Enumerates all colorings for each relation state. The minimum cost must be zero in `r1` and one non-preferred-color penalty in `r1_2`. In each state, the expected assignment must be the only assignment attaining the minimum.

Runs for `r1-0` and `r1_2-5`.

### [`test_expected_results_satisfy_all_active_constraints`](dmaxsum_graphcoloring.py#L206)

Projects the expected coloring onto each active relation’s scope and evaluates that relation. Every relation returns zero, so the expected assignment satisfies the active constraints in both states.

Runs for `r1` and `r1_2`.

### [`test_variable_dependencies_follow_dynamic_relation_scope`](dmaxsum_graphcoloring.py#L217)

Derives the active relation names for each variable in both scenarios. When the changing relation drops `v3` and adds `v4`, the dependency map must reflect that move while retaining the other edges.

### [`test_dynamic_switch_sequence_matches_expected_results`](dmaxsum_graphcoloring.py#L247)

Alternates between `r1` and `r1_2` for five observations and recomputes the optimum by exhaustive search at each point. The resulting assignment sequence must match the expected coloring for every state in order.

## Standalone entry point

The [`run_test` function](dmaxsum_graphcoloring.py#L263) calls the exhaustive checker. It returns `0` if each relation state has exactly the expected optimum and `1` otherwise.
