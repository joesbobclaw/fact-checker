# Fact-Checker

An agentic fact-checking system that scans content for factual claims and verifies them independently.

## Vision

Build a modular fact-checking pipeline that could:
- Self-check AI assistant outputs for hallucinations
- Verify claims in news articles (Newspack application)
- Provide confidence scores and source citations
- Track hallucination rates over time

## Architecture

Two discrete processes with separate contexts:

```
┌─────────────────────────────────────────────────────────────┐
│                     CONTENT INPUT                            │
│            (AI response, article, transcript)                │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              PROCESS 1: CLAIM EXTRACTOR                      │
│                                                              │
│  - Scans content for factual claims                          │
│  - Identifies: dates, numbers, names, events, quotes         │
│  - Assigns checkworthiness score (0-1)                       │
│  - Outputs structured claim objects                          │
│                                                              │
│  Model: [configurable] Context: isolated                     │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
              ┌───────────────────────┐
              │    CLAIM QUEUE        │
              │                       │
              │ { claim, source,      │
              │   checkworthiness,    │
              │   context }           │
              └───────────┬───────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              PROCESS 2: FACT VERIFIER                        │
│                                                              │
│  - Takes claim + context                                     │
│  - Searches web for corroborating/contradicting evidence     │
│  - Cross-references multiple sources                         │
│  - Returns verdict: verified | disputed | unverifiable       │
│  - Includes sources and confidence score                     │
│                                                              │
│  Model: [configurable] Context: isolated                     │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    RESULTS DATABASE                          │
│                                                              │
│  - Stores all claims and verdicts                            │
│  - Tracks accuracy over time                                 │
│  - Powers dashboard and reporting                            │
└─────────────────────────────────────────────────────────────┘
```

## Why Two Processes?

1. **Separation of concerns** — Extraction and verification are different skills
2. **Model flexibility** — Could use fast model for extraction, thorough model for verification
3. **Context isolation** — Verifier doesn't have access to original context (reduces bias)
4. **Scalability** — Can parallelize verification across multiple claims
5. **Auditability** — Clear handoff points for debugging

## Claim Schema

```json
{
  "id": "uuid",
  "claim": "The population of Denver is 715,000",
  "source": {
    "type": "ai_response | article | transcript",
    "sessionId": "...",
    "timestamp": "...",
    "context": "surrounding text"
  },
  "extraction": {
    "checkworthiness": 0.85,
    "category": "statistic | date | quote | event | attribution",
    "entities": ["Denver", "population"]
  },
  "verification": {
    "status": "verified | disputed | unverifiable | pending",
    "confidence": 0.92,
    "sources": [
      { "url": "...", "excerpt": "...", "agrees": true }
    ],
    "explanation": "...",
    "verifiedAt": "..."
  }
}
```

## Newspack Application

### The Business Insight

> "The evals for AI tools is the actual product Newspack can charge for. AI headline writers and article summary generators are easy. But evaluating them for accuracy, quality, and IMPACT is our fulcrum." — Joe, 2026-02-08

AI generators are commoditized. The **evaluation layer** is the moat:

| Layer | Commodity? | Value |
|-------|-----------|-------|
| AI headline writer | ✅ Everyone has one | Low |
| AI summarizer | ✅ Everyone has one | Low |
| **Accuracy eval** | ❌ Hard to build | High |
| **Quality eval** | ❌ Subjective, needs training | High |
| **Impact prediction** | ❌ Needs newsroom data | Very High |

### Product Vision

```
[Any AI Generator] → [Newspack Eval Platform] → [Human Editor] → [Publish]
                              ↑
                      This is the product
```

Newspack doesn't need to build AI writers. Newspack builds the **trust layer** that sits between AI and publish.

### Eval Dimensions

1. **Accuracy** — Is it factually correct? (This project)
2. **Quality** — Is it well-written? On-brand? Appropriate tone?
3. **Impact** — Will it drive engagement? SEO-optimized? Click-worthy?
4. **Feedback** — Did it actually perform? Learn from outcomes.

### For Publishers

- **Pre-publish check** — Scan AI-generated content before publishing
- **Archive audit** — Verify claims in existing content
- **Source tracking** — Ensure all facts have citations
- **Correction workflow** — Flag disputed claims for editor review
- **Performance correlation** — Which AI outputs performed best?

## Metrics Dashboard

Track over time:
- Total claims checked
- Verification rate (% verified vs disputed vs unverifiable)
- Hallucination rate (for AI content)
- Response time
- Model comparison (if testing different models)

## Status

🚧 **In Development**

See [PROGRESS.md](PROGRESS.md) for current status.
