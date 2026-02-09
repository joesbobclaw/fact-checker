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

For news publishers:
- **Pre-publish check** — Scan articles before publishing
- **Archive audit** — Verify claims in existing content
- **Source tracking** — Ensure all facts have citations
- **Correction workflow** — Flag disputed claims for editor review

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
