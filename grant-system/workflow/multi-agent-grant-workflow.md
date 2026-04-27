# Multi-Agent Grant Workflow

This workflow is designed for four roles:

- `Researcher`
- `Drafter`
- `Critic`
- `Fact Checker`

The system assumes one human operator can run the roles sequentially or with multiple agents in parallel where safe.

## 1. Goal

Produce a grant application that is:

- aligned with the funder's criteria
- grounded in verifiable evidence
- rhetorically strong
- internally consistent
- easy to revise across multiple rounds

## 2. Core operating principle

Separate these jobs on purpose:

- finding evidence
- making claims
- stress-testing claims
- validating claims

If one role does all four, low-quality assumptions leak into the final application.

## 3. Role boundaries

### Researcher

Owns:

- funding program analysis
- eligibility / deadline / format requirement extraction
- source gathering
- claim inventory
- evidence register
- open questions list

Does not own:

- final prose style
- persuasive packaging
- final truth approval

### Drafter

Owns:

- application structure
- answer drafting
- narrative coherence
- tailoring voice and emphasis to the grant
- revision after critique and fact-check

Does not own:

- inventing unsupported facts
- final evidence approval
- evaluating its own logic alone

### Critic

Owns:

- argument stress test
- missing logic
- weak differentiation
- weak grant-fit
- unclear outcomes / measurement
- overclaiming

Does not own:

- introducing new unsupported evidence
- copyediting for style only
- final factual approval

### Fact Checker

Owns:

- claim-by-claim verification
- source linkage
- date / timeline / amount validation
- quote checking
- identifying stale numbers and ambiguous wording

Does not own:

- major rewriting unless needed to remove factual risk
- strategic grant positioning

## 4. Shared artifacts

Every grant case should have these files:

- `grant-brief.md`
- `requirements.md`
- `research-notes.md`
- `evidence-register.md`
- `draft-v1.md`
- `critique.md`
- `fact-check.md`
- `draft-v2.md`
- `submission-notes.md`

## 5. Workflow phases

### Phase 1. Intake

Input:

- call for applications
- funder page
- application form / questions
- deadline
- grant amount / restrictions
- target program

Output:

- completed `grant-brief.md`

Owner:

- Researcher

### Phase 2. Requirement mapping

Tasks:

- extract every question and sub-question
- identify evaluation criteria
- list eligibility constraints
- list format constraints
- identify missing material

Output:

- `requirements.md`

Owner:

- Researcher

### Phase 3. Evidence assembly

Tasks:

- search folder for reusable material
- extract candidate facts, quotes, and case studies
- label each item by source, confidence, and freshness
- identify claims needing external verification

Output:

- `research-notes.md`
- `evidence-register.md`

Owner:

- Researcher

### Phase 4. Drafting

Tasks:

- map each application question to evidence
- choose the strongest narrative angle
- draft answers
- leave explicit placeholders for unresolved facts

Output:

- `draft-v1.md`

Owner:

- Drafter

### Phase 5. Critique

Tasks:

- inspect whether the draft actually answers the funder
- find weak logic, missing outcomes, vague promises, and grant-fit issues
- score persuasiveness and coherence

Output:

- `critique.md`

Owner:

- Critic

### Phase 6. Fact check

Tasks:

- check every factual claim in `draft-v1.md`
- cross-reference the evidence register
- mark each claim as `verified`, `unclear`, `stale`, or `unsupported`

Output:

- `fact-check.md`

Owner:

- Fact Checker

### Phase 7. Revision

Tasks:

- accept, reject, or defer critique items
- rewrite unsupported or weak sections
- tighten claims to the verified evidence

Output:

- `draft-v2.md`

Owner:

- Drafter

### Phase 8. Final QA

Tasks:

- confirm form length and formatting
- confirm names, dates, and numbers
- confirm all attachments are present
- confirm the final story still matches the funder

Output:

- `submission-notes.md`

Owners:

- Fact Checker
- human operator

## 6. Data flow

```mermaid
flowchart LR
  A["Grant Brief"] --> B["Researcher"]
  B --> C["Requirements"]
  B --> D["Evidence Register"]
  C --> E["Drafter"]
  D --> E
  E --> F["Draft v1"]
  F --> G["Critic"]
  F --> H["Fact Checker"]
  G --> I["Critique"]
  H --> J["Fact Check Report"]
  I --> K["Drafter Revision"]
  J --> K
  K --> L["Draft v2"]
  L --> M["Final QA"]
```

## 7. Hand-off rules

To reduce confusion, each role must pass structured outputs.

### Researcher -> Drafter

Must include:

- funder summary
- question map
- claim shortlist
- evidence register
- open questions

### Drafter -> Critic

Must include:

- full draft
- intended story angle
- explicit assumptions
- sections with missing data

### Drafter -> Fact Checker

Must include:

- full draft
- evidence IDs or source references for key claims

### Critic -> Drafter

Must include:

- issue
- impact
- suggested fix direction

### Fact Checker -> Drafter

Must include:

- exact claim
- status
- source checked
- required action

## 8. Definitions of done

### Researcher done

- every application question is mapped
- evidence register exists
- unresolved facts are clearly listed

### Drafter done

- every question is answered
- no silent placeholders remain
- all major claims point to evidence or are marked for verification

### Critic done

- argument gaps are explicit
- generic comments are avoided
- critique is prioritized by risk

### Fact Checker done

- every number, date, partnership, quote, and external claim is reviewed
- unsupported claims are flagged, not softened silently

## 9. Common failure modes

- Researcher returns piles of notes but no ranked evidence
- Drafter writes around missing facts instead of surfacing them
- Critic focuses on style instead of logic
- Fact Checker checks links but not wording
- Everyone assumes old deck numbers are still current

## 10. Recommended human decisions

The human should make final calls on:

- which grant angle to emphasize
- whether to use company, product, or program as primary applicant identity
- whether a risky but strong claim is worth keeping
- whether to narrow the project scope to increase plausibility
