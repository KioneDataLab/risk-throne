# API Documentation

## Overview
This directory contains technical documentation for integrating Risk-Throne components into other systems and workflows.

## API Philosophy
Our APIs are designed to be:
- **Structured**: Consistent patterns across all instruments
- **Teachful**: Errors that guide toward understanding, not just failure
- **Gradual**: Simple interfaces that reveal complexity as needed
- **Auditable**: Clear logging and traceability

## Documentation Structure

### Integration Guides
- **INTEGRATION_GUIDE.md**: Practical patterns for common integration scenarios
- How to incorporate instruments into existing workflows
- Example architectures and deployment patterns

### API References (coming soon)
- Detailed specifications for each instrument
- Parameter documentation and type signatures
- Error codes and handling strategies

### Examples (coming soon)
- Complete working examples for common use cases
- Sample configurations and deployment scripts
- Integration with popular frameworks and platforms

## Quick Start Integration Patterns

### Pattern 1: Incident Classification Pipeline
```python
from instruments.sceptre.classifier import classify_incident

def your_incident_handler(description):
    # First, force UURF classification
    categories = classify_incident(description)
    
    # Then apply your business logic
    if "adversarial" in categories["failure_modes"]:
        trigger_security_protocol()
    elif "governance" in categories["failure_modes"]:
        escalate_to_compliance()
```

### Pattern 2: Risk-Aware Feature Flags
```python
from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment

class RiskAwareFeature:
    def should_enable(self, system_data):
        risk = TechnologyRiskAssessment().assess(system_data)
        return risk["score"] < 0.7  # Only if below threshold
```

## Integration Considerations

### Authentication & Access
**Currently**: Open access for all instruments (subject to change)
**Future**: Tiered access based on contribution and use case

### Rate Limiting
- **Default**: 1 request per 3 seconds per domain
- Configurable via environment variables
- Respectful caching encouraged

### Error Handling
All instruments return structured errors that:
1. Identify the problem clearly
2. Suggest corrective action
3. Maintain audit trails
4. Preserve user privacy

## Best Practices
1. **Classify First**: Always run incidents through The Sceptre before other analysis
2. **Cache Thoughtfully**: Risk data changes slowly—cache aggressively
3. **Log Everything**: The audit trail is as important as the analysis
4. **Think, Then Request**: These tools reward deliberate use
5. **Start Small**: Integrate one instrument thoroughly before adding others

## Getting Help
- Open an issue for integration questions
- Review existing case studies for real-world examples
- Study the pattern documentation to understand underlying concepts