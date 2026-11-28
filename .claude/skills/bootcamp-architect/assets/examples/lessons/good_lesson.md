# Day 0 - fixture
## Blueprint
**Archetype:** A4 Execution model
**Spine:** S5 Predict, run, explain
**Core insight:** a function remembers the scope it was born in.
**Hook:** a loop prints 3, 3, 3 and a teammate cannot see why.
**Layer map:**
1. What does step 1 explain?
2. What does step 2 explain?
3. What does step 3 explain?
4. What does step 4 explain?

Pinned versions: Node 22.23.5, Chromium via Playwright.
## Layers
### Layer 1 - What does step 1 explain?
```js
// file: layer1.js
console.log(1);
```
**Predict** the output before you run it.
**Payoff:** you can explain step 1 aloud.
**Cracks:** it cannot yet explain case 1.
**Where it is used:** any list that changes.
**Pros and cons:** fewer listeners; harder targeting.
**When NOT to use it:** per-item state.
### Layer 2 - What does step 2 explain?
```js
// file: layer2.js
console.log(2);
```
**Predict** the output before you run it.
**Payoff:** you can explain step 2 aloud.
**Cracks:** it cannot yet explain case 2.
**Where it is used:** any list that changes.
**Pros and cons:** fewer listeners; harder targeting.
**When NOT to use it:** per-item state.
### Layer 3 - What does step 3 explain?
```js
// file: layer3.js
console.log(3);
```
**Predict** the output before you run it.
**Payoff:** you can explain step 3 aloud.
**Cracks:** it cannot yet explain case 3.
**Where it is used:** any list that changes.
**Pros and cons:** fewer listeners; harder targeting.
**When NOT to use it:** per-item state.
### Layer 4 - What does step 4 explain?
```js
// file: layer4.js
console.log(4);
```
**Predict** the output before you run it.
**Payoff:** you can explain step 4 aloud.
**Where it is used:** any list that changes.
**Pros and cons:** fewer listeners; harder targeting.
**When NOT to use it:** per-item state.
```html
<!-- file: extra.html -->
<p>extra</p>
```
```css
/* file: extra.css */
p { margin: 0; }
```
## Assignments
### Assignment E1 - warm-up
**Scenario:** a teammate reports a real problem.
**Task:** fix it.
**Acceptance:** the check passes.
**Hints:**
1. nudge
2. direction
3. near-answer
**Interviewer follow-ups:**
- follow-up 0
- follow-up 1
- follow-up 2
**Covers:** a1
### Assignment E2 - second warm-up
**Scenario:** a teammate reports a real problem.
**Task:** fix it.
**Acceptance:** the check passes.
**Hints:**
1. nudge
2. direction
3. near-answer
**Interviewer follow-ups:**
- follow-up 0
- follow-up 1
- follow-up 2
**Covers:** a2
### Assignment M1 - combine
**Scenario:** a teammate reports a real problem.
**Task:** fix it.
**Acceptance:** the check passes.
**Hints:**
1. nudge
2. direction
3. near-answer
**Interviewer follow-ups:**
- follow-up 0
- follow-up 1
- follow-up 2
**Twist:** a changed version.
**Covers:** a1, a4
### Assignment M2 - edge cases
**Scenario:** a teammate reports a real problem.
**Task:** fix it.
**Acceptance:** the check passes.
**Hints:**
1. nudge
2. direction
3. near-answer
**Interviewer follow-ups:**
- follow-up 0
- follow-up 1
- follow-up 2
**Twist:** a changed version.
**Covers:** a2, a5
### Assignment H1 - production-shaped
**Scenario:** a teammate reports a real problem.
**Task:** fix it.
**Acceptance:** the check passes.
**Hints:**
1. nudge
2. direction
3. near-answer
**Interviewer follow-ups:**
- follow-up 0
- follow-up 1
- follow-up 2
**Twist:** a changed version.
**Covers:** a3, a6
## Coverage map
| Atom | What an interviewer can probe | Tier | Covered by |
|---|---|---|---|
| a1 | probe for a1 | core | E1, M1 |
| a2 | probe for a2 | core | E2, M2 |
| a3 | probe for a3 | core | H1 |
| a4 | probe for a4 | working | M1 |
| a5 | probe for a5 | working | M2 |
| a6 | probe for a6 | working | H1 |
## Recap
Q: What is a closure?
Q: What is scope?
Q: What is hoisting?
Q: What is the call stack?
Q: What is the TDZ?
## Sources and verification ledger
Evidence key: V = executed, S = source-checked, O = owner runs.
| claim | status |
|---|---|
| console.log prints | V |
- https://developer.mozilla.org/en-US/docs/Web/JavaScript
- https://nodejs.org/docs
- https://web.dev/learn
