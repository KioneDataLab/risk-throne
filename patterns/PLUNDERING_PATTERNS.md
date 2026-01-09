# Plundered Patterns Catalog

## From Credit Risk → Technology Risk Assessment
### Core Patterns:
1. **Feature Engineering Transformation**
   - Original: Financial features (income, debt, credit history)
   - Adapted: Technology features (complexity, scale, history, exposure)
   - Pattern: Categorical → technical risk factor mapping

2. **Risk Band Classification**
   - Original: Credit score bands (Poor, Fair, Good, Excellent)
   - Adapted: UURF risk levels (Low, Medium, High, Critical)
   - Pattern: Threshold-based categorization with action triggers

3. **Probability Calibration**
   - Original: Default probability scoring
   - Adapted: Failure probability scoring
   - Pattern: Statistical confidence intervals for risk predictions

## From Sales Forecasting → Risk Trend Prediction
### Core Patterns:
1. **Seasonality Detection**
   - Original: Sales cycles, holiday effects
   - Adapted: Risk cycles, regulatory announcement effects
   - Pattern: Time-series decomposition for trend/cycle/residual

2. **Volatility Modeling**
   - Original: Sales volatility
   - Adapted: Risk exposure volatility
   - Pattern: GARCH-like variance modeling for uncertainty

3. **Confidence Interval Construction**
   - Original: Sales forecast ranges
   - Adapted: Risk prediction uncertainty bounds
   - Pattern: Bootstrap or parametric interval estimation

## From Customer Churn → System Reliability
### Core Patterns:
1. **Predictive Feature Selection**
   - Original: Customer behavior indicators
   - Adapted: System health indicators
   - Pattern: Random Forest feature importance for root cause identification

2. **Cohort Analysis**
   - Original: Customer segment analysis
   - Adapted: System type analysis
   - Pattern: Group-based performance comparison

3. **Intervention Trigger Design**
   - Original: Customer retention campaign triggers
   - Adapted: System maintenance/replacement triggers
   - Pattern: Threshold-based action systems

## From Supply Chain → Systemic Risk
### Core Patterns:
1. **Buffer Optimization**
   - Original: Safety stock calculation
   - Adapted: Risk buffer calculation
   - Pattern: Cost-service trade-off optimization

2. **Criticality Triage**
   - Original: ABC inventory classification
   - Adapted: Criticality-based resource allocation
   - Pattern: Pareto principle application

3. **Propagation Modeling**
   - Original: Supply chain disruption spread
   - Adapted: Technology failure cascade
   - Pattern: Network effect simulation

## How To Plunder More Patterns
1. **Identify the Mental Model**: What abstract problem does the original solve?
2. **Extract the Architecture**: How does it structure information and decisions?
3. **Adapt the Domain**: How does the structure apply to technology risk?
4. **Preserve the Mathematics**: Keep statistical/algorithmic foundations
5. **Transform the Narrative**: Rewrite for your strategic context