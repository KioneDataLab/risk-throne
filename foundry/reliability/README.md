# System Reliability Pattern

**Adapted from**: Customer Churn Prediction (Marketing)
**Original Purpose**: Predicting which customers will leave and when
**UURF Adaptation**: Predicting which systems will fail and when
**Status**: 🔄 **ALPHA** (v0.8.0)

## The Plundering

### What We Took
From customer retention analytics, we plundered:
- **Survival analysis techniques** that model time-to-event
- **Feature importance analysis** for prediction interpretability
- **Intervention timing optimization** (when to act for maximum impact)
- **Cohort analysis frameworks** for comparing system groups

### What We Changed
- **Customer attributes** → **System characteristics** (age, complexity, dependencies)
- **Churn probability** → **Failure probability**
- **Customer lifetime value** → **System business impact**
- **Retention campaigns** → **Proactive maintenance schedules**
- **Win-back strategies** → **System recovery procedures**

## Usage

### Basic Failure Prediction
```python
from foundry.reliability.system_failure_predictor import SystemFailurePredictor

# Create predictor
predictor = SystemFailurePredictor()

# Assess a system
system_features = {
    "system_age_days": 450,
    "update_frequency_days": 30,
    "complexity_score": 0.75,
    "dependency_count": 23,
    "previous_failures": 2,
    "team_size": 5,
    "monitoring_coverage": 0.8
}

result = predictor.predict_failure(system_features, horizon_days=30)

print(f"30-day failure probability: {result['failure_probability']:.1%}")
print(f"Expected failure in: {result['expected_time_to_failure']} days")
print(f"Key risk factors: {result['key_risk_factors']}")
```

### Maintenance Scheduling
```python
class ProactiveMaintenanceScheduler:
    def __init__(self):
        self.predictor = SystemFailurePredictor()
    
    def schedule_maintenance(self, systems):
        recommendations = []
        
        for system in systems:
            prediction = self.predictor.predict_failure(system.features)
            
            if prediction['failure_probability'] > 0.7:
                # High risk - schedule immediately
                recommendations.append({
                    'system': system.name,
                    'action': 'IMMEDIATE_MAINTENANCE',
                    'reason': f"Failure probability: {prediction['failure_probability']:.1%}",
                    'priority': 'CRITICAL'
                })
            elif prediction['failure_probability'] > 0.4:
                # Moderate risk - schedule within prediction window
                recommendations.append({
                    'system': system.name,
                    'action': 'SCHEDULE_MAINTENANCE',
                    'timeline': f"Within {prediction['expected_time_to_failure']} days",
                    'priority': 'HIGH'
                })
        
        return recommendations
```

## Key Features

### 1. Survival Analysis
```python
# Uses Cox Proportional Hazards model adapted for systems:
h(t|X) = h₀(t) × exp(β₁X₁ + β₂X₂ + ... + βₖXₖ)

# Where:
# h(t|X): Failure hazard at time t given features X
# h₀(t): Baseline hazard (industry/system-type specific)
# βᵢ: Learned weights for each feature
# Xᵢ: System features (age, complexity, etc.)
```

### 2. Feature Importance Analysis
Identifies which **system characteristics most influence failure risk**:
- **Age effects**: How failure probability changes with system age
- **Complexity penalty**: Risk increase per unit of complexity
- **Dependency multiplier**: How dependencies amplify other risks
- **Team size protection**: How team resources reduce failure risk

### 3. Time-to-Failure Estimation
```python
# Estimates not just IF but WHEN:
expected_ttf = ∫₀^∞ S(t) dt

# Where S(t) is survival function:
S(t) = P(T > t) = exp(-∫₀^t h(u) du)
```

### 4. Intervention Optimization
```python
# Calculates optimal maintenance timing:
optimal_time = argmax_t [ impact(t) - cost(t) ]

# Where:
# impact(t): Business impact of preventing failure at time t
# cost(t): Cost of maintenance at time t (including downtime)
```

## Mathematical Foundation

### Core Algorithm
Adapts **Random Survival Forests** for system reliability:
```text
For each tree in forest:
    1. Split nodes on features that maximize survival difference
    2. Grow tree until terminal nodes have homogeneous survival
    3. Predict survival curve as average of terminal node curves

Final prediction = Ensemble average of all trees
```

### Confidence Intervals
Uses **bootstrap aggregation** to estimate uncertainty:
- Train multiple models on bootstrap samples
- Calculate prediction variance across models
- Provide confidence intervals for all predictions

## When to Use This Pattern

### Use When:
- You **manage a portfolio** of similar systems
- You have **historical failure data** for those systems
- You need to **prioritize maintenance resources**
- You want to move from **reactive to proactive maintenance**
- You need to **quantify reliability improvement** from interventions

### Don't Use When:
- You have **no historical failure data**
- Your systems are **completely unique** (no comparable systems)
- You need **real-time failure detection** (use monitoring instead)
- Failure events are **extremely rare** (<1% annual failure rate)

## Performance Characteristics
- **Training Complexity**: O(n × m × log n) where n=samples, m=features
- **Prediction Speed**: Fast once trained (O(log n) per prediction)
- **Memory Usage**: Moderate (stores ensemble of trees)
- **Accuracy**: High with sufficient failure events (>50 events recommended)

## UURF Integration

### System Type Specific Models
Different baseline hazards for:
- **Digital systems**: Often follow bathtub curve (high infant mortality, then stable)
- **Socio-technical systems**: May have organizational cycle patterns
- **Autonomous systems**: May show learning curve improvements
- **Embedded IoT**: Often have hardware wear-out patterns

### Failure Mode Analysis
Can predict not just failure, but failure type:
- **Technical failures**: Correlate with age, complexity, dependencies
- **Governance failures**: Correlate with team changes, documentation age
- **Information failures**: Correlate with data freshness, validation frequency

## Related Patterns
- **Risk Score Transformation**: Provides feature data for this model
- **Trend Decomposition**: Analyzes reliability trends over time
- **Systemic Dependency**: Models failure propagation between systems
- **Risk Intelligence**: Incorporates external reliability benchmarks

## Contributing
This pattern welcomes improvements in:
- Additional survival analysis methods (DeepSurv, etc.)
- Domain-specific baseline hazard functions
- Integration with monitoring and ticketing systems
- Better handling of censored data (systems still operational)
**Note**: Like churn prediction, this pattern requires both failure events and non-failure data. Document both successes and failures for best results.