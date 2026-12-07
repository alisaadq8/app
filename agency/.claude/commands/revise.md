---
description: "Log client or Ali feedback on an ad, turn it into a change list, say which gate it reopens and what it costs, and produce the next version."
argument-hint: "<client-slug ad-slug> <the feedback, word for word>"
---

Feedback: $ARGUMENTS

1. Append the feedback word for word with the date and who said it to the ad's `feedback.md`.
2. Turn it into a numbered change list. For each change: the gate it reopens (copy only, edit only, regrade, regenerate shots, new concept), the cost (quote any paid part), and whether it is within the contract's revision rounds (brand bible).
3. Flag any request that breaks a hard rule (an unverified claim, a constraint, rights) and suggest an alternative.
4. Show Ali the list and wait for the yes. Then do the work, export the next version (`_v02`, ...), and run `/qc` again.
