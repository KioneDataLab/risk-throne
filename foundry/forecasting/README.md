# Trend Decomposition Pattern

**Adapted from**: Sales Forecasting Models (Business)
**Original Purpose**: Predicting revenue trends and seasonal patterns
**UURF Adaptation**: Technology risk trend prediction and anomaly detection
**Status**: 🔄 **BETA** (v0.9.0)

## The Plundering

### What We Took
From business forecasting, we plundered:
- **Time series decomposition** (trend + seasonality + residuals)
- **Forecast confidence intervals** that quantify prediction uncertainty
- **Anomaly detection** in temporal patterns
- **Multiple horizon forecasting** (short, medium, long-term)

### What We Changed
- **Revenue data** → **Risk metric data** (incident frequency, severity scores)
- **Sales seasonality** → **Risk cyclicality** (quarterly reporting cycles, industry events)
- **Demand forecasting** → **Risk probability forecasting**
- **Inventory optimization** → **Mitigation resource planning**

## Usage

### Basic Trend Analysis
```python
from foundry.forecasting.risk_trend_predictor import RiskTrendPredictor

# Create predictor
predictor = RiskTrendPredictor()

# Analyze historical risk data
historical_data = {
    '2024-01': 0.45,
    '2024-02': 0.52,
    '2024-03': 0.48,
    # ... monthly risk scores
}

result = predictor.analyze_trends(historical_data, forecast_periods=6)

print(f"Current trend: {result['trend_direction']}")
print(f"30-day forecast: {result['30_day_forecast']}")
print(f"Confidence: {result['confidence']}")
```

### Real-time Monitoring Integration
```python
class RiskDashboard:
    def __init__(self):
        self.predictor = RiskTrendPredictor()
        self.historical_window = 90  # days
    
    def update_risk_alert(self, new_risk_score):
        # Add to historical data
        self.historical_data.append(new_risk_score)
        
        # Keep only recent window
        if len(self.historical_data) > self.historical_window:
            self.historical_data = self.historical_data[-self.historical_window:]
        
        # Detect anomalies
        analysis = self.predictor.analyze_trends(self.historical_data)
        
        if analysis['anomaly_detected']:
            trigger_alert(f"Risk anomaly detected: {analysis['anomaly_reason']}")
```

## Key Features

### 1. Triple Decomposition
```python
# Separates risk metrics into:
risk_metric = trend_component + seasonal_component + residual_component

# Where:
# - Trend: Long-term direction (increasing/decreasing risk)
# - Seasonal: Repeating patterns (quarterly reports, industry cycles)
# - Residual: Unexplained variation (potential anomalies)
```

### 2. Multi-horizon Forecasting
- 7-day forecast: For operational response planning
- 30-day forecast: For tactical resource allocation
- 90-day forecast: For strategic planning
- Custom horizons: Adaptable to organizational rhythms

### 3. Anomaly Detection
```python
# Flags unusual patterns:
if residual_component > 2 * std_dev:
    return "Statistical anomaly detected"
elif trend_change > threshold:
    return "Significant trend shift detected"
elif seasonal_disruption:
    return "Expected pattern broken"
```

### 4. Confidence Quantification
- Model confidence: Based on data quality and history length
- Forecast confidence: Widening intervals for longer horizons
- Anomaly confidence: Statistical significance of deviations

## Mathematical Foundation

### Core Algorithm
Adapts **Holt-Winters exponential** smoothing for risk metrics:
```text
Level:     L_t = α × Y_t + (1-α) × (L_{t-1} + T_{t-1})
Trend:     T_t = β × (L_t - L_{t-1}) + (1-β) × T_{t-1}
Seasonal:  S_t = γ × (Y_t - L_t) + (1-γ) × S_{t-p}

Forecast:  F_{t+h} = L_t + h × T_t + S_{t+h-p}
```
Where:
- α, β, γ are smoothing parameters (optimized for risk data)
- p is seasonal period (e.g., 12 for monthly annual patterns)
- h is forecast horizon

### Anomaly Detection
Uses modified z-score method adapted for risk metrics:
```text
M_i = 0.6745 × (x_i - median(x)) / MAD
```
Where **MAD is median absolute deviation**, robust to outliers.

## When to Use This Pattern

### Use When:
- You have **historical risk data** (scores, incident counts, severity)
- You need to **predict risk escalations** before they occur
- You want to **identify seasonal risk patterns**
- You need to **detect anomalies** in risk metrics
- You're planning **resource allocation** for risk mitigation

### Don't Use When: 
- You have **no historical data** (use scoring instead)
- You need **instantaneous risk assessment** (this is predictive)
- Your risk patterns are **completely novel/unprecedented**
- You have **irregular/sparse data points**

## Performance Characteristics
- **Time Complexity**: O(n log n) for decomposition, O(1) for updates
- **Memory Usage**: Moderate (stores historical window)
- **Accuracy**: High with sufficient historical data (>30 points)
- **Update Speed**: Fast incremental updates once initialized

## UURF Integration

### System Type Considerations
- **Digital systems**: May show rapid trend changes
- **Socio-technical systems**: Often show seasonal patterns
- **Autonomous systems**: May have learning curve patterns
- **Hybrid systems**: Complex interactions may create novel patterns

### Failure Mode Forecasting
The predictor can be tuned for specific failure modes:
- **Technical failures**: Often follow system age/load patterns
- **Governance failures**: May correlate with regulatory cycles
- **Adversarial failures**: May show attack campaign patterns

## Related Patterns
- **Risk Score Transformation**: Provides the data this pattern analyzes
- **System Reliability**: Uses trend predictions for failure forecasting
- **Systemic Dependency**: Analyzes trend propagation through systems
- **Risk Intelligence**: Provides external data for trend context

## Contributing
This pattern welcomes improvements in:
- Additional decomposition algorithms (STL, Prophet adaptations)
- Better handling of sparse or irregular data
- Domain-specific seasonal pattern libraries
- Integration with real-time monitoring systems
**Note**: Like sales forecasting, risk trend prediction improves with consistent, high-quality data. Establish measurement practices first.