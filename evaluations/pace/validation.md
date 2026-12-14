# File and executable checks

Python 3.12.7 on Windows. Selected output from the validation command, excluding temporary installation paths and previews. Measurements are per-file counts, separate from actual conversation or delegation cost.

```text
python -B tools/validate.py --tokens
skill-creator, metadata, local links and development mapping passed: 14
Units: o200k_base (LF normalized)
Package | discovery (name + newline + description) | entry incl. frontmatter | optional Markdown
cad-sourcing | 34 | 573 | 334
cots-engineering | 36 | 604 | 1189
design-for-manufacturing | 30 | 536 | 927
engineering-director | 35 | 592 | 1944
engineering-economics | 31 | 593 | 851
engineering-rsi | 34 | 636 | 260
engineering-validation | 26 | 538 | 752
failure-analysis | 30 | 558 | 211
first-principles | 33 | 529 | 201
industrial-design | 30 | 527 | 196
rapid-prototyping | 32 | 522 | 531
skunk-works | 65 | 1628 | 3078
systems-engineering | 25 | 521 | 225
technical-red-team | 30 | 565 | 210
Total | 471 | 8922 | 10909
test_bad_assumptions_fail_before_reporting (test_cost.CostTests.test_bad_assumptions_fail_before_reporting) ... ok
test_bad_boms_fail_before_reporting (test_cost.CostTests.test_bad_boms_fail_before_reporting) ... ok
test_exact_decimal_cap_and_integer_start_boundary (test_cost.CostTests.test_exact_decimal_cap_and_integer_start_boundary) ... ok
test_make_below_buy_but_both_over_cap (test_cost.CostTests.test_make_below_buy_but_both_over_cap) ... ok
test_missing_is_distinct_from_free (test_cost.CostTests.test_missing_is_distinct_from_free) ... ok
test_spare_scope_can_reverse_ranking (test_cost.CostTests.test_spare_scope_can_reverse_ranking) ... ok
test_spares_once_and_moq_in_pieces_before_pack_rounding (test_cost.CostTests.test_spares_once_and_moq_in_pieces_before_pack_rounding) ... ok
test_clearance_endpoints (test_decisions.DecisionChecks.test_clearance_endpoints) ... ok
test_energy_limit (test_decisions.DecisionChecks.test_energy_limit) ... ok
test_fixed_sample_no_failures (test_decisions.DecisionChecks.test_fixed_sample_no_failures) ... ok
test_forecast (test_decisions.DecisionChecks.test_forecast) ... ok
test_unincurred_prepayment (test_decisions.DecisionChecks.test_unincurred_prepayment) ... ok
test_batch_preview_backup_and_idempotence (test_install.Installation.test_batch_preview_backup_and_idempotence) ... ok
test_batch_rechecks_every_upgrade_after_backup (test_install.Installation.test_batch_rechecks_every_upgrade_after_backup) ... ok
test_batch_refuses_changed_second_package_before_backup (test_install.Installation.test_batch_refuses_changed_second_package_before_backup) ... ok
test_batch_refuses_dropping_a_pinned_file (test_install.Installation.test_batch_refuses_dropping_a_pinned_file) ... ok
test_batch_requires_fresh_external_zip (test_install.Installation.test_batch_requires_fresh_external_zip) ... ok
test_batch_verifies_archived_bytes_before_any_write (test_install.Installation.test_batch_verifies_archived_bytes_before_any_write) ... ok
test_legacy_backup_required_and_checked (test_install.Installation.test_legacy_backup_required_and_checked) ... ok
test_missing_nested_resource_prevents_install (test_install.Installation.test_missing_nested_resource_prevents_install) ... ok
test_preview_install_and_idempotence (test_install.Installation.test_preview_install_and_idempotence) ... ok
test_unexpected_drift_stops_before_writes (test_install.Installation.test_unexpected_drift_stops_before_writes) ... ok
test_unexpected_source_files_prevent_install (test_install.Installation.test_unexpected_source_files_prevent_install) ... ok
test_decimal_boundary_unordered_tasks_and_negative_savings (test_schedule.ScheduleTests.test_decimal_boundary_unordered_tasks_and_negative_savings) ... ok
test_documented_cutoff_and_ties (test_schedule.ScheduleTests.test_documented_cutoff_and_ties) ... ok
test_invalid_plan_rejected_before_reporting (test_schedule.ScheduleTests.test_invalid_plan_rejected_before_reporting) ... ok
test_invalid_task_rejected_before_reporting (test_schedule.ScheduleTests.test_invalid_task_rejected_before_reporting) ... ok
test_missing_slot_propagates_without_inventing_savings (test_schedule.ScheduleTests.test_missing_slot_propagates_without_inventing_savings) ... ok
test_rush_cannot_double_book_one_fixture (test_schedule.ScheduleTests.test_rush_cannot_double_book_one_fixture) ... ok
test_shared_operator_changes_rush_decision (test_schedule.ScheduleTests.test_shared_operator_changes_rush_decision) ... ok

Ran 30 tests in 11.863s
OK
```
