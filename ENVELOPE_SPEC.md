# Physical Interface, Delivery & Process Envelope

Optional structured constraints attached to a tender before running geometry optimization (non-life-safety tooling and studies).

```yaml
delivery:
  modes: [road_flatbed, barge, airlift, self_erect]
  max_module_box_m: [2.4, 1.2, 1.2]
  max_module_mass_kg: 450
joints:
  splice_rule: place_near_low_moment_inflection
  interface_type: pinned_clevis_or_bolted_flange
  keep_in_bearing_pads: true
manufacturing:
  process: hybrid_additive_subtractive
  machining_stock_mm: 2.0
  require_core_drain_vents: true
  anisotropic_growth_axis: null
control_mode:
  pattern: human_intent_with_hard_envelope_limits
standards:
  units: SI (mm, N, MPa, kg)
  material_grade: 6061-T6
  min_yield_fos: 2.0
  general_tolerance: ISO 2768-m
```
