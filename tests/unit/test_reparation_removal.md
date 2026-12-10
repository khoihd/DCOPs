# Repair bookkeeping for removed agents

Checks the bookkeeping needed when an agent leaves and its computations or replicas are affected. [test_reparation_removal.py](test_reparation_removal.py)

Run with `uv run python -m pytest tests/unit/test_reparation_removal.py`.

## `ReparationMessagesTests`

In the shared setup, `self.l1` comes from `Link(['c1', 'c2'])`, `self.l2` comes from `Link(['c2', 'c3'])`, `self.l3` comes from `Link(['c1', 'c4'])`, and `self.l4` comes from `Link(['c2', 'c5'])`.

### [`test_orphaned_computation`](test_reparation_removal.py#L90)

Captures `_removal_orphaned_computations(['a1'], self.discovery)` in `orphans`.
Checks that `orphans` equals `['c1']`.

Captures `_removal_orphaned_computations(['a1', 'a2'], self.discovery)` in `orphans`.
Checks that `set(orphans)` equals `{'c1', 'c2'}` as a set.

### [`test_removal_candidate_agents`](test_reparation_removal.py#L99)

Captures `_removal_candidate_agents(['a1'], self.discovery)` in `candidate_computations`.
Checks that `set(candidate_computations)` equals `{'a2', 'a5'}` as a set.

Captures `_removal_candidate_agents(['a1', 'a2'], self.discovery)` in `candidate_computations`.
Checks that `set(candidate_computations)` equals `{'a3', 'a6', 'a5'}` as a set.

### [`test_removal_candidate_computations_for_agt`](test_reparation_removal.py#L114)

Captures `_removal_orphaned_computations(['a1'], self.discovery)` in `orphaned` and captures `_removal_candidate_computations_for_agt('a2', orphaned, self.discovery)` in `candidate_comps`.
Checks that `set(candidate_comps)` equals `{'c1'}` as a set.

Captures `_removal_orphaned_computations(['a1', 'a4'], self.discovery)` in `orphaned` and captures `_removal_candidate_computations_for_agt('a2', orphaned, self.discovery)` in `candidate_comps`.
Checks that `set(candidate_comps)` equals `{'c1', 'c4'}` as a set.

Captures `_removal_candidate_computations_for_agt('a5', orphaned, self.discovery)` in `candidate_comps`.
Checks that `set(candidate_comps)` equals `{'c1', 'c4'}` as a set.

### [`test_removal_candidate_computation_info`](test_reparation_removal.py#L130)

Captures `_removal_candidate_computation_info('c1', ['a1'], self.cg, self.discovery)` in `(agts, fixed, cand)`.
The test checks the following.

- `set(agts)` equals `{'a2', 'a5'}` as a set.
- The `'c2'` entry in `fixed` equals `'a2'`.
- The `'c4'` entry in `fixed` equals `'a4'`.
- `cand` evaluates to false.

Captures `_removal_candidate_computation_info('c1', ['a1', 'a2'], self.cg, self.discovery)` in `(agts, fixed, cand)`.
The test checks the following.

- `set(agts)` equals `{'a5'}` as a set.
- The `'c4'` entry in `fixed` equals `'a4'`.
- `'c2'` is absent from `fixed`.
- `set(cand['c2'])` equals `{'a3', 'a6'}` as a set.

### [`test_removal_candidate_agt_info`](test_reparation_removal.py#L147)

Captures `_removal_candidate_agt_info('a2', ['a1'], self.cg, self.discovery)` in `infos`.
Checks that `infos` contains `'c1'`.

Sets `(agts, fixed, cand)` from `infos['c1']`.
The test checks the following.

- `set(agts)` equals `{'a2', 'a5'}` as a set.
- The `'c2'` entry in `fixed` equals `'a2'`.
- The `'c4'` entry in `fixed` equals `'a4'`.
- `cand` evaluates to false.

Captures `_removal_candidate_agt_info('a6', ['a1', 'a2'], self.cg, self.discovery)` in `infos`.
Checks that `infos` contains `'c2'`.

Sets `(agts, fixed, cand)` from `infos['c2']`.
The test checks the following.

- `set(agts)` equals `{'a3', 'a6'}` as a set.
- The `'c3'` entry in `fixed` equals `'a3'`.
- The `'c5'` entry in `fixed` equals `'a5'`.
- `set(cand['c1'])` equals `{'a5'}` as a set.
