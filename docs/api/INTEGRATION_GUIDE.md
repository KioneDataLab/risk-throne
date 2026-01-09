# Risk-Throne Integration Guide

## Philosophy
These tools are meant to be integrated into decision workflows, not used in isolation.
They provide structure—your systems provide context.

## Integration Patterns

### Pattern 1: Incident Classification Pipeline
Your Systems → Sceptre Classifier → Categorized Incident → Your Workflow

**Example:**
```python
from instruments.sceptre.classifier import classify_incident

def handle_incident(incident_description):
    # First, force UURF classification
    uurfcategories = classify_incident(incident_description)
    
    # Then process with your business logic
    if "adversarial" in uurfcategories["failure_modes"]:
        trigger_security_response()
    elif "governance" in uurfcategories["failure_modes"]:
        escalate_to_compliance()
```

### Pattern 2: Risk-Aware Feature Flags

```python
from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment

class RiskAwareFeature:
    def __init__(self):
        self.risk_scorer = TechnologyRiskAssessment()
    
    def should_enable(self, system_data):
        risk_score = self.risk_scorer.assess(system_data)
        
        # Use UURF thresholds for decisions
        if risk_score > 0.7:
            return False, "Risk score too high"
        elif risk_score > 0.4:
            return True, "Enable with monitoring"
        else:
            return True, "Safe to enable"
```

### Pattern 3: Systemic Risk Dashboard
```python
from core.intelligence.risk_intelligence_gatherer import RiskIntelligenceGatherer
from foundry.systems.systemic_risk_mapper import SystemicRiskMapper

class RiskDashboard:
    def __init__(self):
        self.intelligence = RiskIntelligenceGatherer()
        self.mapper = SystemicRiskMapper()
    
    def update_dashboard(self):
        # Get real-time risk intelligence
        domains = ["ai_governance", "crypto_security", "quantum_crypto"]
        for domain in domains:
            risk_data = self.intelligence.get_risk_intelligence(domain)
            # Update visualization
            
        # Map systemic dependencies
        dependency_risk = self.mapper.calculate_risk_concentration()
        # Update network visualization
```

## Authentication & Access
(Placeholder for when you implement access control)

## Rate Limiting
All instruments respect rate limits to prevent abuse:
- **Default**: 1 request per 3 seconds per domain
- Configurable via rate_limit_delay parameter

## Caching Strategy
- **Memory cache**: First-level, per-session
- **Disk cache**: 24-hour TTL, per instrument
- **Invalidation**: Manual clear or TTL-based

## Error Handling
```python
try:
    result = instrument.analyze(data)
except UURFValidationError as e:
    # Input doesn't match taxonomy
    logger.error(f"Taxonomy violation: {e}")
    return {"error": "Learn the taxonomy first"}
except UURFRateLimitError as e:
    # Too many requests
    logger.warning(f"Rate limited: {e}")
    return {"error": "Slow down, think more"}
except Exception as e:
    # Unexpected error
    logger.critical(f"System error: {e}")
    return {"error": "Instrument failure"}
```

## Best Practices
1. **Classify First**: Always run through Sceptre before other analysis
2. **Cache Aggressively**: Risk data changes slowly, respect rate limits
3. **Think, Then Request**: These tools encourage deliberate use
4. **Log Everything**: The audit trail is as important as the analysis
	
