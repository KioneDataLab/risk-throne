"""
Integration tests for pattern combinations.
"""
import pytest
import pandas as pd
from datetime import datetime, timedelta

class TestPatternCombinations:
    """Test combinations of multiple patterns working together."""
    
    def test_classification_scoring_workflow(self, sample_incident_descriptions):
        """Test complete workflow: classification → scoring."""
        from instruments.scentre.classifier import classify_incident
        from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
        
        # Test incident
        incident = sample_incident_descriptions["ai_trading_exploit"]
        
        # Step 1: Classify
        classification = classify_incident(incident)
        
        # Verify classification
        assert "system_types" in classification
        assert "failure_modes" in classification
        
        system_types = [st[0] for st in classification["system_types"]]
        failure_modes = [fm[0] for fm in classification["failure_modes"]]
        
        assert "digital" in system_types
        assert "adversarial" in failure_modes
        
        # Step 2: Score system risk
        scorer = TechnologyRiskAssessment()
        
        # Create system data informed by classification
        system_data = {
            "system_complexity": 85,  # High for AI systems
            "user_scale": 50000,
            "dependency_count": 40,
            "incident_history": 1,  # Has incidents
            "team_experience": 4.0,
            "adversarial_risk_factor": 0.8 if "adversarial" in failure_modes else 0.3
        }
        
        risk_assessment = scorer.assess_system(system_data)
        
        # Verify scoring
        assert "risk_score" in risk_assessment
        assert "risk_band" in risk_assessment
        
        # AI trading systems should have medium-high risk
        assert risk_assessment["risk_score"] > 0.4
        
        # Step 3: Combine results
        combined_assessment = {
            "incident": incident,
            "classification": classification,
            "risk_assessment": risk_assessment,
            "comprehensive_risk": calculate_comprehensive_risk(
                classification, 
                risk_assessment
            )
        }
        
        assert combined_assessment["comprehensive_risk"] > 0
    
    def test_scoring_trend_workflow(self, historical_risk_data):
        """Test workflow: scoring → trend analysis."""
        from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
        from foundry.forecasting.risk_trend_predictor import RiskTrendPredictor
        
        scorer = TechnologyRiskAssessment()
        predictor = RiskTrendPredictor()
        
        # Generate historical scores for trend analysis
        dates = pd.date_range(start='2024-01-01', periods=90, freq='D')
        historical_scores = []
        
        for i, date in enumerate(dates):
            # System evolves over time
            system_data = {
                "system_complexity": 60 + (i * 0.3),  # Gradually more complex
                "user_scale": 10000 + (i * 50),       # Growing user base
                "dependency_count": 20 + (i * 0.2),   # More dependencies
                "incident_history": max(0, (i - 30) // 30),  # Incident every 30 days
                "team_experience": 5.0 + (i * 0.01)   # Team gaining experience
            }
            
            score_result = scorer.assess_system(system_data)
            historical_scores.append(score_result["risk_score"])
        
        # Create time series
        risk_series = pd.Series(historical_scores, index=dates)
        
        # Analyze trends
        trend_analysis = predictor.analyze_trends(risk_series, forecast_periods=30)
        
        # Verify trend analysis
        assert "trend_direction" in trend_analysis
        assert "forecast" in trend_analysis
        
        # System should show increasing risk trend
        assert trend_analysis["trend_direction"] == "increasing"
        
        # Forecast should continue trend
        forecast = trend_analysis["forecast"]
        if len(forecast) > 5:
            forecast_increase = forecast.iloc[-1] - forecast.iloc[0]
            assert forecast_increase > 0
        
        # Generate recommendations based on trend
        if trend_analysis["trend_direction"] == "increasing":
            recommendations = [
                "Increasing risk trend detected",
                "Review system complexity and dependencies",
                "Consider additional monitoring"
            ]
            assert len(recommendations) > 0
    
    def test_reliability_dependency_workflow(self, sample_dependency_graph):
        """Test workflow: dependency analysis → reliability prediction."""
        from foundry.systems.systemic_risk_mapper import SystemicRiskMapper
        from foundry.reliability.system_failure_predictor import SystemFailurePredictor
        
        mapper = SystemicRiskMapper()
        reliability_predictor = SystemFailurePredictor()
        
        # Analyze architecture
        architecture_analysis = mapper.analyze_architecture(sample_dependency_graph)
        
        # Identify critical components
        critical_components = architecture_analysis["single_points_of_failure"]
        assert len(critical_components) > 0
        
        # Predict failure probability for critical components
        component_reliability = {}
        
        for component in critical_components:
            component_data = sample_dependency_graph[component]
            
            # Map to reliability features
            reliability_features = {
                "system_age_days": 365,
                "update_frequency_days": 30,
                "complexity_score": 0.8 if component in ["database", "storage"] else 0.6,
                "dependency_count": len(component_data.get("dependencies", [])),
                "previous_failures": 1 if component in ["database"] else 0,
                "team_size": 4,
                "monitoring_coverage": 0.7
            }
            
            reliability_result = reliability_predictor.predict_failure(
                reliability_features,
                horizon_days=30
            )
            
            component_reliability[component] = {
                "failure_probability": reliability_result["failure_probability"],
                "expected_ttf": reliability_result["expected_time_to_failure"],
                "risk_factors": reliability_result["key_risk_factors"]
            }
        
        # Calculate systemic reliability
        systemic_reliability = mapper.calculate_systemic_risk(
            sample_dependency_graph,
            component_reliability
        )
        
        assert "systemic_failure_probability" in systemic_reliability
        assert "expected_system_downtime" in systemic_reliability
        
        # System with single points of failure should have higher systemic risk
        assert systemic_reliability["systemic_failure_probability"] > 0.3
    
    def test_intelligence_informed_workflow(self):
        """Test workflow: intelligence gathering → risk assessment."""
        from core.intelligence.risk_intelligence_gatherer import RiskIntelligenceGatherer
        from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
        
        gatherer = RiskIntelligenceGatherer()
        scorer = TechnologyRiskAssessment()
        
        # Gather intelligence for domain
        intelligence = gatherer.gather_intelligence(
            domain="cloud_security",
            timeframe_days=30
        )
        
        # Use intelligence to adjust risk scoring
        system_data = {
            "system_complexity": 70,
            "user_scale": 50000,
            "dependency_count": 35,
            "incident_history": 1,
            "team_experience": 5.0
        }
        
        # Base scoring
        base_assessment = scorer.assess_system(system_data)
        base_score = base_assessment["risk_score"]
        
        # Adjust based on intelligence
        intelligence_adjustment = 0.0
        
        if intelligence["trend"] == "increasing":
            intelligence_adjustment += 0.1
        elif intelligence["trend"] == "decreasing":
            intelligence_adjustment -= 0.1
        
        if intelligence["risk_indicator"] > 0.7:
            intelligence_adjustment += 0.15
        elif intelligence["risk_indicator"] < 0.3:
            intelligence_adjustment -= 0.1
        
        if intelligence["sentiment_indicator"] < -0.5:
            intelligence_adjustment += 0.1
        
        # Apply adjustment (with bounds)
        adjusted_score = base_score + intelligence_adjustment
        adjusted_score = max(0.0, min(1.0, adjusted_score))
        
        # Verify intelligence influenced scoring
        if intelligence["trend"] == "increasing" and intelligence["risk_indicator"] > 0.7:
            assert adjusted_score > base_score
        elif intelligence["trend"] == "decreasing" and intelligence["risk_indicator"] < 0.3:
            assert adjusted_score < base_score
    
    def test_complete_risk_assessment_pipeline(self, sample_incident_descriptions):
        """Test complete pipeline: classification → scoring → trend → intelligence."""
        from instruments.scentre.classifier import classify_incident
        from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
        from foundry.forecasting.risk_trend_predictor import RiskTrendPredictor
        from core.intelligence.risk_intelligence_gatherer import RiskIntelligenceGatherer
        
        # Incident to assess
        incident = sample_incident_descriptions["smart_contract_hack"]
        
        # Step 1: Classification
        classification = classify_incident(incident)
        
        # Step 2: Initial scoring
        scorer = TechnologyRiskAssessment()
        
        system_profile = {
            "system_complexity": 80,  # Smart contracts are complex
            "user_scale": 250000,     # Large DeFi user base
            "dependency_count": 15,   # Oracles, other contracts
            "incident_history": 2,    # Previous incidents
            "team_experience": 3.5    # Newer technology
        }
        
        initial_scoring = scorer.assess_system(system_profile)
        
        # Step 3: Historical trend analysis
        predictor = RiskTrendPredictor()
        
        # Generate historical scores (simulated)
        dates = pd.date_range(start='2024-01-01', periods=180, freq='D')
        historical_scores = []
        
        for i in range(180):
            # Risk increasing over time for this example
            day_score = 0.4 + (i * 0.001) + 0.05 * (i % 30 == 0)  # Monthly spikes
            historical_scores.append(min(0.9, day_score))
        
        historical_series = pd.Series(historical_scores, index=dates)
        trend_analysis = predictor.analyze_trends(historical_series, forecast_periods=30)
        
        # Step 4: Intelligence context
        gatherer = RiskIntelligenceGatherer()
        intelligence = gatherer.gather_intelligence(
            domain="blockchain_security",
            timeframe_days=30
        )
        
        # Step 5: Integrated assessment
        integrated_risk = {
            "incident": incident,
            "classification": classification,
            "current_risk_score": initial_scoring["risk_score"],
            "risk_trend": trend_analysis["trend_direction"],
            "forecasted_risk": trend_analysis["forecast"].iloc[-1],
            "intelligence_context": intelligence["risk_indicator"],
            "composite_risk_score": calculate_composite_risk(
                initial_scoring["risk_score"],
                trend_analysis["trend_direction"],
                intelligence["risk_indicator"]
            ),
            "recommendations": generate_integrated_recommendations(
                classification,
                initial_scoring,
                trend_analysis,
                intelligence
            )
        }
        
        # Verify integrated results
        assert "composite_risk_score" in integrated_risk
        assert 0 <= integrated_risk["composite_risk_score"] <= 1.0
        
        assert "recommendations" in integrated_risk
        assert len(integrated_risk["recommendations"]) > 0
        
        # Smart contract hacks should have specific recommendations
        rec_text = " ".join(integrated_risk["recommendations"]).lower()
        if "smart contract" in incident.lower() or "defi" in incident.lower():
            assert any(keyword in rec_text for keyword in ["audit", "oracle", "upgradeable"])
    
    @pytest.mark.slow
    def test_end_to_end_performance(self):
        """Test performance of complete pattern combination."""
        import time
        
        from instruments.scentre.classifier import classify_incident
        from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
        from foundry.forecasting.risk_trend_predictor import RiskTrendPredictor
        
        # Test data
        incidents = [
            "AI trading algorithm exploited due to oracle manipulation",
            "Smart contract vulnerability leads to DeFi hack",
            "Autonomous vehicle fails to recognize pedestrian",
            "Social media algorithm amplifies misinformation"
        ]
        
        start_time = time.time()
        
        for incident in incidents:
            # Classification
            classification = classify_incident(incident)
            
            # Risk scoring
            scorer = TechnologyRiskAssessment()
            system_data = {
                "system_complexity": 75,
                "user_scale": 50000,
                "dependency_count": 35,
                "incident_history": 1,
                "team_experience": 4.0
            }
            scoring = scorer.assess_system(system_data)
            
            # Trend analysis (simplified)
            predictor = RiskTrendPredictor()
            dates = pd.date_range(start='2024-01-01', periods=90, freq='D')
            historical = pd.Series(0.5 + 0.1 * np.sin(np.linspace(0, 3*np.pi, 90)), index=dates)
            trend = predictor.analyze_trends(historical, forecast_periods=7)
        
        end_time = time.time()
        total_time = end_time - start_time
        
        # Should process 4 incidents with all patterns in reasonable time
        assert total_time < 5.0, f"Too slow: {total_time:.2f} seconds for 4 incidents"

# Helper functions for pattern combinations
def calculate_comprehensive_risk(classification, risk_assessment):
    """Calculate comprehensive risk from classification and scoring."""
    base_score = risk_assessment["risk_score"]
    
    # Adjust based on failure modes
    failure_modes = [fm[0] for fm in classification["failure_modes"]]
    
    adjustments = {
        "adversarial": 0.15,
        "governance": 0.10,
        "technical": 0.05,
        "incentive": 0.08,
        "information": 0.06,
        "coordination": 0.07
    }
    
    total_adjustment = 0
    for mode in failure_modes:
        total_adjustment += adjustments.get(mode, 0)
    
    # Average adjustment
    if failure_modes:
        total_adjustment /= len(failure_modes)
    
    comprehensive = base_score + total_adjustment
    return min(1.0, max(0.0, comprehensive))

def calculate_composite_risk(current_score, trend_direction, intelligence_risk):
    """Calculate composite risk from multiple sources."""
    # Weight different sources
    weights = {
        "current": 0.4,
        "trend": 0.3,
        "intelligence": 0.3
    }
    
    # Convert trend direction to numeric
    trend_score = {
        "increasing": 0.7,
        "decreasing": 0.3,
        "stable": 0.5,
        "volatile": 0.6
    }.get(trend_direction, 0.5)
    
    # Intelligence risk is already 0-1
    intel_score = (intelligence_risk + 1) / 2  # Convert from -1..1 to 0..1
    
    composite = (
        current_score * weights["current"] +
        trend_score * weights["trend"] +
        intel_score * weights["intelligence"]
    )
    
    return min(1.0, max(0.0, composite))

def generate_integrated_recommendations(classification, scoring, trend, intelligence):
    """Generate recommendations integrating all pattern outputs."""
    recommendations = []
    
    # From classification
    failure_modes = [fm[0] for fm in classification["failure_modes"]]
    if "adversarial" in failure_modes:
        recommendations.append("Implement enhanced security monitoring and intrusion detection")
    if "governance" in failure_modes:
        recommendations.append("Review and strengthen governance and accountability frameworks")
    
    # From risk scoring
    if scoring["risk_band"] in ["HIGH", "CRITICAL"]:
        recommendations.append(f"Immediate risk mitigation required (score: {scoring['risk_score']:.2f})")
    
    # From trend analysis
    if trend["trend_direction"] == "increasing":
        recommendations.append("Risk trend is increasing - implement proactive controls")
    
    # From intelligence
    if intelligence.get("risk_indicator", 0) > 0.7:
        recommendations.append("High external risk environment - enhance defenses")
    
    # Deduplicate
    return list(set(recommendations))