# Decision volume: choices, judgements and decisions (December 2026)

Where the thinking stands after the trial feedback ("one person makes about 15 decisions a day"), the field checks on
real work and the replay test. Results in `experiment-3-capture/` (`README.md`, `runs/smoke/`, `REAL-DATA.md`). Not
part of the tested framework.

## 1. The problem

A person working with AI makes many calls a day. Recording them all buries the team in paperwork and the AI in rules.
Real data agrees on the scale and shows the way out: in one week of design-system work with an AI, about 9 of the
person's messages a day held a real call, and about 2 a day were decisions. The team's written decisions ran at the
same rate, about 2 a day. Half of them never appeared in the project's change history; they were made in conversation.

## 2. Vocabulary

Two axes, not one ladder.

**How a call is held**

| Held by | Words |
|---|---|
| One person | choice (any pick in the work), habit, preference, **judgement** (an expert's call where nothing settled the answer; made on one case, its reasoning may reach further) |
| A group, informally | **convention** (a judgement repeated until it is "how we do it", unwritten), agreement, consensus, norm, **precedent** (a recorded judgement, cited again; persuades, does not bind) |
| An authority, formally | **decision** (an authorised commitment with a reason that creates a rule within a scope), rule, **exception** (a signed departure in one case) |
| Above or outside | **principle** (guides judgement, settles nothing), strategy, **constraint** (imposed from outside or from a higher level) |

An AI's call that no person reacted to is a **proposal**: a state, not a step.

**Strength and authority are separate.** A person can say something at MUST strength and it is still unsigned. A
judgement is not a weak MAY: MAY is a permission given by authority; a judgement is persuasive precedent.

**Level is scope.** Any level of an organisation makes decisions, holds conventions and has people making judgements.
A decision sits at the level of whoever signs it, and a decision at one level is a constraint at the level below.

## 3. What this means for the AI

- Every signed decision is a constraint for the AI: it follows it or flags that it does not fit; it cannot change it.
  MUST is a hard constraint, SHOULD allows a stated departure, MAY widens what the AI may do.
- The AI has no level of its own. It acts for the person it works with, without the right to sign. Which decisions it
  may help change depends on who that person is (`decision-makers`). Who is asking is not modelled yet.
- Below decisions nothing binds the AI: precedent and conventions persuade; its own calls bind no one.
- Strict obedience makes scope matter more: an over-broad decision becomes an over-broad constraint (`applies-when`).

## 4. Prior work

The concepts are old; the mechanism is new.

- Simon (1947): organisations supply the premises of choices. March and Simon (1958): uncertainty absorption.
  Luhmann (2000): decisions connect to decisions; culture is the undecided premise (our conventions).
- Crawford and Ostrom, "A Grammar of Institutions" (1995): shared strategy (who, what, when), norm (adds must or may),
  rule (adds "or else"). A SigDec record already has the first four parts (scope, rank, statement, `applies-when`); it
  lacks a consequence. The natural "or else" in product work is an automated check. A person correcting the AI is
  enforcing a norm by hand.
- Common law precedent (binding or persuasive, distinguishable); Hart's rule of recognition (the signature).
- Design rationale research (IBIS 1970, QOC 1991): failed on capture cost. AI in the loop may make capture nearly free.
- Research on models: they follow precedents in context (in-context learning, induction heads), remember nothing
  between sessions, use few relevant examples better than many, accept corrections too readily and then lose them,
  and give explanations that are not reliably what drove the answer. Record the person's words, not the AI's reasons.

## 5. Evidence so far

| Check | Result |
|---|---|
| Smoke test, invented product | A strict definition of "decision" beat the levels approach; levels failed because approvals were not logged and the AI's own calls were promoted |
| Real change trail, 154 recorded decisions | Strict definition (no volume anchor in the prompt) was the most efficient filter: 63% of its items hit a recorded decision, against 36% for "record everything" |
| 205 human turns, one week | About 31% held a judgement; about 2 a day were decisions; corrections 22, of which 14 held a judgement |
| Blind persona marking, 30 turns | Classifier agreed with the majority 80% on judgement or not; over-flagged; missed a reported manual change and a correction that minutes later became a standing rule |
| Replay over five weeks, 338 turns | Captured judgements prevented no later corrections (10 test events). Of 27 corrections, only 4 repeated an earlier point, 3 of them within minutes. About two a week would apply to future work |

The replay measured the wrong phase. The project is a system under construction: calls are new, large and fast, and
some are made for speed or because a client asked. Corrections there are first-time by nature, and the project already
records its decisions, which may have absorbed repeats.

## 6. Position

- **Keep the mechanism simple.** Signed decisions, with `applies-when`. When a correction reveals a recurring
  convention or a project premise (about two a week in the data), the AI proposes it as a decision on the spot. No
  separate judgement layer until a test shows it pays.
- **The vocabulary explains the problem to people; it is not a set of levels for users to learn.** People will say
  "decision" and "call".
- **In a product under construction, SigDec's value is continuity**: a new session, a new team member, a question
  months later about why. Two additions support that:
  - **Honest reason type**: evidence, expertise, client or stakeholder request, speed, constraint.
  - **Provisional status** for calls made fast or under pressure, with a premise to revisit (for example "when the kit
    is stable"). The premise clock from the report, keyed to a stage rather than a date.
- **SigDec as a bridge.** Large organisations keep memory through slow process; products built fast with AI keep
  none beyond the session. SigDec can give a fast-moving product an organisation's memory without its process.

## 7. Next test

Cold start: decisions from the early weeks of a real project; a fresh AI session with no history does later tasks
with and without them; measure how often it reproduces calls already settled, against the real later outputs.
