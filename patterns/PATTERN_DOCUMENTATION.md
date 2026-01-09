# PATTERN DOCUMENTATION MASTER FILE

## What Are Patterns?
Patterns are proven solutions from other fields (finance, marketing, etc.) 
that we adapt for technology risk assessment.

## The 5 Core Patterns You Already Have:
1. **Classification Constraint** → The Sceptre (instruments/sceptre/)
   - Forces you to categorize incidents before analysis
   
2. **Risk Score Transformation** → Risk Scorer (foundry/risk-scorer/)
   - Adapted from credit scoring → technology risk scoring
   
3. **Trend Decomposition** → Risk Trend Predictor (foundry/forecasting/)
   - Adapted from sales forecasting → risk trend prediction
   
4. **System Reliability Triangulation** → System Failure Predictor (foundry/reliability/)
   - Adapted from customer churn → system failure prediction
   
5. **Systemic Dependency Mapping** → Systemic Risk Mapper (foundry/systems/)
   - Adapted from supply chain → technology dependency mapping

## How to Create New Patterns:
1. Find code in another field (finance, marketing, etc.)
2. Extract the core logic/math
3. Map: finance features → technology risk features
4. Add UURF taxonomy
5. Test and document