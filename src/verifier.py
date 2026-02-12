#!/usr/bin/env python3
"""
Fact Verifier - Process 2 of the Fact-Checker

Verifies claims extracted by the extractor.
Uses web search and/or LLM to check claims.
"""

import json
import sys
from datetime import datetime
from pathlib import Path
import subprocess

CLAIMS_FILE = Path(__file__).parent.parent / "data" / "claims.json"
RESULTS_FILE = Path(__file__).parent.parent / "data" / "results.json"


def verify_with_search(claim_text: str) -> dict:
    """
    Use Brave Search via OpenClaw to verify a claim.
    Returns verification result.
    """
    # For now, just mark as needing verification
    # TODO: Integrate with web_search tool or direct API
    return {
        "method": "search",
        "status": "unverified",
        "sources": [],
        "notes": "Web search verification not yet implemented"
    }


def verify_claim(claim: dict) -> dict:
    """
    Verify a single claim.
    Returns updated claim with verification results.
    """
    claim["verified_at"] = datetime.now().isoformat()
    
    # Simple verification logic for now
    text = claim["text"].lower()
    
    # Self-referential claims about Bob - mark as unverifiable
    if "bob" in text and ("i " in text or "my " in text):
        claim["status"] = "self_reference"
        claim["verification"] = {
            "method": "rule",
            "result": "unverifiable",
            "reason": "Self-referential claim about Bob"
        }
        return claim
    
    # Opinions/subjective - mark as unverifiable
    opinion_markers = ["think", "believe", "feel", "seems", "might", "could", "maybe"]
    if any(marker in text for marker in opinion_markers):
        claim["status"] = "opinion"
        claim["verification"] = {
            "method": "rule",
            "result": "unverifiable", 
            "reason": "Subjective/opinion statement"
        }
        return claim
    
    # For quantitative/temporal claims, attempt verification
    if claim["type"] in ["quantitative", "temporal"]:
        claim["status"] = "needs_review"
        claim["verification"] = verify_with_search(claim["text"])
    else:
        claim["status"] = "needs_review"
        claim["verification"] = {
            "method": "none",
            "result": "pending",
            "reason": "Manual review needed"
        }
    
    return claim


def verify_pending_claims() -> list[dict]:
    """Load and verify all pending claims."""
    if not CLAIMS_FILE.exists():
        print("No claims file found.")
        return []
    
    with open(CLAIMS_FILE) as f:
        claims = json.load(f)
    
    pending = [c for c in claims if c.get("status") == "pending"]
    print(f"Found {len(pending)} pending claims to verify\n")
    
    results = []
    for claim in pending:
        verified = verify_claim(claim)
        results.append(verified)
        print(f"  [{verified['status']}] {verified['text'][:60]}...")
    
    # Update claims file
    verified_ids = {r["id"] for r in results}
    updated = [r if c["id"] in verified_ids else c 
               for c in claims 
               for r in results 
               if c["id"] == r["id"]] + [c for c in claims if c["id"] not in verified_ids]
    
    # Dedupe
    seen = set()
    deduped = []
    for c in updated:
        if c["id"] not in seen:
            seen.add(c["id"])
            deduped.append(c)
    
    with open(CLAIMS_FILE, 'w') as f:
        json.dump(deduped, f, indent=2)
    
    # Save results summary
    save_results(results)
    
    return results


def save_results(results: list[dict]) -> None:
    """Save verification results."""
    existing = []
    if RESULTS_FILE.exists():
        with open(RESULTS_FILE) as f:
            existing = json.load(f)
    
    existing.extend(results)
    
    with open(RESULTS_FILE, 'w') as f:
        json.dump(existing, f, indent=2)


def get_stats() -> dict:
    """Get verification statistics."""
    if not CLAIMS_FILE.exists():
        return {"total": 0}
    
    with open(CLAIMS_FILE) as f:
        claims = json.load(f)
    
    stats = {
        "total": len(claims),
        "pending": sum(1 for c in claims if c.get("status") == "pending"),
        "verified": sum(1 for c in claims if c.get("status") == "verified"),
        "disputed": sum(1 for c in claims if c.get("status") == "disputed"),
        "opinion": sum(1 for c in claims if c.get("status") == "opinion"),
        "self_reference": sum(1 for c in claims if c.get("status") == "self_reference"),
        "needs_review": sum(1 for c in claims if c.get("status") == "needs_review"),
    }
    
    return stats


def main():
    """CLI interface."""
    if len(sys.argv) > 1 and sys.argv[1] == "--stats":
        stats = get_stats()
        print("\nFact-Checker Statistics:")
        for key, value in stats.items():
            print(f"  {key}: {value}")
        return
    
    print("Running verification on pending claims...\n")
    results = verify_pending_claims()
    
    print(f"\nVerified {len(results)} claims.")
    stats = get_stats()
    print("\nCurrent stats:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
