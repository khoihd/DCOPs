# Simple object representation

Checks how Python objects become serializable representations and how those representations are reconstructed. [test_utils_simplerepr.py](test_utils_simplerepr.py)

Run with `uv run python -m pytest tests/unit/test_utils_simplerepr.py`.

## `TestAttrHaveSameNameAsInitParams`

### [`test_simple_attr_only`](test_utils_simplerepr.py#L55)

Creates `a` with `A('foo', 'bar')` and captures `a._simple_repr()` in `r`.

Checks that the `'attr1'` entry in `r` equals `'foo'` and the `'attr2'` entry in `r` equals `'bar'`.

### [`test_simple_attr_only_with_bool`](test_utils_simplerepr.py#L62)

Creates `a` with `A(False, True)` and captures `a._simple_repr()` in `r`.

Checks that the `'attr1'` entry in `r` is exactly `False` and the `'attr2'` entry in `r` is exactly `True`.

### [`test_simple_attr_only_with_None`](test_utils_simplerepr.py#L69)

Creates `a` with `A(False, None)` and captures `a._simple_repr()` in `r`.

Checks that the `'attr1'` entry in `r` is exactly `False` and the `'attr2'` entry in `r` is `None`.

### [`test_from_repr_simple_attr_only`](test_utils_simplerepr.py#L76)

Creates `a` with `A('foo', 'bar')`, captures `a._simple_repr()` in `r`, and reconstructs `b` from `r`.

Checks that `b` is an instance of `A`, `b._attr1` equals `'foo'`, and `b._attr2` equals `'bar'`.

### [`test_list_attr`](test_utils_simplerepr.py#L85)

Creates `a` with `A('foo', [1, 2, 3])` and captures `a._simple_repr()` in `r`.

Checks that the `'attr1'` entry in `r` equals `'foo'` and the `'attr2'` entry in `r` equals `[1, 2, 3]`.

### [`test_from_repr_list_attr`](test_utils_simplerepr.py#L91)

Creates `a` with `A('foo', [1, 2, 3])`, captures `a._simple_repr()` in `r`, and reconstructs `b` from `r`.

Checks that `b._attr1` equals `a._attr1` and `b._attr2` equals `a._attr2`.

### [`test_dict_attr`](test_utils_simplerepr.py#L99)

Creates `a` with `A('foo', {'a': 1, 'b': 2})` and captures `a._simple_repr()` in `r`.

Checks that the `'attr1'` entry in `r` equals `'foo'` and the `'attr2'` entry in `r` equals `{'a': 1, 'b': 2}`.

### [`test_from_repr_dist_attr`](test_utils_simplerepr.py#L105)

Creates `a` with `A('foo', {'a': 1, 'b': 2})`, captures `a._simple_repr()` in `r`, and reconstructs `b` from `r`.

Checks that `b._attr1` equals `a._attr1` and `b._attr2` equals `a._attr2`.

### [`test_object_attr`](test_utils_simplerepr.py#L113)

Creates `a2` with `A('foo2', 'bar2')`, creates `a` with `A('foo', a2)`, and captures `a._simple_repr()` in `r`.

Checks that the `'attr1'` entry in `r` equals `'foo'`, the `'attr2'` entry in `r` equals `a2._simple_repr()`, and the `'attr1'` entry in `r['attr2']` equals `'foo2'`.

### [`test_from_repr_object_attr`](test_utils_simplerepr.py#L122)

Creates `a2` with `A('foo2', 'bar2')`, creates `a` with `A('foo', a2)`, captures `a._simple_repr()` in `r`, and reconstructs `b` from `r`.

The test checks the following.

- `b` is an instance of `A`.
- `b._attr1` equals `'foo'`.
- `b._attr2._attr1` equals `'foo2'`.
- `b._attr2._attr2` equals `'bar2'`.

### [`test_list_of_objects`](test_utils_simplerepr.py#L133)

Creates `a2` with `A('foo2', 'bar2')`, creates `a3` with `A('foo3', 'bar3')`, creates `a` with `A('foo', [a2, a3])`, and captures `a._simple_repr()` in `r`.

The test checks the following.

- The `'attr1'` entry in `r` equals `'foo'`.
- `r['attr2']` is an instance of `list`.
- `r['attr2'][0]` equals `a2._simple_repr()`.
- The `'attr1'` entry in `r['attr2'][1]` equals `'foo3'`.

### [`test_from_repr_list_of_objects`](test_utils_simplerepr.py#L143)

Creates `a3` with `A('foo3', 'bar3')`, creates `a` with `A('foo', [a2, a3])`, captures `a._simple_repr()` in `r`, and reconstructs `b` from `r`.

The test checks the following.

- `b` is an instance of `A`.
- `b._attr1` equals `'foo'`.
- `b._attr2` is an instance of `list`.
- `b._attr2[0]._attr1` equals `'foo2'`.
- `b._attr2[1]._attr2` equals `'bar3'`.

### [`test_dict_of_objects`](test_utils_simplerepr.py#L156)

Creates `a2` with `A('foo2', 'bar2')`, creates `a3` with `A('foo3', 'bar3')`, creates `a` with `A('foo', {'a': a2, 'b': a3})`, and captures `a._simple_repr()` in `r`.

The test checks the following.

- The `'attr1'` entry in `r` equals `'foo'`.
- `r['attr2']` is an instance of `dict`.
- The `'a'` entry in `r['attr2']` equals `a2._simple_repr()`.
- The `'attr1'` entry in `r['attr2']['b']` equals `'foo3'`.

### [`test_composite_list_dict`](test_utils_simplerepr.py#L166)

Creates `a2` with `A('foo2', 'bar2')`, creates `a` with `A('foo', ['a', {'k1': 1, 'k2': a2}, 3])`, and captures `a._simple_repr()` in `r`.

The test checks the following.

- The `'attr1'` entry in `r` equals `'foo'`.
- `r['attr2']` is an instance of `list`.
- `r['attr2'][1]` is an instance of `dict`.
- The `'attr2'` entry in `r['attr2'][1]['k2']` equals `'bar2'`.

### [`test_raise_when_object_does_not_use_mixin`](test_utils_simplerepr.py#L175)

Creates `o` with `NoMixin('bar')`.

Checks that `simple_repr(o)` raises `SimpleReprException`.

### [`test_raise_when_no_corresponding_attribute`](test_utils_simplerepr.py#L183)

Creates `o` with `NoCorrespondingAttr('bar')`.

Checks that `simple_repr(o)` raises `SimpleReprException`.

### [`test_mapping_for_corresponding_attribute`](test_utils_simplerepr.py#L191)

Creates `o` with `MappingAttr('bar')` and converts `o` to its simple representation in `r`.

Checks that the `'a1'` entry in `r` equals `'bar'`.

### [`test_tuple_simple_repr`](test_utils_simplerepr.py#L201)

Creates `a1` with `A('foo', ('b', 'a'))` and converts `a1` to its simple representation in `r`.
This is a smoke check. The test requires the operation to complete without raising and makes no explicit assertion about the result.

### [`test_tuple_from_repr`](test_utils_simplerepr.py#L206)

Creates `a1` with `A('foo', ('b', 'a'))`, converts `a1` to its simple representation in `r`, and reconstructs `a2` from `r`.
This is a smoke check. The test requires the operation to complete without raising and makes no explicit assertion about the result.

### [`test_namedtuple`](test_utils_simplerepr.py#L212)

Creates `n` with `Named(1, 2)` and converts `n` to its simple representation in `r`.
Checks that the `'foo'` entry in `r` equals `1` and the `'bar'` entry in `r` equals `2`.

Reconstructs `obtained` from `r`.
Checks that `obtained` equals `n`.

### [`test_namedtuple_complex`](test_utils_simplerepr.py#L224)

Creates `n` with `Named({'a': 1, 'b': 2}, [1, 2, 3, 5])` and converts `n` to its simple representation in `r`.
Checks that the `'foo'` entry in `r` equals `{'a': 1, 'b': 2}` and the `'bar'` entry in `r` equals `[1, 2, 3, 5]`.

Reconstructs `obtained` from `r`.
Checks that `obtained` equals `n`.
