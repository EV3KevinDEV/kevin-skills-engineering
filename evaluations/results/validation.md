# Final structural and executable checks

Ran from the repository root with Python 3.12.7 and the installed skill-creator validator. These are format, reachability, arithmetic and installer checks. The test log below omits temporary path messages. No measure of agent performance is implied.

```text
python -B tools/validate.py --tokens
skill-creator, metadata, local links and development mapping passed: 14
Units: o200k_base (LF normalized)
Package | discovery (name + newline + description) | entry incl. frontmatter | optional Markdown
cad-sourcing | 34 | 521 | 334
cots-engineering | 38 | 529 | 376
design-for-manufacturing | 29 | 471 | 237
engineering-director | 33 | 510 | 382
engineering-economics | 31 | 534 | 851
engineering-rsi | 34 | 586 | 260
engineering-validation | 26 | 486 | 265
failure-analysis | 30 | 494 | 211
first-principles | 33 | 475 | 201
industrial-design | 30 | 470 | 196
rapid-prototyping | 32 | 465 | 178
skunk-works | 65 | 1562 | 2921
systems-engineering | 25 | 463 | 225
technical-red-team | 30 | 510 | 210
Total | 470 | 8076 | 6847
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
test_legacy_backup_required_and_checked (test_install.Installation.test_legacy_backup_required_and_checked) ... ok
test_missing_nested_resource_prevents_install (test_install.Installation.test_missing_nested_resource_prevents_install) ... ok
test_preview_install_and_idempotence (test_install.Installation.test_preview_install_and_idempotence) ... ok
test_unexpected_drift_stops_before_writes (test_install.Installation.test_unexpected_drift_stops_before_writes) ... ok
test_unexpected_source_files_prevent_install (test_install.Installation.test_unexpected_source_files_prevent_install) ... ok

----------------------------------------------------------------------
Ran 17 tests in 5.112s

OK
```
