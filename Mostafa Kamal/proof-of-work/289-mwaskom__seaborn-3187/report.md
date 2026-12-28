<h1 align="center">Task 289 · <code>mwaskom__seaborn-3187</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Opus%204.8-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 2/2 target tests and 248/248 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `mwaskom/seaborn` @ `22cdfb0c93` |
| **Project version** | 0.12 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-28 |
| **Effort shown** | Auto |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-28T13:19:20Z
FINISH   2026-12-28T13:31:26Z
ELAPSED  12m 6s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **2/2** |
| Regression tests (PASS → PASS) | **248/248** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 2 passed, 0 failed</summary>

- ✅ `tests/_core/test_plot.py::TestLegend::test_legend_has_no_offset`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_legend_has_no_offset`

</details>

<details><summary><b>Regression tests</b> — 248 passed, 0 failed</summary>

- ✅ `tests/_core/test_plot.py::TestInit::test_empty`
- ✅ `tests/_core/test_plot.py::TestInit::test_data_only`
- ✅ `tests/_core/test_plot.py::TestInit::test_df_and_named_variables`
- ✅ `tests/_core/test_plot.py::TestInit::test_df_and_mixed_variables`
- ✅ `tests/_core/test_plot.py::TestInit::test_vector_variables_only`
- ✅ `tests/_core/test_plot.py::TestInit::test_vector_variables_no_index`
- ✅ `tests/_core/test_plot.py::TestInit::test_data_only_named`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_and_named_data`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_and_named_xy[x]`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_and_named_xy[y]`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_data_x_y`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_x_y`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_data_x`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_x`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_too_many`
- ✅ `tests/_core/test_plot.py::TestInit::test_unknown_keywords`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_without_data`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_with_new_variable_by_name`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_with_new_variable_by_vector`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_with_late_data_definition`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_with_new_data_definition`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_drop_variable`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_stat_nondefault`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_orient[x-x]`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_orient[y-y]`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_orient[v-x]`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_orient[h-y]`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_variable_list`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_type_checks`
- ✅ `tests/_core/test_plot.py::TestScaling::test_inference`
- ✅ `tests/_core/test_plot.py::TestScaling::test_inference_from_layer_data`
- ✅ `tests/_core/test_plot.py::TestScaling::test_inference_joins`
- ✅ `tests/_core/test_plot.py::TestScaling::test_inferred_categorical_converter`
- ✅ `tests/_core/test_plot.py::TestScaling::test_explicit_categorical_converter`
- ✅ `tests/_core/test_plot.py::TestScaling::test_faceted_log_scale`
- ✅ `tests/_core/test_plot.py::TestScaling::test_paired_single_log_scale`
- ✅ `tests/_core/test_plot.py::TestScaling::test_mark_data_log_transform_is_inverted`
- ✅ `tests/_core/test_plot.py::TestScaling::test_mark_data_log_transfrom_with_stat`
- ✅ `tests/_core/test_plot.py::TestScaling::test_mark_data_from_categorical`
- ✅ `tests/_core/test_plot.py::TestScaling::test_mark_data_from_datetime`
- ✅ `tests/_core/test_plot.py::TestScaling::test_computed_var_ticks`
- ✅ `tests/_core/test_plot.py::TestScaling::test_computed_var_transform`
- ✅ `tests/_core/test_plot.py::TestScaling::test_explicit_range_with_axis_scaling`
- ✅ `tests/_core/test_plot.py::TestScaling::test_derived_range_with_axis_scaling`
- ✅ `tests/_core/test_plot.py::TestScaling::test_facet_categories`
- ✅ `tests/_core/test_plot.py::TestScaling::test_facet_categories_unshared`
- ✅ `tests/_core/test_plot.py::TestScaling::test_facet_categories_single_dim_shared`
- ✅ `tests/_core/test_plot.py::TestScaling::test_pair_categories`
- ✅ `tests/_core/test_plot.py::TestScaling::test_pair_categories_shared`
- ✅ `tests/_core/test_plot.py::TestScaling::test_identity_mapping_linewidth`
- ✅ `tests/_core/test_plot.py::TestScaling::test_pair_single_coordinate_stat_orient`
- ✅ `tests/_core/test_plot.py::TestScaling::test_inferred_nominal_passed_to_stat`
- ✅ `tests/_core/test_plot.py::TestScaling::test_identity_mapping_color_tuples`
- ✅ `tests/_core/test_plot.py::TestScaling::test_nominal_x_axis_tweaks`
- ✅ `tests/_core/test_plot.py::TestScaling::test_nominal_y_axis_tweaks`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_matplotlib_object_creation`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_empty`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_no_orient_variance`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_single_split_single_layer`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_single_split_multi_layer`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_one_grouping_variable[color]`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_one_grouping_variable[group]`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_two_grouping_variables`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_specified_width`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_facets_no_subgroups`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_facets_one_subgroup`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_layer_specific_facet_disabling`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_paired_variables`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_paired_one_dimension`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_paired_variables_one_subset`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_paired_and_faceted`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_theme_default`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_theme_params`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_theme_error`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_stat`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_move`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_stat_and_move`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_stat_log_scale`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_move_log_scale`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_multi_move`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_multi_move_with_pairing`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_move_with_range`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_methods_clone`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_default_is_no_pyplot`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_with_pyplot`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_show`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_png_repr`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_save`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_layout_size`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_axes`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_figure[True]`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_figure[False]`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_subfigure[True]`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_subfigure[False]`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_type_check`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_axes_with_subplots_error`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_disables_layout_algo`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_axis_labels_from_constructor`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_axis_labels_from_layer`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_axis_labels_are_first_name`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_limits`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_labels_axis`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_labels_legend`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_labels_facets`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_title_single`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_title_facet_function`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d[row]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_as_vector[row]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[row-reverse]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[col-reverse]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d[col]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_as_vector[col]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[col-subset]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[row-subset]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_2d_with_order[subset]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[col-expand]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[row-expand]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_2d_with_order[expand]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_2d_with_order[reverse]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_2d`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_layout_algo[tight]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_layout_algo[constrained]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_axis_sharing`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_unshared_spacing`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_col_wrapping`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_row_wrapping`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_all_numeric[list]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_all_numeric[Index]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_single_variable_key_raises`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_single_dimension[x]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_single_dimension[y]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_non_cross`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_list_of_vectors`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_with_no_variables`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_with_facets`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_error_on_facet_overlap[variables0]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_error_on_facet_overlap[variables1]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_error_on_wrap_overlap[variables0]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_error_on_wrap_overlap[variables1]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_axis_sharing`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_axis_sharing_with_facets`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_x_wrapping`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_y_wrapping`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_non_cross_wrapping`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_cross_mismatched_lengths`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_orient_inference`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_computed_coordinate_orient_inference`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_two_variables_single_order_error`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_limits`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_labels`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_single_subplot`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_column[facet_kws0-pair_kws0]`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_column[facet_kws1-pair_kws1]`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_row[facet_kws0-pair_kws0]`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_row[facet_kws1-pair_kws1]`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_column_wrapped`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_row_wrapped`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_column_wrapped_non_cross`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_2d`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_2d_unshared`
- ✅ `tests/_core/test_plot.py::TestLegend::test_single_layer_single_variable`
- ✅ `tests/_core/test_plot.py::TestLegend::test_single_layer_common_variable`
- ✅ `tests/_core/test_plot.py::TestLegend::test_single_layer_common_unnamed_variable`
- ✅ `tests/_core/test_plot.py::TestLegend::test_single_layer_multi_variable`
- ✅ `tests/_core/test_plot.py::TestLegend::test_multi_layer_single_variable`
- ✅ `tests/_core/test_plot.py::TestLegend::test_multi_layer_multi_variable`
- ✅ `tests/_core/test_plot.py::TestLegend::test_multi_layer_different_artists`
- ✅ `tests/_core/test_plot.py::TestLegend::test_three_layers`
- ✅ `tests/_core/test_plot.py::TestLegend::test_identity_scale_ignored`
- ✅ `tests/_core/test_plot.py::TestLegend::test_suppression_in_add_method`
- ✅ `tests/_core/test_plot.py::TestLegend::test_anonymous_title`
- ✅ `tests/_core/test_plot.py::TestLegend::test_legendless_mark`
- ✅ `tests/_core/test_plot.py::TestDefaultObject::test_default_repr`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_wide_df_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_wide_df_with_nonnumeric_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_wide_array_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_flat_array_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_flat_list_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_flat_series_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_wide_list_of_series_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_wide_list_of_arrays_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_wide_list_of_list_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_wide_dict_of_series_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_wide_dict_of_arrays_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_wide_dict_of_lists_variables`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_simple`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_complex`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_vectors[series]`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_vectors[numpy]`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_vectors[list]`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_wide`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_hues`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_sizes`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_styles`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_stringy_numerics`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_legend`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_unshared_axis_labels`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_relplot_data`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_facet_variable_collision`
- ✅ `tests/test_relational.py::TestRelationalPlotter::test_ax_kwarg_removal`
- ✅ `tests/test_relational.py::TestLinePlotter::test_color`
- ✅ `tests/test_relational.py::TestLinePlotter::test_legend_data`
- ✅ `tests/test_relational.py::TestLinePlotter::test_plot`
- ✅ `tests/test_relational.py::TestLinePlotter::test_non_aggregated_data`
- ✅ `tests/test_relational.py::TestLinePlotter::test_orient`
- ✅ `tests/test_relational.py::TestLinePlotter::test_log_scale`
- ✅ `tests/test_relational.py::TestLinePlotter::test_axis_labels`
- ✅ `tests/test_relational.py::TestLinePlotter::test_matplotlib_kwargs`
- ✅ `tests/test_relational.py::TestLinePlotter::test_nonmapped_dashes`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_axes`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics0]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics1]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics2]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics3]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics4]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics5]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics6]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics7]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics8]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics9]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics10]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_vs_relplot[long_semantics11]`
- ✅ `tests/test_relational.py::TestLinePlotter::test_lineplot_smoke`
- ✅ `tests/test_relational.py::TestLinePlotter::test_ci_deprecation`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_color`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_legend_data`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_plot`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_axis_labels`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_axes`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_literal_attribute_vectors`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_supplied_color_array`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_hue_order`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_linewidths`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_size_norm_extrapolation`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_datetime_scale`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics0]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics1]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics2]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics3]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics4]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics5]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics6]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics7]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics8]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics9]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics10]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_vs_relplot[long_semantics11]`
- ✅ `tests/test_relational.py::TestScatterPlotter::test_scatterplot_smoke`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `seaborn/_core/scales.py` | +8 | −1 |
| `seaborn/utils.py` | +3 | −0 |
| `tests/_core/test_legend_offset_regression.py` | +30 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Legend labels for numeric semantics covering large ranges were produced with matplotlib's ScalarFormatter defaults, so the formatter factored out a multiplicative offset (e.g. 1e6) that an axis would show separately but a legend cannot. Legend entries such as 2.7/4.0/6.3 therefore described values of order 1e6 incorrectly. This affected both the objects interface (seaborn/_core/scales.py legend population) and classic relational plots via utils.locator_to_legend_entries.

**Solution**

seaborn/_core/scales.py: in ContinuousBase._setup, when populating new._legend, a copy of a ScalarFormatter is made with set_useOffset(False) and set_scientific(False) before formatting legend tick labels, so the legend shows full values without mutating the axis formatter. seaborn/utils.py: locator_to_legend_entries now disables offset and scientific notation on the ScalarFormatter it builds for brief numeric legends. Added tests/_core/test_legend_offset_regression.py with two regression tests asserting legend label values equal the underlying numeric levels for a ~1e6 range in both code paths.

**Tests it ran (inside the official container)**

Baseline before edits: python3 /home/punisher/swe/pb/qwen_workflow.py test 289 "tests/_core/test_scales.py tests/test_utils.py" -> 124 passed, 4 skipped, 1 xfailed. After fix: same labels plus tests/_core/test_plot.py -> 297 passed, 4 skipped, 6 xfailed. New regression + relational: python3 ... test 289 "tests/_core/test_legend_offset_regression.py tests/test_relational.py" -> 78 passed.

**Notes**

Working tree was clean before starting. No upstream repository, web, or git history was consulted. The final verification note flagged that a tracked source file changed during the check window; the run itself passed all 78 tests and the full core run (297 passed) used the same source state.


## Screenshots

**289.png**

![289.png](289.png)

**289.1.png**

![289.1.png](289.1.png)

**289.2.png**

![289.2.png](289.2.png)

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
diff --git a/seaborn/_core/scales.py b/seaborn/_core/scales.py
index 55874bf..4e37e00 100644
--- a/seaborn/_core/scales.py
+++ b/seaborn/_core/scales.py
@@ -378,7 +378,14 @@ class ContinuousBase(Scale):
             axis.set_view_interval(vmin, vmax)
             locs = axis.major.locator()
             locs = locs[(vmin <= locs) & (locs <= vmax)]
-            labels = axis.major.formatter.format_ticks(locs)
+            # Offset/scientific notation would be shown on an axis, but a legend
+            # has no place to display the offset, so the labels would be wrong.
+            formatter = axis.major.formatter
+            if isinstance(formatter, ScalarFormatter):
+                formatter = copy(formatter)
+                formatter.set_useOffset(False)
+                formatter.set_scientific(False)
+            labels = formatter.format_ticks(locs)
             new._legend = list(locs), list(labels)
 
         return new
diff --git a/seaborn/utils.py b/seaborn/utils.py
index 2407853..815e483 100644
--- a/seaborn/utils.py
+++ b/seaborn/utils.py
@@ -699,6 +699,9 @@ def locator_to_legend_entries(locator, limits, dtype):
         formatter = mpl.ticker.LogFormatter()
     else:
         formatter = mpl.ticker.ScalarFormatter()
+        # Avoid an offset / scientific notation, which a legend cannot display
+        formatter.set_useOffset(False)
+        formatter.set_scientific(False)
     formatter.axis = dummy_axis()
 
     # TODO: The following two lines should be replaced
diff --git a/tests/_core/test_legend_offset_regression.py b/tests/_core/test_legend_offset_regression.py
new file mode 100644
index 0000000..76fc73b
--- /dev/null
+++ b/tests/_core/test_legend_offset_regression.py
@@ -0,0 +1,30 @@
+"""Regression tests for legend labels of large numeric ranges."""
+
+import matplotlib as mpl
+import pandas as pd
+
+from seaborn._core.scales import Continuous
+from seaborn._core.properties import IntervalProperty
+from seaborn import utils
+
+
+def test_scale_legend_labels_include_full_values():
+
+    x = pd.Series([2.7e6, 4.0e6, 6.3e6], name="x", dtype=float)
+    s = Continuous()._setup(x, IntervalProperty())
+
+    locs, labels = s._legend
+    assert len(labels) == len(locs)
+    for loc, label in zip(locs, labels):
+        assert float(label.replace(",", "")) == float(loc)
+
+
+def test_locator_to_legend_entries_large_range():
+
+    locator = mpl.ticker.MaxNLocator(nbins=3)
+    limits = (2.7e6, 6.3e6)
+    levels, str_levels = utils.locator_to_legend_entries(locator, limits, float)
+
+    assert levels
+    for level, str_level in zip(levels, str_levels):
+        assert float(str_level) == float(level)
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Wrong legend values of large ranges
As of 0.12.1, legends describing large numbers that were created using `ScalarFormatter` with an offset are formatted without their multiplicative offset value. An example:
```python
import seaborn as sns
import seaborn.objects as so

penguins = sns.load_dataset("Penguins")
penguins["body_mass_mg"] = penguins["body_mass_g"]*1000
(
    so.Plot(
        penguins, x="bill_length_mm", y="bill_depth_mm",
        color="species", pointsize="body_mass_mg",
    )
    .add(so.Dot())
)
```
The code creates the following plot:
![image](https://user-images.githubusercontent.com/13831112/205512305-778966db-f8d8-43f3-a2c0-5e5ce95bae39.png)
which is wrong because `body_mass_mg` is in the order of 1E6. The issue also reproduces if you create the mentioned plot using `scatterplot`.
 
I believe the issue stems from not using the offset value of the `ScalarFormatter` used to generate the tick labels:
https://github.com/mwaskom/seaborn/blob/ba786bc14eb255f6b4fb7619c8210c5a8016a26f/seaborn/_core/scales.py#L377-L382
Examining the code of `ScalarFormatter` suggests the issue also depends on the following rcParam settings:
`mpl.rcParams['axes.formatter.useoffset']`
`mpl.rcParams['axes.formatter.offset_threshold']`
However, I did not test it. 

The offset value can be safely retrieved from all formatters and based on that it can be used to create the legend title and/or labels.
```

</details>

## Machine-recorded proof (from the editor's chat log)

- **Model that actually answered:** `opus-4.8`
- **Upstream-lookup indicators found:** 0
- Full tool/command list: [agent-trace.md](agent-trace.md)

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [x] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
