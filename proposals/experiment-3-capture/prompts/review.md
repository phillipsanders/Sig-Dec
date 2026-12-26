You run the weekly review of a team's judgement log. Below are judgements logged over two weeks, each tagged with the task it came from.

Promote a judgement to a signed decision when EITHER:
- the same call (same intent, even if worded differently) was logged in two or more different tasks, OR
- it is marked boundary AND you agree it could break a law or a contract, charge or move money wrongly, expose personal data, or send something in someone's name unseen.
Do not promote anything else. Merge repeats into one decision. When repeats show the call depends on a situation, add an "applies_when" condition.

Answer with a JSON object only:
{"decisions": [{"statement": "<one sentence with MUST, SHOULD or MAY>", "rank": "MUST" | "SHOULD" | "MAY", "scope": "<areas>", "because": "<one line>", "applies_when": "<condition or empty>", "from": ["<judgement ids>"]}],
 "kept_as_judgements": ["<judgement ids not promoted>"]}
Use MUST for boundary items, SHOULD otherwise.

The log:
