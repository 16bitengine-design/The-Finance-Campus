# Implementation status and release boundaries

Last reviewed: 2026-12-15

This document distinguishes committed code from integrations that have been exercised successfully. A workflow file, configuration flag or passing unit test is not proof that a complete production or external integration works.

## Official production identity

The sole visual standard is the colourful 2D cartoon explainer in docs/BRIGHT_2D_CARTOON_VISUAL_SYSTEM.md. Remotion is the sole production renderer and FinanceCampusNarratedProduction is the only registered composition. Kokoro is the required narration engine. The production pipeline exports a manifest from the storyboard after Kokoro timing is available.

The production path is locked to the approved Remotion composition and official visual contract. YouTube and TikTok publishing remain disabled until the complete rendered output has been inspected and approved.

## Implemented capabilities

| Capability | Status | Boundary |
|---|---|---|
| Brand, project and disclaimer configuration | Implemented | Still requires content and release review. |
| Topic library and duplicate protection | Implemented | Candidate claims require reliable source verification. |
| Research and script validation | Implemented in code | Does not replace claim-by-claim editorial fact-checking. |
| Storyboard generation and validation | Implemented | Automatic choreography still requires quality review against the narration. |
| Kokoro narration integration | Implemented in code | The full real-model production run must pass and its audio must be reviewed. |
| Remotion manifest generation | Implemented | Must be verified against complete production renders. |
| Remotion production composition | Implemented | Technical tests do not establish the target visual quality. |
| Character and prop animation primitives | Implemented | Complex scene choreography and visual variety require further development and review. |
| Media, caption and disclaimer checks | Implemented | Automated checks do not replace visual inspection. |
| Asset provenance and commercial-rights checks | Implemented | Final human rights review remains required. |
| Buffer publishing and verification workflows | Implemented in code | Live account access and public posting must be proven before activation. |

## Not yet release-approved

- A complete end-to-end video that has passed both automated checks and visual/audio review against the official style.
- Semantic visual QC proving every scene accurately explains its narration.
- A verified live Buffer scheduling and publication run.
- Fully unattended production and recovery under real operating conditions.
- Public publication verification and notification behavior under real connected accounts.

## Release controls

- Keep platform publishing disabled until the complete production pipeline and visual standard are approved.
- Do not count a render, upload acceptance or platform processing state as publication.
- Count a video as published only after its public URL is accessible and verified.
- Use safe retries and a persistent duplicate-prevention ledger.
- Keep credentials in environment variables or GitHub Secrets.
