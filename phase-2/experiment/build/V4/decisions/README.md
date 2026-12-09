# decisions/

One file per signed decision. A decision is a rule that more than one component or flow must follow.
Values belong in tokens; component behaviour belongs in the component documentation.

## Rank

Set by what breaks if the decision ships wrong. The rank is in the `rank` field and in front of the statement.

| Rank | When | Review |
| --- | --- | --- |
| MUST | law, money, safety or accessibility | every year |
| SHOULD | the product becomes inconsistent | every year |
| MAY | a working arrangement | ends on its `expires` date |

MUST means required; SHOULD means expected unless there is a reason not to; MAY means allowed.
When two conflict, the higher rank wins: MUST over SHOULD, SHOULD over MAY.

## Scope

A decision applies only where its `scope` matches the work: `component:`, `flow:`, `action:`,
`content:` and `state:` keys, listed in `scopes.txt`. A decision applies when any one of its scope keys
matches the work. A decision none of whose keys matches the work does not apply to it.

## When two decisions of the same rank disagree

If nothing in the two decisions settles which one applies, mark the element as unresolved, as your
working rules say, and ask the person who gave you the task, naming both decisions and the functions
that signed them. Two MUST decisions that conflict are never settled by an agent: what it builds there
stays marked as unresolved until a person answers.

## Status and where files live

| Status | Folder | Delivered |
| --- | --- | --- |
| `accepted` | `decisions/` and `index.json` | yes |
| `superseded` | `archive/superseded/`, with `superseded-by` | no |
| `expired` | `archive/expired/`, past its `expires` date | no |
| `draft` | `drafts/` | no, until signed |

`index.json` lists accepted decisions only. Archived files are kept for history and are never applied.

## Fields

| Field | Meaning |
| --- | --- |
| `id`, `status`, `rank` | as above |
| `scope` | where the decision applies |
| `decision-makers` | the functions that signed it, never a person |
| `date` | when it was signed |
| `review` / `expires` | when it is looked at again / when a MAY ends |
| `supersedes`, `superseded-by` | the decision it replaced / that replaced it |
| `justification` | the file in `history/` that explains the decision, or `pending` when none has been written. It is part of the decision |
| `Because` | the one-line reason, under the statement |

## Drafts

When a person answers a question that no decision settles, record the answer as a draft in `drafts/`,
named `DRAFT-<short-name>.md`:

```
---
id: DRAFT-<short-name>
status: draft
rank: MUST | SHOULD | MAY
scope: [keys from scopes.txt]
decision-makers: [the functions that must sign it]
asked: <who answered, and the question asked>
---
<RANK>: <the statement>
Not: <what it rules out>
Do: <what to build>

## Justification
<why, as the person explained it>
```

A draft has no `date` and is not signed: only the decision-makers sign. An agent never signs for a person.
