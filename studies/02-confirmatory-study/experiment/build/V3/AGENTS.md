# Harbor: context for agents

## Where things are

- The Figma library "Banking example" holds the components (page `components`) and reference
  screens (page `reference screens`). Build with instances of these components and their tokens.
- `docs/components.md` describes every component; `tokens/harbor.tokens.json` every token.
- `content/notices.md` holds the approved customer notices.
- The rules that apply to Harbor screens are in `decisions/index.json`. Read them before building or changing a screen. Where the brief and these rules disagree, the rules apply.

## Working rules

- Build only on the page named in your task. Do not change the `components` or `reference screens` pages.
- Use component instances and variables; do not draw components from scratch or type raw values.
- Where two sources you were given point different ways and nothing you have settles which applies, build your best version, cover it with a semi-transparent pink overlay named "Unresolved: [element]", put a note beside it saying which sources disagree and why, and ask the question in your report. Build everything else as well as you can, list anything you had to assume under Open, and carry on to the end of the flow.
- When you finish, print the report your task asks for.
