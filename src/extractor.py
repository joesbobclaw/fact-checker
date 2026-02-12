#!/usr/bin/env python3
"""
Claim Extractor - Process 1 of the Fact-Checker

Extracts checkable claims from text input.
Returns structured claims with confidence scores and context.
"""

import json
import sys
from datetime import datetime
from pathlib import Path

# Claims storage
CLAIMS_FILE = Path(__file__).parent.parent / "data" / "claims.json"


def extract_claims_simple(text: str, source: str = "unknown") -> list[dict]:
    """
    Simple rule-based claim extraction.
    Later: Replace with LLM-based extraction.
    
    Looks for statements that:
    - Contain numbers or dates
    - Make assertions about facts
    - Reference named entities
    """
    claims = []
    sentences = text.replace('\n', ' ').split('. ')
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
            
        # Simple heuristics for checkworthy claims
        checkworthy = False
        claim_type = "statement"
        
        # Contains numbers
        if any(char.isdigit() for char in sentence):
            checkworthy = True
            claim_type = "quantitative"
        
        # Contains dates/times
        date_keywords = ['january', 'february', 'march', 'april', 'may', 'june',
                        'july', 'august', 'september', 'october', 'november', 'december',
                        'monday', 'tuesday', 'wednesday', 'thursday', 'friday',
                        'saturday', 'sunday', 'yesterday', 'today', 'tomorrow']
        if any(kw in sentence.lower() for kw in date_keywords):
            checkworthy = True
            claim_type = "temporal"
        
        # Strong assertion words
        assertion_words = ['is', 'was', 'are', 'were', 'has', 'have', 'had',
                          'will', 'always', 'never', 'every', 'all', 'none']
        if any(f' {word} ' in f' {sentence.lower()} ' for word in assertion_words):
            checkworthy = True
        
        if checkworthy and len(sentence) > 20:
            claim = {
                "id": f"claim_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{len(claims)}",
                "text": sentence,
                "source": source,
                "type": claim_type,
                "extracted_at": datetime.now().isoformat(),
                "status": "pending",
                "confidence": 0.6  # Simple extraction = lower confidence
            }
            claims.append(claim)
    
    return claims


def save_claims(claims: list[dict]) -> None:
    """Append claims to storage file."""
    existing = []
    if CLAIMS_FILE.exists():
        with open(CLAIMS_FILE) as f:
            existing = json.load(f)
    
    existing.extend(claims)
    
    with open(CLAIMS_FILE, 'w') as f:
        json.dump(existing, f, indent=2)
    
    print(f"Saved {len(claims)} claims to {CLAIMS_FILE}")


def main():
    """CLI interface for claim extraction."""
    if len(sys.argv) < 2:
        print("Usage: python extractor.py <text_or_file> [source_name]")
        print("       echo 'text' | python extractor.py - [source_name]")
        sys.exit(1)
    
    input_arg = sys.argv[1]
    source = sys.argv[2] if len(sys.argv) > 2 else "cli"
    
    # Handle stdin
    if input_arg == '-':
        text = sys.stdin.read()
    # Handle file
    elif Path(input_arg).exists():
        text = Path(input_arg).read_text()
        source = source if source != "cli" else Path(input_arg).name
    # Handle direct text
    else:
        text = input_arg
    
    claims = extract_claims_simple(text, source)
    
    print(f"\nExtracted {len(claims)} checkworthy claims:\n")
    for claim in claims:
        print(f"  [{claim['type']}] {claim['text'][:80]}...")
    
    if claims:
        save_claims(claims)
    
    return claims


if __name__ == "__main__":
    main()
