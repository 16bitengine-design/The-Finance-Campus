# The Finance Campus — Topic Replenishment System

## Operating schedule

- GitHub Actions refreshes the topic library weekly on Monday at 05:30 UTC (08:30 East Africa Time).
- The weekly target is at least 20 newly researched, distinct topic records.
- A manual run can request 20–30 topics.
- The workflow writes only to production/topic-library.json and production/reports/topic-refresh-report.json.
- Topic refresh does not trigger script production, video rendering, upload or publishing.

## Curriculum coverage

The curated seed catalogue spans budgeting, saving, debt, banking, investing fundamentals, stocks, bonds, ETFs, compound interest, inflation, insurance, scams and fraud, entrepreneurship, cash flow, retirement planning and financial literacy. Financial psychology remains one category within the wider curriculum, not the editorial agenda for the whole channel.

## Research and acceptance gates

A candidate is added only when:

1. Its stable topic ID and normalized title are not already in the library.
2. Its configured research source is HTTPS on an approved publisher domain.
3. The source returns HTTP 200 and remains on the approved publisher domain after redirects.
4. The source returns extractable page text.
5. At least the configured minimum number of mapped topic keywords are present in that text.
6. The candidate has a complete editorial brief, category, audience, geographic relevance and lifecycle fields.

A reachable PDF without extracted text is rejected. A source reachability/keyword check is evidence of relevance, not proof that every claim in a future script is supported. New records therefore remain source_checked_needs_claim_review; claim-level review is still required before production.

## Duplicate protection

- Stable IDs are derived from each curated blueprint slug.
- IDs and normalized titles are checked against the complete canonical library.
- The workflow validates that the final library has no duplicate IDs or exact normalized titles before committing.
- Existing topic records are retained when the catalogue is updated; their research and production status is not silently reset.

## Safety boundaries

- Topic refresh never creates videos, uploads videos or publishes anything.
- Script-candidate generation is manual-only and reads the same canonical topic library.
- YouTube and TikTok publishing remain disabled until the production pipeline is separately approved.
- Partial refreshes are retained only when they pass source and duplicate checks. The workflow reports when fewer than 20 are available rather than inventing topics to hit the target.

## Reserve monitoring

The seed catalogue currently contains 62 distinct topic blueprints. Every refresh report records the catalogue size, number of unused blueprints, estimated weeks of cover at 20 topics per week, rejected candidates and any catalogue-exhaustion warning. The reserve is finite and must be expanded through additional researched, source-checked topic blueprints before it runs low. The system must never fabricate an endless supply or silently recycle old topics.

## Editorial standards

Research sources supply evidence and factual grounding only. Topic titles, briefs, examples and scripts use original Finance Campus wording. Explain financial concepts in clear, relatable language with practical examples and realistic framing. Balance global financial principles with relevant Ugandan and East African examples, and clearly identify country-specific rules.

## Canonical files

- Topic library: production/topic-library.json
- Weekly workflow: .github/workflows/weekly-topic-replenishment.yml
- Source and duplicate logic: src/finance_campus/research_pipeline.py
- Curated topic catalogue: src/finance_campus/topic_blueprints.py
- Tests: tests/test_topics.py, tests/test_research_pipeline.py
