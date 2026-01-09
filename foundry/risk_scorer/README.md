# Risk Score Transformation Pattern

**Adapted from**: Credit Risk Prediction Models (Finance)
**Original Purpose**: Predicting loan defaults and creditworthiness
**UURF Adaptation**: Technology risk assessment and scoring
**Status**: ✅ **STABLE** (v1.0.0)

## The Plundering

### What We Took
From decades of credit risk research, we plundered:
- **Feature engineering frameworks** that transform raw data into predictive features
- **Probability calibration techniques** that ensure scores represent real probabilities
- **Confidence interval construction** that quantifies uncertainty in predictions
- **Risk banding methodologies** that translate continuous scores into actionable categories

### What We Changed
- **Applicant characteristics** → **System attributes** (complexity, scale, dependencies)
- **Credit history** → **Incident history** (past failures and mitigations)
- **Default probability** → **Failure probability** (technical and systemic)
- **Financial impact** → **Business impact** (downtime, reputation, regulatory)

## Usage

### Basic Scoring
```python
from foundry.risk_scorer.unrf_risk_assessment import TechnologyRiskAssessment

# Create assessor
scorer = TechnologyRiskAssessment()

# Assess a system
result = scorer.assess_system({
    "system_complexity": 75,
    "user_scale": 50000,
    "dependency_count": 45,
    "incident_history": 2,
    "team_experience": 3.5
})

print(f"Risk Score: {result['risk_score']}/1.0")
print(f"Risk Band: {result['risk_band']}")
```

## Key Features

### 1. Feature Engineering Pipeline
```python
# Adapts financial risk features to technology risk:
- Income stability → System update frequency
- Debt-to-income ratio → Dependency-to-complexity ratio  
- Credit utilization → Resource utilization
- Payment history → Incident response history
```

### 2. Calibrated Probability Scoring
- **Mathematically sound**: Scores represent actual failure probabilities
- **Well-calibrated**: A score of 0.7 means 70% probability of significant issues
- **Comparable**: Scores can be compared across different system types

### 3. Actionable Risk Bands

| Band      | Score Range | Recommended Action               |
|-----------|-------------|-----------------------------------|
| LOW       | 0.0 - 0.3   | Continue standard monitoring      |
| MEDIUM    | 0.3 - 0.6   | Enhanced monitoring recommended   |
| HIGH      | 0.6 - 0.8   | Immediate assessment required     |
| CRITICAL  | 0.8 - 1.0   | Active intervention needed       |

### 4. UURF Integration
Automatically infers:
- System types from feature patterns
- Failure modes most likely to manifest  
- Impact domains based on scale and dependencies

## Mathematical Foundation

### Core Algorithm
The scoring engine uses a **weighted ensemble approach** adapted from credit scoring:
```text
Final Score = Σ(Feature_Weight × Feature_Normalized_Value) / Σ(Feature_Weights)
```
Where:
- Features are normalized to 0-1 scale
- Weights sum to 1.0
- Each feature has domain-specific normalization logic

### Confidence Calculation
```python
confidence = f(
    feature_completeness,    # How many features provided
    data_quality,            # Reasonableness of feature values  
    historical_accuracy      # Model performance on similar systems
)
```

## When to Use This Pattern

### Use When:
- You need **quantitative risk comparison** between systems
- You require **threshold-based decision making** (e.g., "block if score > 0.7")
- You want to **track risk evolution over time**
- You need to **prioritize remediation efforts** across a portfolio

### Don't Use When:
- You only need **qualitative assessment** (use classification instead)
- You lack **system attribute data** (gather data first)
- You need **real-time scoring** (this is batch-oriented)
- You're assessing **novel system types** with no historical data

## Performance Characteristics
- **Time Complexity**: O(n) where n = number of features
- **Memory Usage**: Low (stores only weights and configurations)
- **Accuracy**: High for systems with complete feature data
- **Scalability**: Scales to thousands of systems with linear growth

## Related Patterns
- **Classification Constraint**: Use first to categorize systems
- **Trend Decomposition**: Use after to analyze score trends over time
- **System Reliability**: Use for failure prediction within scored systems
- **Systemic Dependency**: Use to understand risk propagation between scored systems

## Contributing
This pattern welcomes improvements in:
- Additional feature engineering techniques
- Better normalization methods for novel system types
- Performance optimizations for large-scale scoring
- Integration examples with specific monitoring tools

**Note**: Like credit scoring, this pattern improves with more data. Document edge cases and contribute them to improve the collective model.
