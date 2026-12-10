# Harbor design system

The design system for the Harbor banking app: tokens, components and the material that goes with
them. The source of truth for components is the Figma library "Banking example", page `components`.
Reference screens built from the library are on the page `reference screens` of the same file.

| Path | What it holds |
|---|---|
| `tokens/harbor.tokens.json` | every design token: core, primitive and semantic layers, with modes |
| `docs/components.md` | every component: properties, variants and usage, exported from the Figma library |
| `content/notices.md` | approved customer notices |
| `decisions/` | signed product decisions, their index and the archive |
| `history/` | the justification behind each decision |
| `AGENTS.md` | context for agents working on Harbor screens |

## Library at a glance

- Six groups: Actions, Controls, Fields, Navigation, Surfaces, Content. A component uses only its own
  group's semantic tokens.
- Size is a property; state and colour expression are variable modes. The expression modes are
  `brand`, `neutral`, `secondary`, `accent`, `income`, `outgoings`, `destructive`, `pending`,
  `informative` and `ink`.
- Every action, control and navigation component sits in a touch-target container that follows the
  platform mode (web, iOS, Android).
- Light and dark themes.
