# Fact-Checker Progress

## Project Status: 🚧 Design Phase

### Milestones

- [x] Initial concept (Dean's idea, 2026-02-08)
- [x] Architecture design (two-process model)
- [x] Project documentation
- [ ] Claim extractor v1
- [ ] Fact verifier v1
- [ ] Results database/storage
- [ ] Mission Control integration
- [ ] Testing with real AI outputs
- [ ] Hallucination tracking dashboard

### Current Sprint

**Goal:** Build MVP that can check claims from Bob's responses

**Tasks:**
- [ ] Define claim extraction prompts
- [ ] Define verification prompts
- [ ] Set up data storage (JSON files initially, DB later)
- [ ] Create OpenClaw skill for fact-checking
- [ ] Add Mission Control page for tracking

### Decision Log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-02-08 | Two separate processes | Separation of concerns, model flexibility, context isolation |
| 2026-02-08 | Start with JSON storage | Simple, can migrate to DB later |
| 2026-02-08 | Target Bob's outputs first | Dogfooding - check ourselves before checking others |

### Experiments to Run

1. **Baseline hallucination rate** — Run fact-checker on 100 Bob responses, measure dispute rate
2. **Model comparison** — Same claims through Opus vs Sonnet, compare extraction quality
3. **Checkworthiness calibration** — Which claims are worth checking? Tune threshold.

### Hypothesis to Test

> "Hallucinations are far less of a problem these days" — Joe, 2026-02-08

**Test:** Run fact-checker on Bob's outputs for 1 week, measure:
- % of claims that can be verified
- % of claims that are disputed
- Types of claims most likely to be wrong
- Comparison to published hallucination benchmarks

### Open Questions

1. What triggers a check? (All claims? High-stakes only? Random sample?)
2. How to handle claims that are unverifiable (opinion, prediction, etc.)?
3. How to surface corrections without being annoying?
4. What's the acceptable latency for real-time checking?

### Resources

- [Anthropic Hallucination Research](https://www.anthropic.com/research)
- [Google Fact Check Tools API](https://toolbox.google.com/factcheck/apis)
- [ClaimBuster (academic)](https://idir.uta.edu/claimbuster/)

---

*Last updated: 2026-02-08*
