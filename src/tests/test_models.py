import pytest
from pydantic import ValidationError
from src.models.verdict import Verdict, RiskTier, ThreatType, RAGPassage

def test_valid_verdict():
    passage = RAGPassage(
        document_id="doc1",
        source="pdrm",
        passage_text="Scam alert",
        relevance_score=0.9
    )
    
    verdict = Verdict(
        threat_type=ThreatType.PHISHING,
        risk_score=85,
        tier=RiskTier.HIGH,
        explanation="High risk of phishing detected.",
        confidence=0.95,
        cited_sources=["doc1"],
        reasoning_trace="AI analysis complete.",
        rag_passages_used=[passage],
        model_used="gemini-2.5-flash",
        processing_ms=150
    )
    
    assert verdict.risk_score == 85
    assert verdict.tier == RiskTier.HIGH

def test_invalid_risk_score():
    with pytest.raises(ValidationError):
        Verdict(
            threat_type=ThreatType.PHISHING,
            risk_score=101,  # Invalid: > 100
            tier=RiskTier.HIGH,
            explanation="Test",
            confidence=0.5,
            cited_sources=[],
            reasoning_trace="Test",
            rag_passages_used=[],
            model_used="test",
            processing_ms=10
        )

def test_invalid_confidence():
    with pytest.raises(ValidationError):
        Verdict(
            threat_type=ThreatType.PHISHING,
            risk_score=50,
            tier=RiskTier.MEDIUM,
            explanation="Test",
            confidence=1.2,  # Invalid: > 1.0
            cited_sources=[],
            reasoning_trace="Test",
            rag_passages_used=[],
            model_used="test",
            processing_ms=10
        )
