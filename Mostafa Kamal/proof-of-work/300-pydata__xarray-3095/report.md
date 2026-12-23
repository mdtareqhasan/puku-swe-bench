<h1 align="center">Task 300 · <code>pydata__xarray-3095</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 253/253 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `pydata/xarray` @ `1757dffac2` |
| **Project version** | 0.12 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T17:29:46Z
FINISH   2026-12-23T17:43:04Z
ELAPSED  13m 17s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **253/253** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy[str-True]`

</details>

<details><summary><b>Regression tests</b> — 253 passed, 0 failed</summary>

- ✅ `xarray/tests/test_variable.py::TestVariable::test_properties`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_attrs`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_dict`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_1d`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_1d_fancy`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_with_mask`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_with_mask_size_zero`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_with_mask_nd_indexer`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_index_0d_int`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_index_0d_float`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_index_0d_string`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_index_0d_datetime`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_index_0d_timedelta64`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_index_0d_not_a_time`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_index_0d_object`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_0d_object_array_with_list`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_index_and_concat_datetime`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_0d_time_data`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_datetime64_conversion`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_timedelta64_conversion`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_object_conversion`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_pandas_data`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_pandas_period_index`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_1d_math`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_1d_reduce`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_array_interface`
- ✅ `xarray/tests/test_variable.py::TestVariable::test___array__`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_equals_all_dtypes`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_eq_all_dtypes`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_encoding_preserved`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_concat`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_concat_attrs`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_concat_fixed_len_str`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_concat_number_strings`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_concat_mixed_dtypes`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy[float-True]`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy[float-False]`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy[int-True]`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy[int-False]`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy[str-True]`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy[str-False]`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy_index`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy_with_data`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy_with_data_errors`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy_index_with_data`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_copy_index_with_data_errors`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_real_and_imag`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_aggregate_complex`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_pandas_cateogrical_dtype`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_pandas_datetime64_with_tz`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_multiindex`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_load`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_advanced`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_uint_1d`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_uint`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_0d_array`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_fancy`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_error`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_pad`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_rolling_window`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_data_and_values`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_numpy_same_methods`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_datetime64_conversion_scalar`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_timedelta64_conversion_scalar`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_0d_str`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_0d_datetime`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_0d_timedelta`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_equals_and_identical`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_broadcast_equals`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_no_conflicts`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_as_variable`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_repr`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_repr_lazy_data`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_detect_indexer_type`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_indexer_type`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_items`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_basic`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_getitem_with_mask_2d_input`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_isel`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_index_0d_numpy_string`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_indexing_0d_unicode`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_shift[fill_value0]`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_shift[2]`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_shift[2.0]`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_shift2d`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_roll`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_roll_consistency`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_transpose`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_transpose_0d`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_squeeze`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_get_axis_num`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_set_dims`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_set_dims_object_dtype`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_stack`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_stack_errors`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_unstack`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_unstack_errors`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_unstack_2d`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_stack_unstack_consistency`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_broadcasting_math`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_broadcasting_failures`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_inplace_math`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_reduce`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_quantile`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_quantile_dask_raises`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_rank_dask_raises`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_rank`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_big_endian_reduce`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_reduce_funcs`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_reduce_keepdims`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_reduce_keepdims_dask`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_reduce_keep_attrs`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_binary_ops_keep_attrs`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_count`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_setitem`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_setitem_fancy`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_coarsen`
- ✅ `xarray/tests/test_variable.py::TestVariable::test_coarsen_2d`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_properties`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_attrs`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_dict`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_1d`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_with_mask`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_with_mask_size_zero`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_index_0d_int`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_index_0d_float`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_index_0d_string`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_index_0d_datetime`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_index_0d_timedelta64`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_index_0d_not_a_time`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_index_0d_object`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_index_and_concat_datetime`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_0d_time_data`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_datetime64_conversion`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_timedelta64_conversion`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_object_conversion`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_pandas_data`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_pandas_period_index`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_1d_math`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_1d_reduce`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test___array__`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_encoding_preserved`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_concat`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_concat_attrs`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_concat_fixed_len_str`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_concat_number_strings`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_concat_mixed_dtypes`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy[float-True]`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy[float-False]`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy[int-True]`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy[int-False]`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy[str-True]`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy[str-False]`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy_with_data`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy_with_data_errors`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy_index_with_data`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_copy_index_with_data_errors`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_real_and_imag`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_aggregate_complex`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_pandas_cateogrical_dtype`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_pandas_datetime64_with_tz`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_multiindex`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_load`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_advanced`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_uint_1d`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_uint`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_0d_array`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_error`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_pad`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_rolling_window`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_fancy`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_1d_fancy`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_equals_all_dtypes`
- ✅ `xarray/tests/test_variable.py::TestVariableWithDask::test_getitem_with_mask_nd_indexer`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_properties`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_attrs`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_getitem_dict`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_getitem_1d`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_getitem_1d_fancy`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_getitem_with_mask`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_getitem_with_mask_size_zero`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_getitem_with_mask_nd_indexer`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_index_0d_int`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_index_0d_float`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_index_0d_string`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_index_0d_datetime`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_index_0d_timedelta64`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_index_0d_not_a_time`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_index_0d_object`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_0d_object_array_with_list`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_index_and_concat_datetime`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_0d_time_data`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_datetime64_conversion`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_timedelta64_conversion`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_object_conversion`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_pandas_data`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_pandas_period_index`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_1d_math`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_1d_reduce`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_array_interface`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test___array__`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_equals_all_dtypes`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_eq_all_dtypes`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_encoding_preserved`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_concat`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_concat_attrs`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_concat_fixed_len_str`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_concat_number_strings`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_concat_mixed_dtypes`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy[float-True]`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy[float-False]`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy[int-True]`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy[int-False]`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy[str-False]`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy_index`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy_with_data`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy_with_data_errors`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy_index_with_data`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_copy_index_with_data_errors`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_real_and_imag`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_aggregate_complex`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_pandas_cateogrical_dtype`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_pandas_datetime64_with_tz`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_multiindex`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_load`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_getitem_uint_1d`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_getitem_0d_array`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_init`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_to_index`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_multiindex_default_level_names`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_data`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_name`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_level_names`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_get_level_variable`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_concat_periods`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_concat_multiindex`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_coordinate_alias`
- ✅ `xarray/tests/test_variable.py::TestIndexVariable::test_datetime64`
- ✅ `xarray/tests/test_variable.py::TestAsCompatibleData::test_unchanged_types`
- ✅ `xarray/tests/test_variable.py::TestAsCompatibleData::test_converted_types`
- ✅ `xarray/tests/test_variable.py::TestAsCompatibleData::test_masked_array`
- ✅ `xarray/tests/test_variable.py::TestAsCompatibleData::test_datetime`
- ✅ `xarray/tests/test_variable.py::TestAsCompatibleData::test_full_like`
- ✅ `xarray/tests/test_variable.py::TestAsCompatibleData::test_full_like_dask`
- ✅ `xarray/tests/test_variable.py::TestAsCompatibleData::test_zeros_like`
- ✅ `xarray/tests/test_variable.py::TestAsCompatibleData::test_ones_like`
- ✅ `xarray/tests/test_variable.py::TestAsCompatibleData::test_unsupported_type`
- ✅ `xarray/tests/test_variable.py::test_raise_no_warning_for_nan_in_binary_ops`
- ✅ `xarray/tests/test_variable.py::TestBackendIndexing::test_NumpyIndexingAdapter`
- ✅ `xarray/tests/test_variable.py::TestBackendIndexing::test_LazilyOuterIndexedArray`
- ✅ `xarray/tests/test_variable.py::TestBackendIndexing::test_CopyOnWriteArray`
- ✅ `xarray/tests/test_variable.py::TestBackendIndexing::test_MemoryCachedArray`
- ✅ `xarray/tests/test_variable.py::TestBackendIndexing::test_DaskIndexingAdapter`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `xarray/core/indexing.py` | +12 | −0 |
| `xarray/core/variable.py` | +12 | −7 |
| `xarray/tests/test_variable.py` | +10 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Dataset.copy(deep=True), DataArray.copy(), copy.copy() and copy.deepcopy() cast IndexVariable data with unicode dtype '<U*' to object. The regression came from Variable.copy()/IndexVariable.copy(): deep copies either rebuilt the index adapter from raw numpy values (via np.array(data) which downcasts <U*) or reconstructed PandasIndexAdapter(self._data.array.copy(deep=True)) without passing the adapter's dtype, so the new adapter inferred dtype='O' from the pandas.Index's object storage.

**Solution**

xarray/core/indexing.py: added PandasIndexAdapter.copy(deep) which returns a new adapter wrapping self.array.copy(deep=True) with the original adapter dtype preserved (pandas.Index is immutable so even shallow reuse of the index is safe). xarray/core/variable.py: Variable.copy now routes PandasIndexAdapter data through its new copy() method when deep=True instead of np.array(data); IndexVariable.copy now uses self._data.copy(deep=True) instead of reconstructing PandasIndexAdapter(...) without dtype. Added one regression test xarray/tests/test_variable.py::TestIndexVariable::test_copy_retains_unicode_dtype checking copy(deep)/copy()/deepcopy() keep dtype '<U3' for a unicode IndexVariable.

**Tests it ran (inside the official container)**

Baseline before editing: test_variable.py + test_dataset.py -k 'copy or IndexVariable or index' passed (26 passed, 1 xfailed, 2 xpassed in the first run; TestIndexVariable/TestVariable classes green). After the fix: new regression test passes (2 passed); test_variable.py + test_indexing.py + test_coding_strings.py => 386 passed, 11 xfailed; dataset/dataarray copy tests and test_indexing.py => 124 passed, 2 xpassed. End-to-end repro in container: ds.copy(), ds.copy(deep=True), copy(ds), deepcopy(ds), da.z.copy(deep=True) all keep dtype <U3.

**Notes**

Pre-existing failures unrelated to this change, confirmed present without the patch via git stash: test_dask.py persist tests fail with IndexError at variable.py _dask_finalize (dask API mismatch), and TestDataset::test_expand_dims_error / test_expand_dims_kwargs_python36plus fail due to a python-version message mismatch. Two XPASS results in test_copy_coords are pre-existing (strict markers not configured). No web/upstream resources were consulted.


## Screenshots

**300.png**

![300.png](300.png)

**300.1.png**

![300.1.png](300.1.png)

**300.2.png**

![300.2.png](300.2.png)

## Files in this folder

| File | What it is |
|---|---|
| [fix.diff](fix.diff) | the exact patch the editor produced |
| [official-report.json](official-report.json) | raw SWE-bench grading output |
| [changes.zip](changes.zip) | the changed files |
| [test-output.txt](test-output.txt) | every test run the agent made, with exit codes |
| [fix-only.patch](fix-only.patch) | source-only part of the patch |

<details><summary><b>Patch produced by the editor</b></summary>

```diff
diff --git a/xarray/core/indexing.py b/xarray/core/indexing.py
index e262d9e..67cb88e 100644
--- a/xarray/core/indexing.py
+++ b/xarray/core/indexing.py
@@ -1247,6 +1247,18 @@ class PandasIndexAdapter(ExplicitlyIndexedNDArrayMixin):
     def dtype(self):
         return self._dtype
 
+    def copy(self, deep=True):
+        """Deep copy of the wrapped index as a new adapter.
+
+        Copying via numpy would cast non-numpy index dtypes (e.g. unicode)
+        to object, so copy the underlying pandas.Index instead and preserve
+        the adapter's dtype.
+        """
+        if not deep:
+            return PandasIndexAdapter(self.array, dtype=self.dtype)
+        return PandasIndexAdapter(self.array.copy(deep=True),
+                                  dtype=self.dtype)
+
     def __array__(self, dtype=None):
         if dtype is None:
             dtype = self.dtype
diff --git a/xarray/core/variable.py b/xarray/core/variable.py
index 379be8f..ab0dbca 100644
--- a/xarray/core/variable.py
+++ b/xarray/core/variable.py
@@ -804,10 +804,15 @@ class Variable(common.AbstractArray, arithmetic.SupportsArithmetic,
                 # don't share caching between copies
                 data = indexing.MemoryCachedArray(data.array)
 
-            if deep:
+            if deep and isinstance(data, PandasIndexAdapter):
+                # pandas.Index-backed variables (e.g. IndexVariable's data)
+                # are copied via their adapter to preserve non-numpy dtypes
+                # such as unicode (<U*) indices.
+                data = data.copy(deep=True)
+            elif deep:
                 if isinstance(data, dask_array_type):
                     data = data.copy()
-                elif not isinstance(data, PandasIndexAdapter):
+                else:
                     # pandas.Index is immutable
                     data = np.array(data)
         else:
@@ -1943,11 +1948,11 @@ class IndexVariable(Variable):
         """
         if data is None:
             if deep:
-                # self._data should be a `PandasIndexAdapter` instance at this
-                # point, which doesn't have a copy method, so make a deep copy
-                # of the underlying `pandas.MultiIndex` and create a new
-                # `PandasIndexAdapter` instance with it.
-                data = PandasIndexAdapter(self._data.array.copy(deep=True))
+                # self._data is a `PandasIndexAdapter` instance at this point.
+                # Copy through the adapter (which preserves the index dtype,
+                # e.g. unicode <U* indices) instead of reconstructing one from
+                # the raw values, which would cast to object.
+                data = self._data.copy(deep=True)
             else:
                 data = self._data
         else:
diff --git a/xarray/tests/test_variable.py b/xarray/tests/test_variable.py
index 73d2a40..410a1fd 100644
--- a/xarray/tests/test_variable.py
+++ b/xarray/tests/test_variable.py
@@ -1897,6 +1897,16 @@ class TestIndexVariable(VariableSubclassobjects):
         v = IndexVariable('t', t)
         assert v[0].data == t[0]
 
+    @pytest.mark.parametrize('deep', [True, False])
+    def test_copy_retains_unicode_dtype(self, deep):
+        # regression test for GH#3095: copy(deep=True) used to cast
+        # unicode (<U*) indices to object dtype
+        v = IndexVariable('x', ['foo'])
+        for w in (v.copy(deep=deep), copy(v), deepcopy(v)):
+            assert w.dtype == v.dtype
+            assert w.dtype.kind == 'U'
+            assert_identical(v, w)
+
     # These tests make use of multi-dimensional variables, which are not valid
     # IndexVariable objects:
     @pytest.mark.xfail
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
REGRESSION: copy(deep=True) casts unicode indices to object
Dataset.copy(deep=True) and DataArray.copy (deep=True/False) accidentally cast IndexVariable's with dtype='<U*' to object. Same applies to copy.copy() and copy.deepcopy().

This is a regression in xarray >= 0.12.2. xarray 0.12.1 and earlier are unaffected.

```

In [1]: ds = xarray.Dataset(
   ...:     coords={'x': ['foo'], 'y': ('x', ['bar'])},
   ...:     data_vars={'z': ('x', ['baz'])})                                                              

In [2]: ds                                                                                                                                                                                                                     
Out[2]: 
<xarray.Dataset>
Dimensions:  (x: 1)
Coordinates:
  * x        (x) <U3 'foo'
    y        (x) <U3 'bar'
Data variables:
    z        (x) <U3 'baz'

In [3]: ds.copy()                                                                                                                                                                                                              
Out[3]: 
<xarray.Dataset>
Dimensions:  (x: 1)
Coordinates:
  * x        (x) <U3 'foo'
    y        (x) <U3 'bar'
Data variables:
    z        (x) <U3 'baz'

In [4]: ds.copy(deep=True)                                                                                                                                                                                                     
Out[4]: 
<xarray.Dataset>
Dimensions:  (x: 1)
Coordinates:
  * x        (x) object 'foo'
    y        (x) <U3 'bar'
Data variables:
    z        (x) <U3 'baz'

In [5]: ds.z                                                                                                                                                                                                                   
Out[5]: 
<xarray.DataArray 'z' (x: 1)>
array(['baz'], dtype='<U3')
Coordinates:
  * x        (x) <U3 'foo'
    y        (x) <U3 'bar'

In [6]: ds.z.copy()                                                                                                                                                                                                            
Out[6]: 
<xarray.DataArray 'z' (x: 1)>
array(['baz'], dtype='<U3')
Coordinates:
  * x        (x) object 'foo'
    y        (x) <U3 'bar'

In [7]: ds.z.copy(deep=True)                                                                                                                                                                                                   
Out[7]: 
<xarray.DataArray 'z' (x: 1)>
array(['baz'], dtype='<U3')
Coordinates:
  * x        (x) object 'foo'
    y        (x) <U3 'bar'
```
```

</details>

## Machine-recorded proof (from the editor's chat log)

- **Model that actually answered:** `or-qwen4-35b-a3b`
- **Upstream-lookup indicators found:** 0
- Full tool/command list: [agent-trace.md](agent-trace.md)

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [x] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
