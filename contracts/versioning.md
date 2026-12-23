---
name: Delivery contract versioning policy
description: Version negotiation between composition layer and runtime at session open. Incompatibility handling. Version bump triggers and backward-compatibility rules. Semver applied.
type: contract
version: 1.0
declares: contract-versioning-policy
tags:
  - type/contract
  - scope/koine-os
  - scope/delivery
aliases:
  - contract versioning
  - versioning policy
---

# Delivery contract versioning policy

## Principle

The delivery contract is versioned. The composition layer and each runtime declare the contract version they implement. On session open the composition layer checks compatibility; if incompatible, the session does not start and a refusal trace records the mismatch.

Treat each quoted two-part version as having patch zero. For example, compare `"1.0"` as `"1.0.0"` for both the descriptor and the composition window. Compare the numeric components in order. Keep existing descriptors as written.

Versioning uses semantic versioning (major.minor.patch). The following rules apply.

- **Major bump (`N.x.x` to `(N+1).x.x`):** breaking change to the schema. Fields added that are required; fields removed; enum values removed; semantics of a field changed in a way existing runtimes would misinterpret.
- **Minor bump (`x.M.x` to `x.(M+1).x`):** backward-compatible addition. New optional field, new enum value that existing runtimes may ignore safely, new preset definition, new capability whose absence degrades gracefully.
- **Patch bump (`x.x.P` to `x.x.(P+1)`):** clarification or documentation improvement with no schema change. Runtimes declaring the older patch version remain compatible.

## Version negotiation

### Composition layer declaration

The composition layer declares its minimum and maximum compatible contract versions at its own configuration root. Default v1.0 window:

```yaml
composition:
  contract_version_min: "1.0"
  contract_version_max: "1.0"
```

### Runtime declaration

Each runtime profile declares the contract version it implements in its capability descriptor:

```yaml
runtime: <name>
contract_version: "<semver>"
```

### Compatibility check (at session open)

Pseudocode:

```
if runtime.contract_version.major != composition.contract_version_min.major:
    refuse("major version mismatch")
elif runtime.contract_version < composition.contract_version_min:
    refuse("runtime contract older than composition minimum")
elif runtime.contract_version > composition.contract_version_max:
    # composition supports an older version than the runtime declares
    # allowed for minor/patch bumps; treat as minor drift
    if runtime.contract_version.minor > composition.contract_version_max.minor:
        warn("runtime minor version ahead of composition; new capabilities ignored")
    # proceed
else:
    # compatible; proceed
```

Refusal writes a trace with the specific mismatch reason and the expected version window.

### Incompatibility handling

On refusal, the composition layer writes a refusal trace:

```
Composition layer refused to start.
Reason: contract version incompatibility
Runtime declared: <version>
Composition compatible range: <min> - <max>
Action: update the runtime profile or update the composition layer.
```

The runtime handles the refusal according to its own conventions. Minimum behaviour: surface the refusal reason to the user (not a silent fail).

## When to bump

### Major bump triggers

- A new **required** field is added to the capability descriptor schema.
- A field's **enum vocabulary shrinks** (an old value is no longer valid).
- A field's **semantics change** in a way old descriptors would misinterpret (for example, `per_turn: native` used to mean X, now means Y).
- **Preset defaults change** in a way existing preset-declaring runtimes would behave differently under the new version.
- **Graceful-degradation rules change** for a capability in a way old degradation expectations no longer hold.

### Minor bump triggers

- A new **optional** field is added.
- A new enum value is added to an existing field.
- A new preset is declared (for example, a future `autonomous-deployed` preset).
- New graceful-degradation rules cover capabilities not previously degradable (no impact on old runtimes because they already relied on the absent rule).
- New runtime profile added for a new runtime (for example, Cursor, Warp). Adding profiles never bumps versions; profiles are declarations, not contract changes.

### Patch bump triggers

- Typo fixes, clarifications, examples added to existing field definitions.
- Related-files link additions.
- Preset or profile prose clarifications that do not change declared values.

## Version history

| Version | Date | Change | Bumped because |
|---------|------|--------|----------------|
| 1.0 | 2026-04-20 | Initial v1 contract. | First version: no prior contract to bump from. |

Future entries appended as versions advance.

## Backward compatibility commitment

Minor and patch bumps are backward compatible. Runtimes declaring `contract_version: "1.0"` continue to work against any future `1.x.y` composition layer without modification.

Major bumps break compatibility by construction. The composition layer's `contract_version_min` / `contract_version_max` range declares its support window; a `2.0` composition layer may or may not retain `1.x` compatibility depending on the engineering decision at bump time. Runtimes are migrated through a documented transition (a transition plan folder accompanies every major bump).

## Deprecation discipline

When a field or enum value is deprecated (intended for removal in a future major bump), the contract file retains the field with a `deprecated: true` marker and a pointer to the replacement. Runtimes continue to declare the deprecated field; the composition layer warns at session open but does not refuse. At the next major bump, the deprecated field is removed and runtimes are migrated.

Deprecation window: at least one minor version between `deprecated: true` marking and the next major bump. This gives runtimes a documented window to migrate.

## Experimental fields

A field may be declared experimental via `experimental: true`. Experimental fields:

- Are not subject to backward-compatibility guarantees (they may change semantics or be removed in a minor bump without a major version change).
- Must be documented as experimental at the point of declaration.
- Are skipped by the version check; a runtime declaring or not declaring an experimental field does not trigger incompatibility.

Experimental fields graduate to stable (lose the `experimental` marker) only at a minor bump, with a clear note in the version history.

## Related files

- [delivery-capability-schema.md](delivery-capability-schema.md): the schema this policy versions
- [presets/full.md](presets/full.md), [presets/ide-assisted.md](presets/ide-assisted.md), [presets/tool-only.md](presets/tool-only.md), [presets/minimal.md](presets/minimal.md), [presets/custom-deployed.md](presets/custom-deployed.md): presets versioned alongside the schema
- [graceful-degradation.md](graceful-degradation.md): degradation rules are part of the versioned contract
- [INDEX.md](INDEX.md): folder index
