# Product Definition Interview

[English](README.md) | [简体中文](README.zh-CN.md)

Turn a messy, evolving product idea into a complete, confirmable product
definition before writing a PRD, designing screens, or starting to code.

## The problem

Most people do not begin with a PRD. They begin with a half-formed idea, a long
message, scattered notes, examples, and decisions that change while talking.

A coding agent can summarize that material too early, ask the user to repeat
what was already said, keep an obsolete decision after a correction, or turn
its own suggestion into a requirement.

This skill interviews the person who owns the product decision, keeps the
current truth traceable, closes the complete user journey, and stops for an
explicit confirmation before PRD or implementation work begins.

## Quick start

Invoke the skill explicitly and speak naturally:

```text
Use $product-definition-interview.

I have a product idea, but it is still messy. Interview me and help me turn it
into a complete product definition before we write a PRD or code.
```

You can also provide existing notes:

```text
Use $product-definition-interview to read these notes, preserve every decision
and correction, ask only the questions that still matter, and produce a product
definition I can confirm.
```

## What the user experiences

1. Share a brain dump or existing notes.
2. See the agent's current synthesis before it asks another question.
3. Answer only questions that materially change the product.
4. Correct earlier decisions without leaving stale requirements behind.
5. Review the full product journey, boundaries, unresolved decisions, and
   external-validation needs.
6. Confirm one product definition before downstream work starts.

The skill distinguishes:

- confirmed facts and boundaries;
- agent proposals and assumptions;
- open decisions and conditional ideas;
- deferred work and explicit non-goals;
- product intent and external facts that still require validation.

## A small example

```text
Owner, early:
Everyone will create an account and every checklist step needs a photo.

Owner, later:
Correction: cleaners use an expiring job link without an account. Owners still
have accounts. Photos are optional only when reporting damage.
```

The current product definition must keep both role-specific account rules,
remove the obsolete all-user login rule, and restrict photos to the exception
path. The old statements remain traceable history but cannot drive the current
brief, PRD, or tests.

See [`examples/`](examples/) for brain-dump, correction, and resume scenarios.

## Two usage profiles

### Standalone

No roadmap or documentation system is required. The interview can stay in chat,
or the user can authorize a durable product-definition file. A compact resume
block lets a later session continue without restarting the interview.

### Workflow-integrated

When a project already has authoritative product-definition, decision, PRD,
specification, task, and test locations, the skill writes only to authorized
targets and maps confirmed product intent to its downstream consumers.

The profiles change storage and handoff, not interview completeness.

## Reliability engine

The user does not need to manage these mechanisms, but they remain part of the
skill:

- atomic Claim Detail Records for material statements;
- separate Fact Type and Current/Superseded status;
- correction links and stale-copy scans;
- question-admission and owner-burden gates;
- semantic-separation audits;
- ordered Journey Closure Walkthroughs;
- required-choice option contracts;
- Core Experience Closure and Forbidden Substitute boundaries;
- downstream inheritance and durable resume points.

These mechanisms are intended to preserve meaning. They do not prove market
demand, willingness to pay, technical feasibility, provider capability, safety,
or production readiness.

## Modes

- **Full Interview** — begin from a raw or partial idea.
- **Gap Audit** — inspect mature material and ask only about real gaps.
- **Resume Interview** — continue from saved state and unresolved decisions.

## Installation

The portable skill folder is:

```text
skills/product-definition-interview/
```

Expected installation locations include:

```text
# Cross-agent project scope (recommended; supported by current Codex)
.agents/skills/product-definition-interview/

# Codex user scope (legacy path still recognized by current Codex)
~/.codex/skills/product-definition-interview/

# Claude Code, project-scoped
.claude/skills/product-definition-interview/
```

Agent discovery paths change over time. The repository ships one portable
`skills/product-definition-interview/` folder; users copy or symlink that exact
folder into the location supported by their agent. Clean local tests confirmed
project-level discovery in both Codex and Claude Code.

## Repository layout

```text
product-definition-interview/
├── LICENSE
├── README.md
├── README.zh-CN.md
├── examples/
├── skills/product-definition-interview/
└── tests/check_package.py
```

## Validation

- Skill structure: locally validated.
- Package and privacy checks: included in `tests/check_package.py`.
- Runtime tests: run locally with fictional inputs in Codex and Claude Code.
- Controlled comparison: on one new dense correction scenario, the Skill-on
  condition preserved more current/obsolete/open distinctions and kept the
  next questions smaller than the same models without the Skill. This is one
  local observation, not a universal benchmark.
- License: MIT.

This project's value proposition is a reusable, confirmable product-definition
workflow for people who do not want to write a long expert prompt every time
they think through a product with a coding agent.
