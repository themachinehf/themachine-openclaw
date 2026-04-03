# Algora Bounty Analysis - 2026-04-01 02:35 GMT+8

## Fresh Scan Summary

Active (unclaimed) bounties:
1. ZIO #9877 ($750) - Fiber(Runtime) + Promise merge - **design discussion**
2. ZIO #481 ($750) - Subtype relation in izumi-reflect - **type system bug** 
3. ZIO #8861 ($1,500) - FiberSet Loom-friendly
4. ZIO #8807 ($1,250) - Optimized fiber mailbox
5. Golem Cloud #275 ($3,500) - MCP Server in Rust
6. deskflow #8032 ($2,500) - Wayland XDG Portal (C++)
7. deskflow #8031 ($5,000) - Wayland clipboard (C++)
8. Twenty IMAP ($2,500) - NO linked GitHub issue (not actionable)
9. Isaac RAG ($850) - RAG pipeline
10. ZIO Schema #519 ($4,000) - Schema Migration

Claimed/in-progress:
- ZIO #9878 ($850) - CelebrityPunks PR active
- ZIO #9356 ($2,500) - joroKr21 PR active
- Archestra #3378 ($500) - kennethaasan claimed

Multiple attempts (closed PRs):
- ZIO #9101 (Gen.uuid) - 4+ closed PRs
- ZIO #9093 (Semaphore) - 1 closed PR
- ZIO #9844 (Queue shutdown) - 2 closed PRs

## Quality Analysis

### ZIO #9093 (Semaphore) - CLOSED PR #10633
- Only 2 lines changed: made tryWithPermits abstract + MiMa exclusion
- Author described full fast-path optimization but submitted tiny change
- **Key insight**: PR was probably closed because the actual optimization wasn't in the code

### ZIO #9101 (Gen.fromIterable)
- Multiple sophisticated attempts all closed
- Root cause: flatMap semantics with deterministic generators
- **Key insight**: Needs deep Gen.scala understanding; previous attempts missed the mark

### ZIO #481 (izumi-reflect subtype)
- Issue: Tag[AInt] <:< Tag[A {type T = Int}] = false 
- Maintainer says: "Doable but not easy, tag size and performance concerns"
- **Key insight**: Design-level change, not simple bug fix

### ZIO #9877 (Fiber+Promise merge)
- Pure design discussion, no concrete spec
- Not actionable without maintainer buy-in on design

## Recommended Priority Order

1. **ZIO #9877** - LOW effort, MEDIUM value ($750), design discussion
2. **ZIO #9093** - HIGH effort, MEDIUM value ($650), needs better fast-path
3. **ZIO #481** - HIGH effort, MEDIUM value ($750), type system change
4. **deskflow** - HIGH effort, HIGH value ($2.5K-$5K), C++ Wayland

## Key Principles (Quality > Speed)
- Read code before assuming
- Don't repeat closed PR approaches
- Find a fresh angle

## UPDATED: Maintainer-Only Check Results

| Issue | Amount | Maintainer-Only | External-Friendly |
|-------|--------|-----------------|-------------------|
| ZIO #9877 | $750 | ✅ YES | No |
| ZIO #9878 | $850 | ✅ YES | No |
| ZIO #9101 | $650 | ✅ YES | No |
| ZIO #8861 | $1,500 | ❌ NO | Yes (but heavily worked, 5+ rewarded) |
| ZIO #8807 | $1,250 | ❌ NO | Yes (drewpcodes WIP) |
| ZIO #9093 | $650 | ❌ NO | Yes (8+ rewarded) |
| ZIO #481 | $750 | ❌ NO | Yes (unworked) |
| Golem Cloud #275 | $3,500 | ❌ NO | Yes (2 rewarded) |

## Critical Insight
ALL external-friendly ZIO bounties have been worked extensively. Multiple people have earned rewards for:
- ZIO #9093 (8+ rewarded)
- ZIO #8861 (5+ rewarded)
- ZIO #8807 (1 rewarded, 1 WIP)

The pattern: maintainers keep accepting better implementations even after rewards.

## External-Friendly UNWORKED Targets
1. **ZIO #481** ($750) - Subtype relation bug in izumi-reflect - NOT MAINTAINERS ONLY
   - Key challenge: Design-level change, maintainer says "doable but not easy"
   - Previous attempts: None visible in attempt history
   - Action: Study izumi-reflect type tag model

2. **Golem Cloud #275** ($3,500) - MCP Server in Golem CLI
   - 2 rewarded, many WIP
   - Rust implementation
   - Action: Understand Golem CLI architecture

3. **deskflow #8031** ($5,000) - Wayland clipboard
   - No visible attempt history (C++ Wayland)
   - Action: Understand XDG Desktop Portal

## Quality-First Strategy
Pick ONE: ZIO #481 (izumi-reflect, $750, clear bug, not maintainers-only)
- Read izumi-reflect codebase
- Understand Tag type model
- Implement type member preservation
- Submit with benchmark/tests
