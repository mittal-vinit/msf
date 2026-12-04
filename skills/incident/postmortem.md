# Postmortem: <title>

**Date:** <YYYY-MM-DD> · **Severity:** <SEV1|SEV2|SEV3> · **Status:** <draft|final>

Blameless: this names systems and decisions, never people.

## Summary

Two or three sentences: what broke, for whom, for how long, and what fixed it.

## Impact

- Users affected: <who and how many>
- Duration: <first bad signal> to <recovered>, UTC (<minutes>)
- Data: <lost, corrupted, exposed, or none>

## Timeline (UTC)

| Time | Event |
|---|---|
| <hh:mm> | <first bad signal> |
| <hh:mm> | <detected: how> |
| <hh:mm> | <mitigation proposed / applied> |
| <hh:mm> | <cause confirmed> |
| <hh:mm> | <fix deployed> |
| <hh:mm> | <signals back to baseline> |

## Cause

The root cause, and the evidence that confirmed it: it explains the start time, the affected scope and the unaffected scope.

## Contributing causes

What let it happen or made it worse: missing test, missing alert, slow detection, unclear runbook.

## What went well

## What went badly

## Prevention

| Cause | Prevention | Kind (impossible / check / visible / documented) | Done in |
|---|---|---|---|
| <cause> | <the change> | <kind> | <PR or ticket link> |

## Follow-ups

Anything the human still has to run or decide: undoing a mitigation, a migration, a customer notice.
