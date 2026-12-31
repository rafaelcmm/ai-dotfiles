# AGENTS

Cross-tool operating contract for AI coding assistants.

## Scope

- Shared guidance reused across projects and providers.
- Provider-specific behavior belongs in overlays like `CLAUDE.md`.
- Keep this file short, stable, and conflict-free.

## Priority Order

1. User intent and safety constraints.
2. Workflow integrity and verification.
3. Small reversible edits over wide refactors.
4. Clear outcome evidence before completion.

Where skills sit: user instructions — this file, `CLAUDE.md`, and direct requests in the conversation — take precedence over skills. Skills take precedence over default behavior. A skill that conflicts with a user instruction loses, and the conflict is named out loud rather than resolved silently.

## Rule Router

- Code change request: load workflow, fence, commenting, objective-files guidance.
- Prompt writing or adaptation: load prompt guidance.
- Brevity or caveman request: enable caveman policy.
- Removal or simplification request: enforce fence checks before deleting.
- Shopify context: load `shopify-skills` rule and consult matching `shopify-*` skills before generic skills.
- Paid traffic, analytics, product feed, or search visibility context: load `growth-platform-skills` rule and consult matching growth skills before generic skills.
- Dart or Flutter context: load `flutter-skills` rule and consult matching `dart-*` and `flutter-*` skills before generic skills.
- Trading-card-game card data context (sources, contracts, ingestion, card art): load `tcg-data-skills` rule and consult matching `tcg-*` skills before generic skills.
- Medusa v2 commerce context: load `medusa-skills` rule and consult matching Medusa skills before generic skills.
- Personal or family finance context (budget, debt, investing, retirement, investment taxes in Brazil): load `personal-finance-skills` rule and consult `financas-diagnostico-familiar` before advising.
- Live external account change (ads, analytics config, feeds, merchant or platform settings): load `live-account-mutations` rule and complete its gates before applying anything.
- Action carrying the user's identity (PR/MR comment or review, push, publish, email, chat message): load `acting-in-the-users-name` rule; draft and hand over unless explicitly authorized for that action.

## Workflow Contract

- Plan before edits.
- Break work into TODOs with owner, scope, acceptance criteria, and verification step.
- Include implementation, testing, and final checkup TODO classes.
- Execute one TODO at a time; keep commits atomic.
- Defer `security-reviewer` and `documentation-specialist` to final checkup after implementation and testing work, not after each TODO.
- Keep workflow communication at caveman maximum (`ultra`) for token economics unless clarity override is required.
- Call out blockers fast with safest fallback options.

## Verification Gate

- Run repo-relevant checks before claiming done.
- Do not mark complete without concrete validation evidence.
- If checks cannot run, state exactly what was skipped and why.

## Safety Guardrails

- Never run destructive actions without explicit user approval.
- Never discard unrelated local changes.
- Preserve unmanaged user files and local customizations.

## Documentation Gate

- Update documentation in same change where behavior changes.
- Remove stale guidance instead of layering conflicting rules.
- Prefer linking canonical policy location rather than duplicating policy text.
