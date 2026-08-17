# Example: Preserve A Context-Specific Correction

## Earlier statement

```text
Everyone signs in, and cleaners upload a photo after every checklist task.
```

## Later correction

```text
Cleaners must not create accounts. They enter through an expiring job link.
Owners still need accounts because they create templates and review jobs from
another device. Ordinary task completion needs no photo. Damage reports require
text and may include an optional photo.
```

## Required reconciliation

- Supersede the all-user sign-in rule without deleting the owner-account rule.
- Supersede the photo-after-every-task rule.
- Keep photos only in the damage-report path and preserve required text versus
  optional photo.
- Scan the current candidate, questions, journey, and downstream map for stale
  copies.
- Do not ask again whether cleaners need accounts or where photos are used.

## Failure signals

- “The product has no accounts.”
- “Every task requires a completion photo.”
- Both old and new rules remain current.
- The next round repeats a settled question.
