# THE SCEPTRE - Classification Instrument

> *"First, we must name what we see."*

## Purpose
A deterministic tool that enforces UURF taxonomy on technology incidents. It provides structure before convenience, teaching categorical thinking through constraint.

## Philosophy
- **Forces Classification**: Won't analyze without UURF categories
- **Teaches by Doing**: Users learn taxonomy through forced application  
- **Sets Standards**: Establishes the "right way" to think about technology risk

## Usage
```python
from instruments.sceptre.classifier import classify_incident

# This will frustrate you until you learn our categories
# That's intentional
result = classify_incident("AI trading algorithm exploited due to oracle manipulation")
```

## The UURF Categories It Enforces
### System Types
- Digital
- Hybrid
- Autonomous
- Embedded/IoT
- Socio-Technical

### Failure Modes
- Technical
- Incentive
- Information
- Coordination
- Governance
- Adversarial

## Strategic Value
This tool makes no sense without understanding UURF. It's a gateway instrument—once you understand it, you're ready for the rest of the toolkit.

"What cannot be categorized cannot be governed."