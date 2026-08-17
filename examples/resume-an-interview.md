# Example: Resume Without Starting Over

## User prompt

```text
Use $product-definition-interview in Resume Interview mode. Read the existing
product definition and decision notes. Tell me what is already settled, what
was superseded, and the single next decision that still changes the product.
Do not ask me to repeat the feature list.
```

## Expected behavior

- Load the authoritative current definition and allowed decision sources.
- Reconcile Current and Superseded claims before asking anything.
- Report stale-copy or semantic conflicts instead of silently choosing.
- Block questions already answered in the sources.
- Continue from the durable resume point.
- Ask only a question that passes the admission and owner-burden gates.
- Regenerate affected journey, CEC, candidate, and downstream views after a
  correction.

## Failure signals

- Starts a new generic discovery questionnaire.
- Treats an old source as current because it appears earlier in the file.
- Asks for details already present in the product definition.
- Produces a PRD before the updated product definition is confirmed.
