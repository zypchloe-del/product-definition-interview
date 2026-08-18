# Product Definition Interview

[English](README.md) | [简体中文](README.zh-CN.md)

![Product Definition Interview: from messy ideas to a confirmed product definition](assets/social-preview.png)

**An open-source Agent Skill that turns a messy, evolving product idea into a
complete, confirmable product definition before PRD, design, or code.**

Built for founders, product owners, product managers, and independent builders
who have the authority to decide what the product should be—but do not want to
write a long expert prompt before every conversation with a coding agent.

## The problem

Most people do not begin with a PRD. They begin with a half-formed idea, a long
message, scattered notes, examples, and decisions that change while talking.

A coding agent can summarize that material too early, ask the user to repeat
what was already said, keep an obsolete decision after a correction, or turn
its own suggestion into a requirement.

This skill interviews the person who owns the product decision, keeps the
current truth traceable, closes the complete user journey, and stops for an
explicit confirmation before PRD or implementation work begins.

## What changes

This is not a claim that every unstructured agent conversation will fail. It is
the behavior contract this Skill adds every time it is invoked.

| An unstructured conversation can | This Skill requires |
|---|---|
| Summarize before the full idea is understood | Preserve material statements before narrowing |
| Mix an old decision with its later correction | Separate `Current` from `Superseded` claims |
| Ask a long discovery questionnaire | Ask one small, admitted question group at a time |
| Turn an agent suggestion into an apparent requirement | Keep proposals, assumptions, and Owner-confirmed facts distinct |
| Produce a feature list with gaps between the screens | Close the ordered user journey, including failure and return |
| Move into PRD or code without a stable handoff | Stop for explicit confirmation of one current product definition |

## Install

The repository contains one portable Agent Skills folder and has been tested in
Codex and Claude Code. Other Agent Skills-compatible tools may use the same
folder, but their discovery paths and invocation syntax can differ.

You can also browse and install the published package on
**[AgentSkill.sh](https://agentskill.sh/@zypchloe-del/product-definition-interview)**.

### Codex — easiest method

Paste this into Codex chat:

```text
$skill-installer install https://github.com/zypchloe-del/product-definition-interview/tree/main/skills/product-definition-interview
```

Restart Codex after installation. Then invoke it with
`$product-definition-interview`.

### Claude Code — project installation

Run these commands from your project directory:

```bash
git clone --depth 1 https://github.com/zypchloe-del/product-definition-interview.git product-definition-interview-repo
mkdir -p .claude/skills
cp -R product-definition-interview-repo/skills/product-definition-interview .claude/skills/
```

Invoke it with `/product-definition-interview`. If `.claude/skills/` did not
exist when Claude Code started, restart Claude Code once.

### Manual installation or another compatible agent

Copy this exact folder into the skill location supported by your agent:

```text
skills/product-definition-interview/
```

Common project-level locations are:

```text
# Codex
.agents/skills/product-definition-interview/

# Claude Code
.claude/skills/product-definition-interview/
```

## Try it in 60 seconds

After installation, paste one of the following prompts.

### In Codex

```text
Use $product-definition-interview.

I want to build something for freelance designers after client calls. Important
decisions and action items get lost, but I do not want a meeting recorder or a
heavy project-management tool. I have ideas about AI sorting and search, but I
have not decided accounts, storage, or what happens when AI is unavailable.
Interview me before we write a PRD or code.
```

### In Claude Code

```text
/product-definition-interview

I want to build something for freelance designers after client calls. Important
decisions and action items get lost, but I do not want a meeting recorder or a
heavy project-management tool. I have ideas about AI sorting and search, but I
have not decided accounts, storage, or what happens when AI is unavailable.
Interview me before we write a PRD or code.
```

The first response should select an interview mode, show what is already
understood, distinguish facts from open decisions, and ask only the next small
question group. It should not write a PRD or begin implementation.

You can also provide existing notes and ask the Skill to preserve every
decision and correction, ask only what still matters, and produce a definition
you can confirm.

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

## Repository layout

```text
product-definition-interview/
├── LICENSE
├── README.md
├── README.zh-CN.md
├── assets/social-preview.png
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
