# sync/

Snapshots of design and code, flattened so a change shows up as a diff. Nobody edits these by hand.

- `code/tokens.json` is made from `tokens/harbor.tokens.json` with `sigdec.py drift normalise`.
- `figma/variables.json` is an export of the Figma variables, flattened the same way. `figma/previous.json`
  is the last snapshot. In this example the Figma export is simulated: `variables.json` holds two edits a
  designer made directly in Figma.
- `rules.json` says which token paths a decision governs, and what would break it.
- `truth.json` says which side wins, per token group, when Figma and code disagree.

Run: `sigdec.py drift run --side figma --before sync/figma/previous.json --after sync/figma/variables.json --other sync/code/tokens.json --who designer-a`
