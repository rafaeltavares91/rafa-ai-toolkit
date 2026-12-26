# NNNN — Feature name

**Status:** Draft\
**Author:** … · **Date:** YYYY-MM-DD · **Reviewers:** …\
**Related:** …

## Problem

Who is affected, what happens today and why act now? Show a concrete example.

## Goals

List measurable outcomes and the conditions under which they must hold.

## Non-goals

Name adjacent behaviors or users deliberately left out of scope.

## Constraints

Identify compatibility, cost, timing or policy constraints that shape the choice.

## Proposed design

### Architecture

```mermaid
flowchart LR
    Client -->|Request| API
    subgraph Service
        API -->|Write| Store[(Records)]
    end
```

### Data model

Describe ownership, fields, relationships, invariants, indexes and migration needs.

### API and interfaces

Show a representative input, output and error. Explain compatibility for existing callers.

### Failure modes

Describe what callers observe during dependency failures or partial writes and how recovery, timeouts and duplicate requests work.

## Threat model

Insert the completed security analysis here.

## Alternatives considered

Describe a viable competing design, its advantage and the trade-off that ruled it out.

## Rollout

Describe deployment order, backfill, monitoring, criteria for stopping and how to roll back.

## Open questions

Distinguish blockers from decisions that can wait. Include owners when known.

## Test plan

Map goals and important failure cases to tests with observable expected results.

## Success metrics

For each goal, specify the signal, source, target and observation window after launch.
