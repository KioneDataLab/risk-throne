# Taxonomy Evolution Protocol

## The Challenge
The taxonomy must be:
- Stable enough for consistent application
- Flexible enough for new technologies
- Controlled enough to prevent fragmentation
- Open enough for legitimate improvement

## Change Categories

### Category 1: Clarification
- Non-breaking definition refinement
- Example expansion
- Documentation improvement
- Process: Pull request, 2 Architect approvals

### Category 2: Extension
- New example categories
- Additional failure mode nuances
- Tool-specific adaptations
- Process: RFC, 30-day comment, 3 Architect approvals

### Category 3: Modification
- Breaking changes to core taxonomy
- New top-level categories
- Fundamental redefinitions
- Process: White paper, 60-day discussion, 5 Architect approvals, migration plan

## Proposal Template
```markdown
# Taxonomy Change Proposal: [Brief Title]

## Category
[Clarification/Extension/Modification]

## Problem Statement
What current limitation does this address? Be specific.

## Current State
How does the taxonomy currently handle this (or fail to)?

## Proposed Change
Exactly what changes, with examples.

## Impact Analysis
### Tool Compatibility
Which instruments need updates?
What breaks?

### User Understanding
How will this change user mental models?
What retraining is needed?

### Strategic Alignment
How does this advance UURF goals?
What new capabilities emerge?

## Migration Plan
### Phase 1: Proposal & Review (Days 1-30)
- [ ] Circulate proposal
- [ ] Collect feedback
- [ ] Revise based on input

### Phase 2: Implementation (Days 31-60)
- [ ] Update taxonomy definitions
- [ ] Modify affected instruments
- [ ] Update documentation

### Phase 3: Rollout (Days 61-90)
- [ ] Notify all practitioners
- [ ] Provide migration guide
- [ ] Monitor for confusion

## Alternatives Considered
What other solutions were evaluated? Why were they rejected?

## Success Metrics
How will we know this change was successful?

## Sponsor
[Who is championing this change]

## Reviewers Needed
[Minimum: 2/3/5 Architects based on category]
```

## Decision Records
All decisions are recorded in /protocols/governance/decisions/ with:
1. Proposal link
2. Discussion summary
3. Vote tally
4. Decision rationale
5. Implementation tracking