<!-- Purpose: register numerical claims with their source and reproduction command. -->
<!-- Scope: thresholds and estimates are distinct from observed model results. -->
# Pixel Miser numbers

Generated offline with `python scripts/number_registry.py`; verify with `--check`. Raw costs sum received usage; failures retain conservative charges without fabricated usage. Saved run summaries describe the completed experiment; rerunning paid collection is not required to reproduce the analysis.

| Claim | Value | Status | Source file | Command |
| --- | ---: | --- | --- | --- |
| `experiment.toml:model.effort` | 0 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.max_output_tokens` | 4096 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.lora_rank` | 8 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.sft_epochs` | 1 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.rl_group_size` | 4 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.rl_groups_per_batch` | 8 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.rl_max_steps` | 8 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.rs_max_rounds` | 2 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.sft_learning_rate` | 0.0001 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.rl_learning_rate` | 1e-05 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:model.train_batch_size` | 32 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:prices.prefill` | 0.3 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:prices.cached_prefill` | 0.03 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:prices.sample` | 1 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:prices.train` | 1.5 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:prices.tokens_per_unit` | 1000000 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:budget.cap_usd` | 20 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:budget.margin` | 0.5 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:budget.phase0_usd` | 0.1 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:budget.phase1_usd` | 3.5 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:budget.phase2_usd` | 5 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:budget.phase3_usd` | 9.4 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:budget.phase4_usd` | 0 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:budget.resolution_usd` | 0.5 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:budget.unallocated_usd` | 1.5 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:dsl.canvas_side` | 32 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:dsl.image_side` | 256 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:dsl.foreground_colours` | 8 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:dsl.background_colours` | 1 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:dsl.max_commands` | 256 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:dsl.invalid_fraction_limit` | 0.1 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:dsl.fidelity_gate` | 0.95 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:dsl.shortness_weight` | 0.5 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:dsl.minimum_foreground_fraction` | 0.2 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.candidate_train_icons` | 2000 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.development_icons` | 48 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.test_instances` | 36 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.test_palettes_positions` | 32 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.test_families` | 32 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.deterministic_samples` | 1 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.stochastic_samples` | 4 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.deterministic_temperature` | 0 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.stochastic_temperature` | 0.8 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.saved_examples` | 10 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.gif_min` | 3 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.gif_max` | 4 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.thread_min_posts` | 3 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:data.thread_max_posts` | 4 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.seed` | 1729 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.bootstrap_resamples` | 2000 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.confidence` | 0.95 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.minimum_joint_faithful_icons` | 20 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.faithful_share_tolerance` | 0.05 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.mean_fidelity_tolerance` | 0.01 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.success_length_ratio` | 0.8 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.success_upper_ratio_ci` | 1 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.base_near_reference_ratio` | 1.2 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.base_stop_share_above` | 0.5 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.zero_variance_stop_share_above` | 0.5 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.truncation_is_stop_gate` | false | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.minimum_finish_gain` | 0.1 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:analysis.token_ratio_success` | 0.8 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:reward.token_bonus_weight` | 0.25 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:reward.command_bonus_weight` | 0.25 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:probe.cost_sample_count` | 1000 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:probe.synthetic_logprob` | 0 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:probe.synthetic_advantage` | 1 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.development_icons` | 10 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.low_side` | 256 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.preferred_high_side` | 640 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.high_image_token_cap` | 300 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.minimum_fidelity_gain` | 0.01 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.minimum_paired_wins` | 6 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.maximum_faithful_share_drop` | 0 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.maximum_parse_rate_drop` | 0 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.truncation_stop_above` | 0.2 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.documented_model_dimension_max` | 4096 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.diagnostic_sides[0]` | 640 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.diagnostic_sides[1]` | 512 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.diagnostic_sides[2]` | 4096 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `experiment.toml:resolution.diagnostic_sides[3]` | 672 | design / accounting policy | `experiment.toml` | `python scripts/number_registry.py` |
| `failure_policy.toml:max_retries` | 1 | design / accounting policy | `failure_policy.toml` | `python scripts/number_registry.py` |
| `failure_policy.toml:stop_failure_share_above` | 0.05 | design / accounting policy | `failure_policy.toml` | `python scripts/number_registry.py` |
| `failure_policy.toml:charge_full_reservation` | true | design / accounting policy | `failure_policy.toml` | `python scripts/number_registry.py` |
| `final-statistics.md:bootstrap_resamples` | 2000 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:bootstrap_seed` | 1729 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:cost.charged_usd` | 4.757150445 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:cost.reserved_usd` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:cost.raw_usd` | 3.14818043 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.n` | 100 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.mean_F` | 0.4552832031 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.faithful_share` | 0.4 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.parse_rate` | 0.49 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.finish_rate` | 0.49 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.truncation_rate` | 0.51 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.conditional_mean_F` | 0.9291493941 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.median_commands` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.point.mean_output_tokens` | 3108.85 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.mean_F.ci95[0]` | 0.3648881836 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.mean_F.ci95[1]` | 0.5475239258 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.faithful_share.ci95[0]` | 0.31 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.faithful_share.ci95[1]` | 0.5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.faithful_share.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.parse_rate.ci95[0]` | 0.4 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.parse_rate.ci95[1]` | 0.59 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.parse_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.finish_rate.ci95[0]` | 0.4 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.finish_rate.ci95[1]` | 0.59 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.finish_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.truncation_rate.ci95[0]` | 0.41 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.truncation_rate.ci95[1]` | 0.6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.truncation_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.conditional_mean_F.ci95[0]` | 0.8839266574 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.conditional_mean_F.ci95[1]` | 0.9687087658 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.conditional_mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.median_commands.ci95[0]` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.median_commands.ci95[1]` | 8 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.median_commands.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.median_L_over_ref.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.median_L_over_ref.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.median_L_over_ref.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.mean_output_tokens.ci95[0]` | 2881.94775 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.mean_output_tokens.ci95[1]` | 3316.85275 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.intervals.mean_output_tokens.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_colour_iou.bg` | 0.9416264867 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_colour_iou.black` | 0.75 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_colour_iou.white` | 0.7655279503 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_colour_iou.red` | 0.5919584053 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_colour_iou.orange` | 0.8074229692 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_colour_iou.yellow` | 0.9072867152 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_colour_iou.green` | 0.9465461734 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_colour_iou.blue` | 0.6901809826 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_colour_iou.purple` | 0.6605085625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.mean_foreground_accuracy` | 0.4222373038 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.joint_faithful_families.cactus` | 9 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.joint_faithful_families.duck` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.joint_faithful_families.fish` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.joint_faithful_families.house` | 3 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.joint_faithful_families.mushroom` | 6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.joint_faithful_families.robot` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.joint_faithful_families.spaceship` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.all.joint_faithful_families.tree` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.n` | 36 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.mean_F` | 0.51171875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.faithful_share` | 0.4722222222 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.parse_rate` | 0.5277777778 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.finish_rate` | 0.5277777778 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.truncation_rate` | 0.4722222222 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.conditional_mean_F` | 0.9695723684 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.median_commands` | 8 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.point.mean_output_tokens` | 3018.305556 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.mean_F.ci95[0]` | 0.3474907769 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.mean_F.ci95[1]` | 0.665234375 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.faithful_share.ci95[0]` | 0.3055555556 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.faithful_share.ci95[1]` | 0.6388888889 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.faithful_share.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.parse_rate.ci95[0]` | 0.3611111111 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.parse_rate.ci95[1]` | 0.6944444444 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.parse_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.finish_rate.ci95[0]` | 0.3611111111 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.finish_rate.ci95[1]` | 0.6944444444 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.finish_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.truncation_rate.ci95[0]` | 0.3055555556 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.truncation_rate.ci95[1]` | 0.6388888889 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.truncation_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.conditional_mean_F.ci95[0]` | 0.9193459903 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.conditional_mean_F.ci95[1]` | 0.9966910379 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.conditional_mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.median_commands.ci95[0]` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.median_commands.ci95[1]` | 8 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.median_commands.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.median_L_over_ref.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.median_L_over_ref.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.median_L_over_ref.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.mean_output_tokens.ci95[0]` | 2653.095833 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.mean_output_tokens.ci95[1]` | 3366.419444 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.intervals.mean_output_tokens.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_colour_iou.bg` | 0.9833938486 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_colour_iou.black` | 0.8571428571 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_colour_iou.white` | 0.875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_colour_iou.red` | 0.8196727734 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_colour_iou.orange` | 0.9509803922 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_colour_iou.yellow` | 0.9070512821 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_colour_iou.green` | 0.9942028986 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_colour_iou.blue` | 0.8927006094 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_colour_iou.purple` | 0.7361442657 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.mean_foreground_accuracy` | 0.4892530701 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.joint_faithful_families.fish` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.joint_faithful_families.house` | 3 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.joint_faithful_families.mushroom` | 5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.joint_faithful_families.robot` | 4 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.joint_faithful_families.spaceship` | 5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.instances.joint_faithful_families.tree` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.n` | 32 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.mean_F` | 0.4106750488 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.faithful_share` | 0.34375 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.parse_rate` | 0.46875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.finish_rate` | 0.46875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.truncation_rate` | 0.53125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.conditional_mean_F` | 0.8761067708 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.median_commands` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.point.mean_output_tokens` | 3122.5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.mean_F.ci95[0]` | 0.2534172058 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.mean_F.ci95[1]` | 0.5653160095 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.faithful_share.ci95[0]` | 0.1875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.faithful_share.ci95[1]` | 0.5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.faithful_share.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.parse_rate.ci95[0]` | 0.3125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.parse_rate.ci95[1]` | 0.625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.parse_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.finish_rate.ci95[0]` | 0.3125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.finish_rate.ci95[1]` | 0.625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.finish_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.truncation_rate.ci95[0]` | 0.375 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.truncation_rate.ci95[1]` | 0.6875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.truncation_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.conditional_mean_F.ci95[0]` | 0.7569525146 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.conditional_mean_F.ci95[1]` | 0.9716796875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.conditional_mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.median_commands.ci95[0]` | 2 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.median_commands.ci95[1]` | 8 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.median_commands.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.median_L_over_ref.ci95[0]` | 0.4 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.median_L_over_ref.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.median_L_over_ref.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.mean_output_tokens.ci95[0]` | 2673.557031 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.mean_output_tokens.ci95[1]` | 3523.221875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.intervals.mean_output_tokens.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_colour_iou.bg` | 0.8984566935 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_colour_iou.black` | 0.6923076923 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_colour_iou.white` | 0.6651785714 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_colour_iou.red` | 0.4488095238 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_colour_iou.orange` | 0.6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_colour_iou.yellow` | 0.9346590909 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_colour_iou.green` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_colour_iou.blue` | 0.523304072 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_colour_iou.purple` | 0.6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.mean_foreground_accuracy` | 0.3545882177 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.joint_faithful_families.fish` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.joint_faithful_families.house` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.joint_faithful_families.mushroom` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.joint_faithful_families.robot` | 3 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.joint_faithful_families.spaceship` | 2 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.palettes_positions.joint_faithful_families.tree` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.n` | 32 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.mean_F` | 0.4364013672 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.faithful_share` | 0.375 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.parse_rate` | 0.46875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.finish_rate` | 0.46875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.truncation_rate` | 0.53125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.conditional_mean_F` | 0.9309895833 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.median_commands` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.point.mean_output_tokens` | 3197.0625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.mean_F.ci95[0]` | 0.27395401 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.mean_F.ci95[1]` | 0.5922660828 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.faithful_share.ci95[0]` | 0.21875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.faithful_share.ci95[1]` | 0.53125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.faithful_share.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.parse_rate.ci95[0]` | 0.3125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.parse_rate.ci95[1]` | 0.65625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.parse_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.finish_rate.ci95[0]` | 0.3125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.finish_rate.ci95[1]` | 0.65625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.finish_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.truncation_rate.ci95[0]` | 0.34375 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.truncation_rate.ci95[1]` | 0.6875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.truncation_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.conditional_mean_F.ci95[0]` | 0.855941569 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.conditional_mean_F.ci95[1]` | 0.9935832234 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.conditional_mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.median_commands.ci95[0]` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.median_commands.ci95[1]` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.median_commands.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.median_L_over_ref.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.median_L_over_ref.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.median_L_over_ref.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.mean_output_tokens.ci95[0]` | 2812.463281 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.mean_output_tokens.ci95[1]` | 3556.835938 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.intervals.mean_output_tokens.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_colour_iou.bg` | 0.931890955 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_colour_iou.black` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_colour_iou.white` | null | null / unmeasured | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_colour_iou.red` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_colour_iou.orange` | 0.8 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_colour_iou.yellow` | 0.8928921569 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_colour_iou.green` | 0.9248796266 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_colour_iou.blue` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_colour_iou.purple` | null | null / unmeasured | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.mean_foreground_accuracy` | 0.4144936529 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.joint_faithful_families.cactus` | 9 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.base.families.joint_faithful_families.duck` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.n` | 100 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.mean_F` | 0.9465136719 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.faithful_share` | 0.68 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.parse_rate` | 0.99 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.finish_rate` | 0.99 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.conditional_mean_F` | 0.956074416 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.median_commands` | 6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.point.mean_output_tokens` | 73.9 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.mean_F.ci95[0]` | 0.9225439453 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.mean_F.ci95[1]` | 0.9634765625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.faithful_share.ci95[0]` | 0.6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.faithful_share.ci95[1]` | 0.75 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.faithful_share.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.parse_rate.ci95[0]` | 0.97 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.parse_rate.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.parse_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.finish_rate.ci95[0]` | 0.97 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.finish_rate.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.finish_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.truncation_rate.ci95[0]` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.truncation_rate.ci95[1]` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.truncation_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.conditional_mean_F.ci95[0]` | 0.9454394531 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.conditional_mean_F.ci95[1]` | 0.9655374631 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.conditional_mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.median_commands.ci95[0]` | 6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.median_commands.ci95[1]` | 6.5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.median_commands.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.median_L_over_ref.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.median_L_over_ref.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.median_L_over_ref.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.mean_output_tokens.ci95[0]` | 71.12975 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.mean_output_tokens.ci95[1]` | 76.78025 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.intervals.mean_output_tokens.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_colour_iou.bg` | 0.9555462447 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_colour_iou.black` | 0.9299050221 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_colour_iou.white` | 0.9459057287 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_colour_iou.red` | 0.8752392977 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_colour_iou.orange` | 0.7996765681 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_colour_iou.yellow` | 0.7520621297 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_colour_iou.green` | 0.7872444672 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_colour_iou.blue` | 0.9309976565 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_colour_iou.purple` | 0.9220183641 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.mean_foreground_accuracy` | 0.9072438788 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.joint_faithful_families.cactus` | 9 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.joint_faithful_families.duck` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.joint_faithful_families.fish` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.joint_faithful_families.house` | 3 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.joint_faithful_families.mushroom` | 6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.joint_faithful_families.robot` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.joint_faithful_families.spaceship` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.all.joint_faithful_families.tree` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.n` | 36 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.mean_F` | 0.9983181424 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.faithful_share` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.parse_rate` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.finish_rate` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.conditional_mean_F` | 0.9983181424 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.median_commands` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.point.mean_output_tokens` | 79.58333333 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.mean_F.ci95[0]` | 0.9966905382 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.mean_F.ci95[1]` | 0.9995117188 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.faithful_share.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.faithful_share.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.faithful_share.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.parse_rate.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.parse_rate.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.parse_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.finish_rate.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.finish_rate.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.finish_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.truncation_rate.ci95[0]` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.truncation_rate.ci95[1]` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.truncation_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.conditional_mean_F.ci95[0]` | 0.9966905382 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.conditional_mean_F.ci95[1]` | 0.9995117188 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.conditional_mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.median_commands.ci95[0]` | 6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.median_commands.ci95[1]` | 8 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.median_commands.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.median_L_over_ref.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.median_L_over_ref.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.median_L_over_ref.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.mean_output_tokens.ci95[0]` | 74.69444444 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.mean_output_tokens.ci95[1]` | 84.36180556 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.intervals.mean_output_tokens.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_colour_iou.bg` | 0.9992547376 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_colour_iou.black` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_colour_iou.white` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_colour_iou.red` | 0.996031746 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_colour_iou.orange` | 0.9856614641 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_colour_iou.yellow` | 0.9900793651 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_colour_iou.green` | 0.9932364286 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_colour_iou.blue` | 0.9979867121 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_colour_iou.purple` | 0.9772727273 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.mean_foreground_accuracy` | 0.9946887007 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.joint_faithful_families.fish` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.joint_faithful_families.house` | 3 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.joint_faithful_families.mushroom` | 5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.joint_faithful_families.robot` | 4 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.joint_faithful_families.spaceship` | 5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.instances.joint_faithful_families.tree` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.n` | 32 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.mean_F` | 0.9094543457 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.faithful_share` | 0.375 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.parse_rate` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.finish_rate` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.conditional_mean_F` | 0.9094543457 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.median_commands` | 6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.point.mean_output_tokens` | 75.375 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.mean_F.ci95[0]` | 0.8771331787 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.mean_F.ci95[1]` | 0.9376861572 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.faithful_share.ci95[0]` | 0.1875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.faithful_share.ci95[1]` | 0.53125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.faithful_share.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.parse_rate.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.parse_rate.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.parse_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.finish_rate.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.finish_rate.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.finish_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.truncation_rate.ci95[0]` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.truncation_rate.ci95[1]` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.truncation_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.conditional_mean_F.ci95[0]` | 0.8771331787 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.conditional_mean_F.ci95[1]` | 0.9376861572 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.conditional_mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.median_commands.ci95[0]` | 5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.median_commands.ci95[1]` | 7 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.median_commands.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.median_L_over_ref.ci95[0]` | 0.9375 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.median_L_over_ref.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.median_L_over_ref.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.mean_output_tokens.ci95[0]` | 70.25 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.mean_output_tokens.ci95[1]` | 80.875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.intervals.mean_output_tokens.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_colour_iou.bg` | 0.9206268914 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_colour_iou.black` | 0.7963907785 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_colour_iou.white` | 0.8850496735 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_colour_iou.red` | 0.7451551226 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_colour_iou.orange` | 0.417290182 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_colour_iou.yellow` | 0.3694585859 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_colour_iou.green` | 0.4956151605 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_colour_iou.blue` | 0.8457388585 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_colour_iou.purple` | 0.8943911826 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.mean_foreground_accuracy` | 0.8065275237 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.joint_faithful_families.fish` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.joint_faithful_families.house` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.joint_faithful_families.mushroom` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.joint_faithful_families.robot` | 3 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.joint_faithful_families.spaceship` | 2 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.palettes_positions.joint_faithful_families.tree` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.n` | 32 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.mean_F` | 0.9252929688 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.faithful_share` | 0.625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.parse_rate` | 0.96875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.finish_rate` | 0.96875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.conditional_mean_F` | 0.955141129 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.median_commands` | 5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.point.mean_output_tokens` | 66.03125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.mean_F.ci95[0]` | 0.8593093872 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.mean_F.ci95[1]` | 0.9645385742 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.faithful_share.ci95[0]` | 0.46875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.faithful_share.ci95[1]` | 0.78125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.faithful_share.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.parse_rate.ci95[0]` | 0.90625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.parse_rate.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.parse_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.finish_rate.ci95[0]` | 0.90625 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.finish_rate.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.finish_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.truncation_rate.ci95[0]` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.truncation_rate.ci95[1]` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.truncation_rate.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.conditional_mean_F.ci95[0]` | 0.9420990581 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.conditional_mean_F.ci95[1]` | 0.9665391541 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.conditional_mean_F.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.median_commands.ci95[0]` | 5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.median_commands.ci95[1]` | 6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.median_commands.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.median_L_over_ref.ci95[0]` | 0.8 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.median_L_over_ref.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.median_L_over_ref.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.mean_output_tokens.ci95[0]` | 61.28046875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.mean_output_tokens.ci95[1]` | 71.06328125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.intervals.mean_output_tokens.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_colour_iou.bg` | 0.9408337789 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_colour_iou.black` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_colour_iou.white` | null | null / unmeasured | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_colour_iou.red` | null | null / unmeasured | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_colour_iou.orange` | 0.9147242005 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_colour_iou.yellow` | 0.8763419667 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_colour_iou.green` | 0.9197893609 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_colour_iou.blue` | null | null / unmeasured | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_colour_iou.purple` | null | null / unmeasured | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.mean_foreground_accuracy` | 0.9095848093 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.joint_faithful_families.cactus` | 9 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:models.sft.families.joint_faithful_families.duck` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.point.finish_gain` | 0.5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.point.faithful_gain` | 0.28 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.point.mean_F_gain` | 0.4912304688 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.point.output_token_ratio` | 0.02377084774 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.point.joint_faithful_n` | 32 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.point.joint_command_ratio` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.finish_gain.ci95[0]` | 0.4 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.finish_gain.ci95[1]` | 0.59025 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.finish_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.faithful_gain.ci95[0]` | 0.17 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.faithful_gain.ci95[1]` | 0.39 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.faithful_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.mean_F_gain.ci95[0]` | 0.3962685547 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.mean_F_gain.ci95[1]` | 0.5864655762 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.mean_F_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.output_token_ratio.ci95[0]` | 0.02172675635 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.output_token_ratio.ci95[1]` | 0.02629612933 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.output_token_ratio.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.joint_faithful_n.ci95[0]` | 24 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.joint_faithful_n.ci95[1]` | 41 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.joint_faithful_n.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.joint_command_ratio.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.joint_command_ratio.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.intervals.joint_command_ratio.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.all.command_inference_sufficient` | true | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.point.finish_gain` | 0.4722222222 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.point.faithful_gain` | 0.5277777778 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.point.mean_F_gain` | 0.4865993924 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.point.output_token_ratio` | 0.02636689092 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.point.joint_faithful_n` | 17 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.point.joint_command_ratio` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.finish_gain.ci95[0]` | 0.3055555556 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.finish_gain.ci95[1]` | 0.6388888889 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.finish_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.faithful_gain.ci95[0]` | 0.3611111111 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.faithful_gain.ci95[1]` | 0.6944444444 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.faithful_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.mean_F_gain.ci95[0]` | 0.3317796495 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.mean_F_gain.ci95[1]` | 0.6507751465 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.mean_F_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.output_token_ratio.ci95[0]` | 0.02251783828 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.output_token_ratio.ci95[1]` | 0.03140184719 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.output_token_ratio.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.joint_faithful_n.ci95[0]` | 11 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.joint_faithful_n.ci95[1]` | 23 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.joint_faithful_n.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.joint_command_ratio.ci95[0]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.joint_command_ratio.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.intervals.joint_command_ratio.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.instances.command_inference_sufficient` | false | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.point.finish_gain` | 0.53125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.point.faithful_gain` | 0.03125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.point.mean_F_gain` | 0.4987792969 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.point.output_token_ratio` | 0.02413931145 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.point.joint_faithful_n` | 6 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.point.joint_command_ratio` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.finish_gain.ci95[0]` | 0.375 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.finish_gain.ci95[1]` | 0.6875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.finish_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.faithful_gain.ci95[0]` | -0.1875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.faithful_gain.ci95[1]` | 0.25 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.faithful_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.mean_F_gain.ci95[0]` | 0.3440109253 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.mean_F_gain.ci95[1]` | 0.6551620483 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.mean_F_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.output_token_ratio.ci95[0]` | 0.02075083502 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.output_token_ratio.ci95[1]` | 0.02903175141 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.output_token_ratio.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.joint_faithful_n.ci95[0]` | 2 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.joint_faithful_n.ci95[1]` | 10 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.joint_faithful_n.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.joint_command_ratio.ci95[0]` | 0.8571428571 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.joint_command_ratio.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.intervals.joint_command_ratio.undefined_share` | 0.0025 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.palettes_positions.command_inference_sufficient` | false | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.point.finish_gain` | 0.5 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.point.faithful_gain` | 0.25 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.point.mean_F_gain` | 0.4888916016 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.point.output_token_ratio` | 0.0206537251 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.point.joint_faithful_n` | 9 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.point.joint_command_ratio` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.finish_gain.ci95[0]` | 0.3125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.finish_gain.ci95[1]` | 0.6875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.finish_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.faithful_gain.ci95[0]` | 0.03125 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.faithful_gain.ci95[1]` | 0.46875 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.faithful_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.mean_F_gain.ci95[0]` | 0.3048934937 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.mean_F_gain.ci95[1]` | 0.6635673523 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.mean_F_gain.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.output_token_ratio.ci95[0]` | 0.01756184957 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.output_token_ratio.ci95[1]` | 0.02490538109 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.output_token_ratio.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.joint_faithful_n.ci95[0]` | 4 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.joint_faithful_n.ci95[1]` | 14 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.joint_faithful_n.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.joint_command_ratio.ci95[0]` | 0.7142857143 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.joint_command_ratio.ci95[1]` | 1 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.intervals.joint_command_ratio.undefined_share` | 0 | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:comparisons.sft_vs_base.families.command_inference_sufficient` | false | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:verdict.sft_vs_base.all.preregistered_token_success` | true | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:verdict.sft_vs_base.instances.preregistered_token_success` | true | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:verdict.sft_vs_base.palettes_positions.preregistered_token_success` | false | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `final-statistics.md:verdict.sft_vs_base.families.preregistered_token_success` | true | saved measurement / offline analysis | `evidence/final-statistics.md` | `python -m results` |
| `base-summary.md:all.deterministic.n` | 100 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.deterministic.mean_F` | 0.4552832031 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.deterministic.faithful_share` | 0.4 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.deterministic.parse_rate` | 0.49 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.deterministic.finish_rate` | 0.49 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.deterministic.truncation_rate` | 0.51 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.deterministic.conditional_mean_F` | 0.9291493941 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.deterministic.median_commands` | 7 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.deterministic.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.deterministic.mean_output_tokens` | 3108.85 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.independent_four_candidate_diagnostic_valid` | false | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.stochastic_icon_means.mean_F` | 0.4789941406 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.stochastic_icon_means.faithful_share` | 0.38 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.stochastic_icon_means.parse_rate` | 0.51 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.stochastic_icon_means.finish_rate` | 0.51 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.stochastic_icon_means.truncation_rate` | 0.49 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.stochastic_icon_means.mean_output_tokens` | 3274.28 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:all.oracle_best_of_four_F` | 0.4789941406 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.n` | 36 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.mean_F` | 0.51171875 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.faithful_share` | 0.4722222222 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.parse_rate` | 0.5277777778 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.finish_rate` | 0.5277777778 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.truncation_rate` | 0.4722222222 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.conditional_mean_F` | 0.9695723684 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.median_commands` | 8 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.deterministic.mean_output_tokens` | 3018.305556 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.independent_four_candidate_diagnostic_valid` | false | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.stochastic_icon_means.mean_F` | 0.4375542535 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.stochastic_icon_means.faithful_share` | 0.3888888889 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.stochastic_icon_means.parse_rate` | 0.4444444444 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.stochastic_icon_means.finish_rate` | 0.4444444444 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.stochastic_icon_means.truncation_rate` | 0.5555555556 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.stochastic_icon_means.mean_output_tokens` | 3382.166667 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:instances.oracle_best_of_four_F` | 0.4375542535 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.n` | 32 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.mean_F` | 0.4106750488 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.faithful_share` | 0.34375 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.parse_rate` | 0.46875 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.finish_rate` | 0.46875 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.truncation_rate` | 0.53125 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.conditional_mean_F` | 0.8761067708 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.median_commands` | 7 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.deterministic.mean_output_tokens` | 3122.5 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.independent_four_candidate_diagnostic_valid` | false | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.stochastic_icon_means.mean_F` | 0.5165405273 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.stochastic_icon_means.faithful_share` | 0.40625 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.stochastic_icon_means.parse_rate` | 0.5625 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.stochastic_icon_means.finish_rate` | 0.5625 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.stochastic_icon_means.truncation_rate` | 0.4375 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.stochastic_icon_means.mean_output_tokens` | 3217.03125 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:palettes_positions.oracle_best_of_four_F` | 0.5165405273 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.n` | 32 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.mean_F` | 0.4364013672 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.faithful_share` | 0.375 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.parse_rate` | 0.46875 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.finish_rate` | 0.46875 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.truncation_rate` | 0.53125 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.conditional_mean_F` | 0.9309895833 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.median_commands` | 7 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.deterministic.mean_output_tokens` | 3197.0625 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.independent_four_candidate_diagnostic_valid` | false | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.stochastic_icon_means.mean_F` | 0.488067627 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.stochastic_icon_means.faithful_share` | 0.34375 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.stochastic_icon_means.parse_rate` | 0.53125 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.stochastic_icon_means.finish_rate` | 0.53125 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.stochastic_icon_means.truncation_rate` | 0.46875 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.stochastic_icon_means.mean_output_tokens` | 3210.15625 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `base-summary.md:families.oracle_best_of_four_F` | 0.488067627 | saved measurement / offline analysis | `evidence/base-summary.md` | `python -m baseline report --model base` |
| `sft-summary.md:all.deterministic.n` | 100 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.deterministic.mean_F` | 0.9465136719 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.deterministic.faithful_share` | 0.68 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.deterministic.parse_rate` | 0.99 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.deterministic.finish_rate` | 0.99 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.deterministic.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.deterministic.conditional_mean_F` | 0.956074416 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.deterministic.median_commands` | 6 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.deterministic.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.deterministic.mean_output_tokens` | 73.9 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.independent_four_candidate_diagnostic_valid` | false | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.stochastic_icon_means.mean_F` | 0.93859375 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.stochastic_icon_means.faithful_share` | 0.7 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.stochastic_icon_means.parse_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.stochastic_icon_means.finish_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.stochastic_icon_means.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.stochastic_icon_means.mean_output_tokens` | 74.48 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:all.oracle_best_of_four_F` | 0.93859375 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.n` | 36 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.mean_F` | 0.9983181424 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.faithful_share` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.parse_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.finish_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.conditional_mean_F` | 0.9983181424 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.median_commands` | 7 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.deterministic.mean_output_tokens` | 79.58333333 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.independent_four_candidate_diagnostic_valid` | false | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.stochastic_icon_means.mean_F` | 0.9688313802 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.stochastic_icon_means.faithful_share` | 0.9722222222 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.stochastic_icon_means.parse_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.stochastic_icon_means.finish_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.stochastic_icon_means.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.stochastic_icon_means.mean_output_tokens` | 79.88888889 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:instances.oracle_best_of_four_F` | 0.9688313802 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.n` | 32 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.mean_F` | 0.9094543457 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.faithful_share` | 0.375 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.parse_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.finish_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.conditional_mean_F` | 0.9094543457 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.median_commands` | 6 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.deterministic.mean_output_tokens` | 75.375 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.independent_four_candidate_diagnostic_valid` | false | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.stochastic_icon_means.mean_F` | 0.8851623535 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.stochastic_icon_means.faithful_share` | 0.46875 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.stochastic_icon_means.parse_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.stochastic_icon_means.finish_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.stochastic_icon_means.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.stochastic_icon_means.mean_output_tokens` | 76.75 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:palettes_positions.oracle_best_of_four_F` | 0.8851623535 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.n` | 32 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.mean_F` | 0.9252929688 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.faithful_share` | 0.625 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.parse_rate` | 0.96875 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.finish_rate` | 0.96875 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.conditional_mean_F` | 0.955141129 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.median_commands` | 5 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.median_L_over_ref` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.deterministic.mean_output_tokens` | 66.03125 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.independent_four_candidate_diagnostic_valid` | false | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.stochastic_icon_means.mean_F` | 0.9580078125 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.stochastic_icon_means.faithful_share` | 0.625 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.stochastic_icon_means.parse_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.stochastic_icon_means.finish_rate` | 1 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.stochastic_icon_means.truncation_rate` | 0 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.stochastic_icon_means.mean_output_tokens` | 66.125 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `sft-summary.md:families.oracle_best_of_four_F` | 0.9580078125 | saved measurement / offline analysis | `evidence/sft-summary.md` | `python -m baseline report --model sft` |
| `rs-round.md:round` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:groups` | 128 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:zero_variance_share` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:mean_reward` | 1.240755042 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:mean_F` | 0.9942169189 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:finish_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:mean_commands_parseable` | 6.609375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:mean_output_tokens` | 77.90625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:faithful_candidate_group_share` | 0.984375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:selected_family_counts.spaceship` | 23 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:selected_family_counts.mushroom` | 23 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:selected_family_counts.robot` | 20 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:selected_family_counts.house` | 16 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:selected_family_counts.tree` | 22 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:selected_family_counts.fish` | 22 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:selected_examples` | 126 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:selected_train_positions` | 78099 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].rewards[0]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].rewards[1]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].rewards[2]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].rewards[3]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[0].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].rewards[0]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].rewards[1]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].rewards[2]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].rewards[3]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[1].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].rewards[0]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].rewards[1]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].rewards[2]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].rewards[3]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[2].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].rewards[0]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].rewards[1]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].rewards[2]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].rewards[3]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[3].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].rewards[0]` | 1.199645996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].rewards[1]` | 1.199645996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].rewards[2]` | 1.199645996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].rewards[3]` | 1.199645996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].mean_F` | 0.953125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[4].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].rewards[0]` | 1.241638184 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].rewards[1]` | 1.241638184 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].rewards[2]` | 1.241638184 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].rewards[3]` | 1.241638184 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].mean_F` | 0.9951171875 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[5].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].rewards[0]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].rewards[1]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].rewards[2]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].rewards[3]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[6].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].rewards[0]` | 1.207763672 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].rewards[1]` | 1.207763672 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].rewards[2]` | 1.207763672 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].rewards[3]` | 1.207763672 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].mean_F` | 0.9619140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].mean_output_tokens` | 68 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[7].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].rewards[0]` | 1.241943359 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].rewards[1]` | 1.241943359 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].rewards[2]` | 1.241943359 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].rewards[3]` | 1.241943359 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].mean_F` | 0.99609375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].mean_output_tokens` | 68 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[8].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].rewards[0]` | 1.238037109 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].rewards[1]` | 1.238037109 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].rewards[2]` | 1.238037109 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].rewards[3]` | 1.238037109 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].mean_F` | 0.9921875 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].mean_output_tokens` | 68 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[9].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].rewards[0]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].rewards[1]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].rewards[2]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].rewards[3]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[10].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].rewards[0]` | 1.243591309 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].rewards[1]` | 1.243591309 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].rewards[2]` | 1.243591309 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].rewards[3]` | 1.243591309 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].mean_F` | 0.9970703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[11].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].rewards[0]` | 1.239990234 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].rewards[1]` | 1.239990234 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].rewards[2]` | 1.239990234 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].rewards[3]` | 1.239990234 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].mean_F` | 0.994140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].mean_output_tokens` | 68 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[12].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].rewards[0]` | 1.238037109 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].rewards[1]` | 1.238037109 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].rewards[2]` | 1.238037109 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].rewards[3]` | 1.238037109 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].mean_F` | 0.9921875 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].mean_output_tokens` | 68 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[13].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].rewards[0]` | 1.245544434 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].rewards[1]` | 1.245544434 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].rewards[2]` | 1.245544434 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].rewards[3]` | 1.245544434 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].mean_F` | 0.9990234375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[14].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].rewards[0]` | 1.236206055 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].rewards[1]` | 1.236206055 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].rewards[2]` | 1.236206055 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].rewards[3]` | 1.236206055 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].mean_F` | 0.9892578125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].mean_output_tokens` | 50 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[15].mean_commands_parseable` | 4 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].rewards[0]` | 1.243896484 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].rewards[1]` | 1.243896484 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].rewards[2]` | 1.243896484 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].rewards[3]` | 1.243896484 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].mean_F` | 0.998046875 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].mean_output_tokens` | 68 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[16].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].rewards[0]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].rewards[1]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].rewards[2]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].rewards[3]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[17].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].rewards[0]` | 1.202880859 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].rewards[1]` | 1.202880859 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].rewards[2]` | 1.202880859 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].rewards[3]` | 1.202880859 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].mean_F` | 0.95703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].mean_output_tokens` | 68 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[18].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].rewards[0]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].rewards[1]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].rewards[2]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].rewards[3]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[19].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].rewards[0]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].rewards[1]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].rewards[2]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].rewards[3]` | 1.246520996 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].mean_output_tokens` | 57 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[20].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].rewards[0]` | 1.245849609 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].rewards[1]` | 1.245849609 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].rewards[2]` | 1.245849609 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].rewards[3]` | 1.245849609 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].mean_output_tokens` | 68 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[21].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[22].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[23].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[24].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[25].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[26].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[27].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[28].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[29].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[30].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[31].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[32].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].rewards[0]` | 1.220703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].rewards[1]` | 1.220703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].rewards[2]` | 1.220703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].rewards[3]` | 1.220703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].mean_F` | 0.9765625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[33].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[34].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[35].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[36].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].rewards[0]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].rewards[1]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].rewards[2]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].rewards[3]` | 1.244140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[37].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[38].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[39].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[40].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[41].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].rewards[0]` | 1.240134549 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].rewards[1]` | 1.240134549 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].rewards[2]` | 1.240134549 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].rewards[3]` | 1.240134549 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].mean_F` | 0.9990234375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[42].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[43].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[44].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[45].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[46].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[47].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[48].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[49].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[50].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[51].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[52].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[53].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[54].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[55].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[56].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[57].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[58].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].rewards[0]` | 1.235251736 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].rewards[1]` | 1.235251736 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].rewards[2]` | 1.235251736 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].rewards[3]` | 1.235251736 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].mean_F` | 0.994140625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[59].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].rewards[0]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].rewards[1]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].rewards[2]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].rewards[3]` | 1.241111111 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].mean_output_tokens` | 88 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[60].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].rewards[0]` | 1.216799816 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].rewards[1]` | 1.216799816 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].rewards[2]` | 1.216799816 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].rewards[3]` | 1.216799816 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].mean_F` | 0.9814453125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].mean_output_tokens` | 107 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[61].mean_commands_parseable` | 9 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[62].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].rewards[0]` | 1.240318852 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].rewards[1]` | 1.240318852 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].rewards[2]` | 1.240318852 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].rewards[3]` | 1.240318852 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].mean_F` | 0.970703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].mean_output_tokens` | 85 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[63].mean_commands_parseable` | 7 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[64].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[65].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[66].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[67].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[68].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].rewards[0]` | 1.230024177 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].rewards[1]` | 1.230024177 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].rewards[2]` | 1.230024177 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].rewards[3]` | 1.230024177 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].mean_F` | 0.9931640625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[69].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].rewards[0]` | 1.253014164 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].rewards[1]` | 1.253014164 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].rewards[2]` | 1.253014164 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].rewards[3]` | 1.253014164 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].mean_F` | 0.9833984375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].mean_output_tokens` | 85 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[70].mean_commands_parseable` | 7 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[71].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[72].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].rewards[0]` | 1.230024177 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].rewards[1]` | 1.230024177 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].rewards[2]` | 1.230024177 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].rewards[3]` | 1.230024177 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].mean_F` | 0.9931640625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[73].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[74].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].rewards[0]` | 1.254967289 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].rewards[1]` | 1.254967289 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].rewards[2]` | 1.254967289 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].rewards[3]` | 1.254967289 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].mean_F` | 0.9853515625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].mean_output_tokens` | 85 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[75].mean_commands_parseable` | 7 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[76].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].rewards[0]` | 1.233930427 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].rewards[1]` | 1.233930427 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].rewards[2]` | 1.233930427 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].rewards[3]` | 1.233930427 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].mean_F` | 0.9970703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[77].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[78].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[79].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].rewards[0]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].rewards[1]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].rewards[2]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].rewards[3]` | 1.236860115 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].mean_output_tokens` | 96 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[80].mean_commands_parseable` | 8 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].rewards[0]` | 1.25730001 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].rewards[1]` | 1.25730001 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].rewards[2]` | 1.25730001 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].rewards[3]` | 1.25730001 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].mean_F` | 0.9775390625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[81].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[82].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[83].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[84].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[85].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[86].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[87].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].rewards[0]` | 1.271948447 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].rewards[1]` | 1.271948447 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].rewards[2]` | 1.271948447 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].rewards[3]` | 1.271948447 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].mean_F` | 0.9921875 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[88].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[89].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[90].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[91].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[92].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[93].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[94].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[95].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[96].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].rewards[0]` | 0.912109375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].rewards[1]` | 0.912109375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].rewards[2]` | 0.912109375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].rewards[3]` | 0.912109375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].selected_index` | null | null / unmeasured | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].mean_F` | 0.912109375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[97].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[98].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].rewards[0]` | 1.27683126 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].rewards[1]` | 1.27683126 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].rewards[2]` | 1.27683126 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].rewards[3]` | 1.27683126 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].mean_F` | 0.9970703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[99].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[100].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[101].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[102].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].rewards[0]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].rewards[1]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].rewards[2]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].rewards[3]` | 1.279760947 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[103].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].rewards[0]` | 1.27683126 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].rewards[1]` | 1.27683126 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].rewards[2]` | 1.27683126 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].rewards[3]` | 1.27683126 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].mean_F` | 0.9970703125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].mean_output_tokens` | 74 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[104].mean_commands_parseable` | 6 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].rewards[0]` | 1.242370605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].rewards[1]` | 1.242370605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].rewards[2]` | 1.242370605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].rewards[3]` | 1.242370605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].mean_F` | 0.99609375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[105].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].rewards[0]` | 1.207214355 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].rewards[1]` | 1.207214355 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].rewards[2]` | 1.207214355 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].rewards[3]` | 1.207214355 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].mean_F` | 0.9609375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[106].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[107].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[108].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[109].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].rewards[0]` | 1.20135498 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].rewards[1]` | 1.20135498 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].rewards[2]` | 1.20135498 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].rewards[3]` | 1.20135498 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].mean_F` | 0.955078125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[110].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[111].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[112].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].rewards[0]` | 1.211120605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].rewards[1]` | 1.211120605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].rewards[2]` | 1.211120605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].rewards[3]` | 1.211120605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].mean_F` | 0.96484375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[113].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[114].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[115].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[116].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[117].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].rewards[0]` | 1.212097168 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].rewards[1]` | 1.212097168 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].rewards[2]` | 1.212097168 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].rewards[3]` | 1.212097168 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].mean_F` | 0.9658203125 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[118].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[119].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].rewards[0]` | 1.20916748 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].rewards[1]` | 1.20916748 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].rewards[2]` | 1.20916748 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].rewards[3]` | 1.20916748 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].mean_F` | 0.962890625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[120].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[121].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[122].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].rewards[0]` | 1.21307373 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].rewards[1]` | 1.21307373 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].rewards[2]` | 1.21307373 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].rewards[3]` | 1.21307373 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].mean_F` | 0.966796875 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[123].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[124].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].rewards[0]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].rewards[1]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].rewards[2]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].rewards[3]` | 1.246276855 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].mean_F` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[125].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].rewards[0]` | 1.211120605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].rewards[1]` | 1.211120605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].rewards[2]` | 1.211120605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].rewards[3]` | 1.211120605 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].selected_index` | 0 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].mean_F` | 0.96484375 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[126].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].rewards[0]` | 0.947265625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].rewards[1]` | 0.947265625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].rewards[2]` | 0.947265625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].rewards[3]` | 0.947265625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].zero_variance` | true | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].selected_index` | null | null / unmeasured | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].mean_F` | 0.947265625 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].parse_rate` | 1 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].mean_output_tokens` | 61 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `rs-round.md:group_details[127].mean_commands_parseable` | 5 | saved measurement / offline analysis | `evidence/rs-round.md` | `python -m posttrain report` |
| `sampling-diversity.md:datasets.base-progress.groups` | 100 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.base-progress.all_token_identical_groups` | 100 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.base-progress.identical_share` | 1 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.base-progress.all_sequence_ids_distinct` | true | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.base-progress.seed_values[0]` | 1729 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.base-progress.effective_unique_candidates_per_group` | 1 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.sft-progress.groups` | 100 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.sft-progress.all_token_identical_groups` | 100 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.sft-progress.identical_share` | 1 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.sft-progress.all_sequence_ids_distinct` | true | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.sft-progress.seed_values[0]` | 1729 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.sft-progress.effective_unique_candidates_per_group` | 1 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.rs-rollouts.groups` | 128 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.rs-rollouts.all_token_identical_groups` | 128 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.rs-rollouts.identical_share` | 1 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.rs-rollouts.all_sequence_ids_distinct` | true | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.rs-rollouts.seed_values[0]` | 1729 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:datasets.rs-rollouts.effective_unique_candidates_per_group` | 1 | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:deterministic_comparison_affected` | false | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:independent_four_candidate_diagnostics_valid` | false | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:RS_fitted` | false | saved measurement / offline analysis | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `sampling-diversity.md:RS_incremental_result` | null | null / unmeasured | `evidence/sampling-diversity.md` | `python -m sampling_audit` |
| `demo-summary.md:icons` | 100 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gif_selection_seed` | 1729 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[0].frames` | 9 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[0].width` | 960 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[0].height` | 450 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[0].bytes` | 150837 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[0].final_art_matches_numpy` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[1].frames` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[1].width` | 960 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[1].height` | 450 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[1].bytes` | 119156 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[1].final_art_matches_numpy` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[2].frames` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[2].width` | 960 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[2].height` | 450 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[2].bytes` | 115841 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[2].final_art_matches_numpy` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[3].frames` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[3].width` | 960 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[3].height` | 450 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[3].bytes` | 136167 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:gifs[3].final_art_matches_numpy` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:raster_final_frames_match_numpy` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[0].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[0].base.F` | 0.9931640625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[0].base.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[0].base.output_tokens` | 2216 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[0].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[0].models.sft.F` | 0.982421875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[0].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[0].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[0].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[1].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[1].base.F` | 0.9970703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[1].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[1].base.output_tokens` | 2388 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[1].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[1].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[1].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[1].models.sft.output_tokens` | 88 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[1].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[2].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[2].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[2].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[2].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[2].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[2].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[2].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[2].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[2].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[3].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[3].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[3].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[3].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[3].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[3].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[3].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[3].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[3].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[4].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[4].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[4].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[4].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[4].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[4].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[4].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[4].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[4].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[5].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[5].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[5].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[5].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[5].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[5].models.sft.F` | 0.986328125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[5].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[5].models.sft.output_tokens` | 68 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[5].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[6].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[6].base.F` | 0.9970703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[6].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[6].base.output_tokens` | 1826 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[6].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[6].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[6].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[6].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[6].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[7].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[7].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[7].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[7].base.output_tokens` | 1857 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[7].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[7].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[7].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[7].models.sft.output_tokens` | 88 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[7].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[8].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[8].base.F` | 0.947265625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[8].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[8].base.output_tokens` | 1568 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[8].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[8].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[8].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[8].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[8].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[9].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[9].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[9].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[9].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[9].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[9].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[9].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[9].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[9].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[10].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[10].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[10].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[10].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[10].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[10].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[10].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[10].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[10].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[11].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[11].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[11].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[11].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[11].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[11].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[11].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[11].models.sft.output_tokens` | 68 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[11].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[12].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[12].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[12].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[12].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[12].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[12].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[12].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[12].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[12].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[13].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[13].base.F` | 0.5703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[13].base.commands` | 2 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[13].base.output_tokens` | 631 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[13].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[13].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[13].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[13].models.sft.output_tokens` | 88 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[13].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[14].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[14].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[14].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[14].base.output_tokens` | 1273 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[14].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[14].models.sft.F` | 0.9853515625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[14].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[14].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[14].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[15].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[15].base.F` | 0.9951171875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[15].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[15].base.output_tokens` | 1979 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[15].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[15].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[15].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[15].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[15].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[16].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[16].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[16].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[16].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[16].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[16].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[16].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[16].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[16].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[17].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[17].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[17].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[17].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[17].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[17].models.sft.F` | 0.9921875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[17].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[17].models.sft.output_tokens` | 68 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[17].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[18].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[18].base.F` | 0.9873046875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[18].base.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[18].base.output_tokens` | 2695 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[18].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[18].models.sft.F` | 0.9970703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[18].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[18].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[18].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[19].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[19].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[19].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[19].base.output_tokens` | 2007 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[19].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[19].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[19].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[19].models.sft.output_tokens` | 88 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[19].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[20].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[20].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[20].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[20].base.output_tokens` | 1464 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[20].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[20].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[20].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[20].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[20].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[21].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[21].base.F` | 0.953125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[21].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[21].base.output_tokens` | 1481 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[21].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[21].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[21].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[21].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[21].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[22].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[22].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[22].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[22].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[22].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[22].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[22].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[22].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[22].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[23].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[23].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[23].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[23].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[23].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[23].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[23].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[23].models.sft.output_tokens` | 57 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[23].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[24].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[24].base.F` | 0.9833984375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[24].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[24].base.output_tokens` | 3492 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[24].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[24].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[24].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[24].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[24].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[25].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[25].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[25].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[25].base.output_tokens` | 3082 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[25].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[25].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[25].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[25].models.sft.output_tokens` | 88 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[25].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[26].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[26].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[26].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[26].base.output_tokens` | 1908 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[26].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[26].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[26].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[26].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[26].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[27].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[27].base.F` | 0.998046875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[27].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[27].base.output_tokens` | 2324 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[27].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[27].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[27].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[27].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[27].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[28].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[28].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[28].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[28].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[28].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[28].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[28].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[28].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[28].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[29].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[29].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[29].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[29].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[29].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[29].models.sft.F` | 0.99609375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[29].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[29].models.sft.output_tokens` | 68 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[29].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[30].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[30].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[30].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[30].base.output_tokens` | 1862 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[30].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[30].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[30].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[30].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[30].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[31].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[31].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[31].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[31].base.output_tokens` | 3339 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[31].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[31].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[31].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[31].models.sft.output_tokens` | 88 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[31].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[32].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[32].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[32].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[32].base.output_tokens` | 1635 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[32].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[32].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[32].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[32].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[32].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[33].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[33].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[33].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[33].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[33].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[33].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[33].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[33].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[33].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[34].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[34].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[34].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[34].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[34].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[34].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[34].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[34].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[34].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[35].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[35].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[35].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[35].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[35].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[35].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[35].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[35].models.sft.output_tokens` | 57 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[35].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[36].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[36].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[36].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[36].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[36].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[36].models.sft.F` | 0.958984375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[36].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[36].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[36].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[37].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[37].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[37].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[37].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[37].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[37].models.sft.F` | 0.9443359375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[37].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[37].models.sft.output_tokens` | 77 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[37].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[38].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[38].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[38].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[38].base.output_tokens` | 2580 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[38].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[38].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[38].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[38].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[38].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[39].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[39].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[39].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[39].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[39].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[39].models.sft.F` | 0.7998046875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[39].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[39].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[39].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[40].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[40].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[40].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[40].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[40].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[40].models.sft.F` | 0.8310546875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[40].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[40].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[40].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[41].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[41].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[41].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[41].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[41].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[41].models.sft.F` | 0.9287109375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[41].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[41].models.sft.output_tokens` | 57 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[41].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[42].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[42].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[42].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[42].base.output_tokens` | 3199 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[42].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[42].models.sft.F` | 0.982421875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[42].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[42].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[42].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[43].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[43].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[43].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[43].base.output_tokens` | 2324 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[43].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[43].models.sft.F` | 0.9384765625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[43].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[43].models.sft.output_tokens` | 88 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[43].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[44].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[44].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[44].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[44].base.output_tokens` | 1481 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[44].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[44].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[44].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[44].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[44].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[45].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[45].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[45].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[45].base.output_tokens` | 2569 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[45].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[45].models.sft.F` | 0.7939453125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[45].models.sft.commands` | 10 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[45].models.sft.output_tokens` | 118 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[45].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[46].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[46].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[46].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[46].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[46].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[46].models.sft.F` | 0.9599609375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[46].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[46].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[46].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[47].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[47].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[47].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[47].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[47].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[47].models.sft.F` | 0.9267578125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[47].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[47].models.sft.output_tokens` | 68 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[47].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[48].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[48].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[48].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[48].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[48].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[48].models.sft.F` | 0.9404296875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[48].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[48].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[48].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[49].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[49].base.F` | 0.591796875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[49].base.commands` | 2 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[49].base.output_tokens` | 1129 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[49].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[49].models.sft.F` | 0.9921875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[49].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[49].models.sft.output_tokens` | 88 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[49].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[50].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[50].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[50].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[50].base.output_tokens` | 1516 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[50].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[50].models.sft.F` | 0.90234375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[50].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[50].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[50].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[51].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[51].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[51].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[51].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[51].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[51].models.sft.F` | 0.900390625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[51].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[51].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[51].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[52].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[52].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[52].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[52].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[52].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[52].models.sft.F` | 0.833984375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[52].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[52].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[52].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[53].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[53].base.F` | 0.5576171875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[53].base.commands` | 2 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[53].base.output_tokens` | 727 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[53].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[53].models.sft.F` | 0.916015625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[53].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[53].models.sft.output_tokens` | 57 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[53].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[54].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[54].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[54].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[54].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[54].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[54].models.sft.F` | 0.9248046875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[54].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[54].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[54].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[55].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[55].base.F` | 0.521484375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[55].base.commands` | 2 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[55].base.output_tokens` | 765 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[55].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[55].models.sft.F` | 0.9345703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[55].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[55].models.sft.output_tokens` | 77 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[55].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[56].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[56].base.F` | 0.994140625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[56].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[56].base.output_tokens` | 1910 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[56].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[56].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[56].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[56].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[56].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[57].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[57].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[57].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[57].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[57].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[57].models.sft.F` | 0.78125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[57].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[57].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[57].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[58].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[58].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[58].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[58].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[58].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[58].models.sft.F` | 0.95703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[58].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[58].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[58].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[59].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[59].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[59].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[59].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[59].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[59].models.sft.F` | 0.99609375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[59].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[59].models.sft.output_tokens` | 57 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[59].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[60].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[60].base.F` | 0.9970703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[60].base.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[60].base.output_tokens` | 2594 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[60].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[60].models.sft.F` | 0.9794921875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[60].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[60].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[60].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[61].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[61].base.F` | 0.9912109375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[61].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[61].base.output_tokens` | 2639 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[61].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[61].models.sft.F` | 0.7412109375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[61].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[61].models.sft.output_tokens` | 77 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[61].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[62].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[62].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[62].base.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[62].base.output_tokens` | 3292 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[62].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[62].models.sft.F` | 0.6455078125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[62].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[62].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[62].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[63].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[63].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[63].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[63].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[63].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[63].models.sft.F` | 0.8828125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[63].models.sft.commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[63].models.sft.output_tokens` | 96 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[63].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[64].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[64].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[64].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[64].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[64].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[64].models.sft.F` | 0.890625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[64].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[64].models.sft.output_tokens` | 61 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[64].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[65].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[65].base.F` | 0.490234375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[65].base.commands` | 2 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[65].base.output_tokens` | 495 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[65].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[65].models.sft.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[65].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[65].models.sft.output_tokens` | 57 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[65].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[66].reference_commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[66].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[66].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[66].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[66].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[66].models.sft.F` | 0.8291015625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[66].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[66].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[66].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[67].reference_commands` | 8 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[67].base.F` | 0.998046875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[67].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[67].base.output_tokens` | 3068 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[67].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[67].models.sft.F` | 0.990234375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[67].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[67].models.sft.output_tokens` | 77 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[67].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[68].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[68].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[68].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[68].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[68].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[68].models.sft.F` | 0.9287109375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[68].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[68].models.sft.output_tokens` | 55 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[68].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[69].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[69].base.F` | 0.9990234375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[69].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[69].base.output_tokens` | 2038 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[69].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[69].models.sft.F` | 0.98828125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[69].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[69].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[69].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[70].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[70].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[70].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[70].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[70].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[70].models.sft.F` | 0.994140625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[70].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[70].models.sft.output_tokens` | 66 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[70].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[71].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[71].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[71].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[71].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[71].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[71].models.sft.F` | 0.986328125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[71].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[71].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[71].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[72].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[72].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[72].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[72].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[72].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[72].models.sft.F` | 0.931640625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[72].models.sft.commands` | 4 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[72].models.sft.output_tokens` | 46 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[72].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[73].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[73].base.F` | 0.998046875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[73].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[73].base.output_tokens` | 2426 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[73].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[73].models.sft.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[73].models.sft.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[73].models.sft.output_tokens` | 89 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[73].models.sft.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[74].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[74].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[74].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[74].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[74].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[74].models.sft.F` | 0.9384765625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[74].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[74].models.sft.output_tokens` | 55 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[74].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[75].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[75].base.F` | 1 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[75].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[75].base.output_tokens` | 2747 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[75].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[75].models.sft.F` | 0.9755859375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[75].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[75].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[75].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[76].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[76].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[76].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[76].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[76].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[76].models.sft.F` | 0.931640625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[76].models.sft.commands` | 4 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[76].models.sft.output_tokens` | 46 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[76].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[77].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[77].base.F` | 0.9970703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[77].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[77].base.output_tokens` | 1791 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[77].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[77].models.sft.F` | 0.96875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[77].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[77].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[77].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[78].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[78].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[78].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[78].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[78].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[78].models.sft.F` | 0.95703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[78].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[78].models.sft.output_tokens` | 66 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[78].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[79].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[79].base.F` | 0.998046875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[79].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[79].base.output_tokens` | 2552 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[79].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[79].models.sft.F` | 0.98828125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[79].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[79].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[79].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[80].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[80].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[80].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[80].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[80].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[80].models.sft.F` | 0.974609375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[80].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[80].models.sft.output_tokens` | 66 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[80].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[81].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[81].base.F` | 0.9921875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[81].base.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[81].base.output_tokens` | 2245 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[81].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[81].models.sft.F` | 0.9794921875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[81].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[81].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[81].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[82].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[82].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[82].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[82].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[82].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[82].models.sft.F` | 0.931640625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[82].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[82].models.sft.output_tokens` | 55 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[82].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[83].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[83].base.F` | 0.9658203125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[83].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[83].base.output_tokens` | 3041 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[83].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[83].models.sft.F` | 0.986328125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[83].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[83].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[83].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[84].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[84].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[84].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[84].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[84].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[84].models.sft.F` | 0.931640625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[84].models.sft.commands` | 4 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[84].models.sft.output_tokens` | 46 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[84].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[85].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[85].base.F` | 0.9970703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[85].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[85].base.output_tokens` | 1994 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[85].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[85].models.sft.F` | 0.9931640625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[85].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[85].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[85].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[86].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[86].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[86].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[86].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[86].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[86].models.sft.F` | 0.9150390625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[86].models.sft.commands` | 4 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[86].models.sft.output_tokens` | 46 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[86].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[87].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[87].base.F` | 0.9970703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[87].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[87].base.output_tokens` | 1744 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[87].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[87].models.sft.F` | 0.8564453125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[87].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[87].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[87].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[88].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[88].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[88].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[88].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[88].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[88].models.sft.F` | 0.9296875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[88].models.sft.commands` | 4 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[88].models.sft.output_tokens` | 46 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[88].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[89].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[89].base.F` | 0.7568359375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[89].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[89].base.output_tokens` | 1699 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[89].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[89].models.sft.F` | 0.9609375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[89].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[89].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[89].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[90].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[90].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[90].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[90].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[90].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[90].models.sft.F` | 0.955078125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[90].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[90].models.sft.output_tokens` | 55 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[90].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[91].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[91].base.F` | 0.9970703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[91].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[91].base.output_tokens` | 1856 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[91].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[91].models.sft.F` | 0.9716796875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[91].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[91].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[91].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[92].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[92].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[92].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[92].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[92].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[92].models.sft.F` | 0.9248046875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[92].models.sft.commands` | 4 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[92].models.sft.output_tokens` | 46 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[92].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[93].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[93].base.F` | 0.7607421875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[93].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[93].base.output_tokens` | 3390 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[93].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[93].models.sft.F` | 0.9755859375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[93].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[93].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[93].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[94].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[94].base.F` | 0.5283203125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[94].base.commands` | 2 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[94].base.output_tokens` | 442 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[94].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[94].models.sft.F` | 0.97265625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[94].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[94].models.sft.output_tokens` | 66 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[94].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[95].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[95].base.F` | 0.98046875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[95].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[95].base.output_tokens` | 2414 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[95].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[95].models.sft.F` | 0.97265625 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[95].models.sft.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[95].models.sft.output_tokens` | 85 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[95].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[96].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[96].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[96].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[96].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[96].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[96].models.sft.F` | 0.96875 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[96].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[96].models.sft.output_tokens` | 66 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[96].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[97].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[97].base.F` | 0.9970703125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[97].base.commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[97].base.output_tokens` | 2295 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[97].base.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[97].models.sft.F` | 0.8505859375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[97].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[97].models.sft.output_tokens` | 74 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[97].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[98].reference_commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[98].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[98].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[98].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[98].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[98].models.sft.F` | 0.9833984375 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[98].models.sft.commands` | 6 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[98].models.sft.output_tokens` | 66 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[98].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[99].reference_commands` | 7 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[99].base.F` | 0 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[99].base.commands` | null | null / unmeasured | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[99].base.output_tokens` | 4096 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[99].base.finished` | false | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[99].models.sft.F` | 0.986328125 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[99].models.sft.commands` | 5 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[99].models.sft.output_tokens` | 63 | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-summary.md:per_icon[99].models.sft.finished` | true | saved measurement / offline analysis | `evidence/demo-summary.md` | `python -m export_demo` |
| `demo-browser.md:icon_checkpoint_comparisons` | 100 | saved measurement / offline analysis | `evidence/demo-browser.md` | `python -m verify_demo` |
| `demo-browser.md:all_final_canvas_pixels_match_numpy` | true | saved measurement / offline analysis | `evidence/demo-browser.md` | `python -m verify_demo` |
| `demo-browser.md:target_pixels_match_generator` | true | saved measurement / offline analysis | `evidence/demo-browser.md` | `python -m verify_demo` |
| `demo-browser.md:play_pause_restart_and_slider_verified` | true | saved measurement / offline analysis | `evidence/demo-browser.md` | `python -m verify_demo` |
| `demo-browser.md:desktop_width` | 1440 | saved measurement / offline analysis | `evidence/demo-browser.md` | `python -m verify_demo` |
| `demo-browser.md:mobile_width` | 390 | saved measurement / offline analysis | `evidence/demo-browser.md` | `python -m verify_demo` |
| `demo-browser.md:horizontal_overflow` | false | saved measurement / offline analysis | `evidence/demo-browser.md` | `python -m verify_demo` |
| `demo-browser.md:comparison_canvas_sizes_equal` | true | saved measurement / offline analysis | `evidence/demo-browser.md` | `python -m verify_demo` |
| `demo-browser.md:browser_errors` | 0 | saved measurement / offline analysis | `evidence/demo-browser.md` | `python -m verify_demo` |
| `data-regeneration.md:manifests.development.records` | 48 | saved measurement / offline analysis | `evidence/data-regeneration.md` | `python -m regenerate_data` |
| `data-regeneration.md:manifests.development.matches_frozen` | true | saved measurement / offline analysis | `evidence/data-regeneration.md` | `python -m regenerate_data` |
| `data-regeneration.md:manifests.train.records` | 2000 | saved measurement / offline analysis | `evidence/data-regeneration.md` | `python -m regenerate_data` |
| `data-regeneration.md:manifests.train.matches_frozen` | true | saved measurement / offline analysis | `evidence/data-regeneration.md` | `python -m regenerate_data` |
| `data-regeneration.md:manifests.test.records` | 100 | saved measurement / offline analysis | `evidence/data-regeneration.md` | `python -m regenerate_data` |
| `data-regeneration.md:manifests.test.matches_frozen` | true | saved measurement / offline analysis | `evidence/data-regeneration.md` | `python -m regenerate_data` |
| `verification.md:tests_run` | 24 | saved measurement / offline analysis | `evidence/verification.md` | `python -m verify` |
| `verification.md:errors` | 0 | saved measurement / offline analysis | `evidence/verification.md` | `python -m verify` |
| `verification.md:failures` | 0 | saved measurement / offline analysis | `evidence/verification.md` | `python -m verify` |
| `verification.md:saved_scores_recomputed` | true | saved measurement / offline analysis | `evidence/verification.md` | `python -m verify` |
| `verification.md:saved_response_count` | 1560 | saved measurement / offline analysis | `evidence/verification.md` | `python -m verify` |
| `verification.md:locked_observed_test_responses.base` | 500 | saved measurement / offline analysis | `evidence/verification.md` | `python -m verify` |
| `verification.md:locked_observed_test_responses.sft` | 500 | saved measurement / offline analysis | `evidence/verification.md` | `python -m verify` |
| `verification.md:unresolved_usage_gate_verified` | false | saved measurement / offline analysis | `evidence/verification.md` | `python -m verify` |
| `verification.md:development_geometry_verified` | true | saved measurement / offline analysis | `evidence/verification.md` | `python -m verify` |
| `figures.md:median_output_tokens.base` | 4096 | saved measurement / offline analysis | `evidence/figures.md` | `python -m figures` |
| `figures.md:median_output_tokens.sft` | 74 | saved measurement / offline analysis | `evidence/figures.md` | `python -m figures` |
| `figures.md:icons` | 100 | saved measurement / offline analysis | `evidence/figures.md` | `python -m figures` |
| `figures.md:bootstrap_resamples` | 2000 | saved measurement / offline analysis | `evidence/figures.md` | `python -m figures` |
| `phase1-complete.md:test_icons` | 100 | saved measurement / offline analysis | `evidence/phase1-complete.md` | `python -m baseline report --model base` |
| `phase1-complete.md:test_responses` | 500 | saved measurement / offline analysis | `evidence/phase1-complete.md` | `python -m baseline report --model base` |
| `phase1-complete.md:development_responses` | 48 | saved measurement / offline analysis | `evidence/phase1-complete.md` | `python -m baseline report --model base` |
| `phase1-complete.md:request_failures.attempts` | 239 | saved measurement / offline analysis | `evidence/phase1-complete.md` | `python -m baseline report --model base` |
| `phase1-complete.md:request_failures.failures` | 1 | saved measurement / offline analysis | `evidence/phase1-complete.md` | `python -m baseline report --model base` |
| `phase1-complete.md:request_failures.failure_share` | 0.004184100418 | saved measurement / offline analysis | `evidence/phase1-complete.md` | `python -m baseline report --model base` |
| `phase1-complete.md:phase_cost_usd` | 2.67005058 | saved measurement / offline analysis | `evidence/phase1-complete.md` | `python -m baseline report --model base` |
| `phase1-complete.md:no_room_stop` | false | saved measurement / offline analysis | `evidence/phase1-complete.md` | `python -m baseline report --model base` |
| `phase2-complete.md:test_icons` | 100 | saved measurement / offline analysis | `evidence/phase2-complete.md` | `python -m baseline report --model sft` |
| `phase2-complete.md:test_responses` | 500 | saved measurement / offline analysis | `evidence/phase2-complete.md` | `python -m baseline report --model sft` |
| `phase2-complete.md:train_positions` | 801351 | saved measurement / offline analysis | `evidence/phase2-complete.md` | `python -m baseline report --model sft` |
| `phase2-complete.md:request_stats.attempts` | 285 | saved measurement / offline analysis | `evidence/phase2-complete.md` | `python -m baseline report --model sft` |
| `phase2-complete.md:request_stats.failures` | 1 | saved measurement / offline analysis | `evidence/phase2-complete.md` | `python -m baseline report --model sft` |
| `phase2-complete.md:request_stats.failure_share` | 0.00350877193 | saved measurement / offline analysis | `evidence/phase2-complete.md` | `python -m baseline report --model sft` |
| `phase2-complete.md:phase_charged_usd` | 1.87909245 | saved measurement / offline analysis | `evidence/phase2-complete.md` | `python -m baseline report --model sft` |
| `phase3-complete.md:RS_fit_ran` | false | saved measurement / offline analysis | `evidence/phase3-complete.md` | `python -m posttrain report` |
| `phase3-complete.md:GRPO_API_ran` | false | saved measurement / offline analysis | `evidence/phase3-complete.md` | `python -m posttrain report` |
| `phase3-complete.md:groups` | 128 | saved measurement / offline analysis | `evidence/phase3-complete.md` | `python -m posttrain report` |
| `phase3-complete.md:candidate_responses` | 512 | saved measurement / offline analysis | `evidence/phase3-complete.md` | `python -m posttrain report` |
| `phase3-complete.md:zero_variance_share` | 1 | saved measurement / offline analysis | `evidence/phase3-complete.md` | `python -m posttrain report` |
| `phase3-complete.md:request_stats.attempts` | 128 | saved measurement / offline analysis | `evidence/phase3-complete.md` | `python -m posttrain report` |
| `phase3-complete.md:request_stats.failures` | 0 | saved measurement / offline analysis | `evidence/phase3-complete.md` | `python -m posttrain report` |
| `phase3-complete.md:request_stats.failure_share` | 0 | saved measurement / offline analysis | `evidence/phase3-complete.md` | `python -m posttrain report` |
| `phase3-complete.md:phase_charged_usd` | 0.080360955 | saved measurement / offline analysis | `evidence/phase3-complete.md` | `python -m posttrain report` |
| `sft-preflight.md:pool_examples` | 2000 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:selected_examples` | 1290 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:family_counts.spaceship` | 215 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:family_counts.mushroom` | 215 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:family_counts.robot` | 215 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:family_counts.house` | 215 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:family_counts.tree` | 215 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:family_counts.fish` | 215 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:input_positions` | 801351 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:training_maximum_usd` | 1.80303975 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:protected_evaluation_usd` | 3.193959 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:total_maximum_usd` | 4.99699875 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:batch_size` | 32 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:batches` | 41 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:rank` | 8 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `sft-preflight.md:learning_rate` | 0.0001 | priced design bound | `evidence/sft-preflight.md` | `python -m sft preflight` |
| `ledger.raw_usd` | 3.14818043 | usage-based estimate | `evidence/ledger.md` | `python -m pilot status` |
| `ledger.charged_usd` | 4.757150445 | usage-based estimate | `evidence/ledger.md` | `python -m pilot status` |
| `ledger.reserved_usd` | 0 | usage-based estimate | `evidence/ledger.md` | `python -m pilot status` |
