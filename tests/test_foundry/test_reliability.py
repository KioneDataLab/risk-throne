"""
Tests for System Reliability pattern.
"""
import pytest
import numpy as np
from datetime import datetime, timedelta
from foundry.reliability.system_failure_predictor import SystemFailurePredictor

class TestSystemReliability:
    """Test the system reliability prediction pattern."""
    
    def test_predictor_initialization(self):
        """Test that predictor initializes correctly."""
        predictor = SystemFailurePredictor()
        assert predictor is not None
        assert hasattr(predictor, 'model')
        assert hasattr(predictor, 'feature_importance')
    
    def test_basic_failure_prediction(self, sample_system_data):
        """Test basic failure prediction functionality."""
        predictor = SystemFailurePredictor()
        
        for system_name, system_data in sample_system_data.items():
            result = predictor.predict_failure(system_data, horizon_days=30)
            
            # Check structure
            assert "failure_probability" in result
            assert "expected_time_to_failure" in result
            assert "key_risk_factors" in result
            assert "confidence" in result
            assert "maintenance_recommendations" in result
            
            # Check probability bounds
            assert 0 <= result["failure_probability"] <= 1.0
            
            # Time to failure should be positive
            assert result["expected_time_to_failure"] > 0
            
            # Should have some risk factors identified
            assert len(result["key_risk_factors"]) > 0
    
    def test_probability_ordering(self, sample_system_data):
        """Test that riskier systems have higher failure probability."""
        predictor = SystemFailurePredictor()
        
        probabilities = {}
        for system_name, system_data in sample_system_data.items():
            result = predictor.predict_failure(system_data, horizon_days=30)
            probabilities[system_name] = result["failure_probability"]
        
        # Complex system should have higher failure probability
        assert probabilities["socio_technical_complex"] > probabilities["digital_simple"]
    
    def test_different_horizons(self):
        """Test prediction with different time horizons."""
        predictor = SystemFailurePredictor()
        
        system_data = {
            "system_age_days": 365,
            "update_frequency_days": 30,
            "complexity_score": 0.7,
            "dependency_count": 25,
            "previous_failures": 1,
            "team_size": 4,
            "monitoring_coverage": 0.8
        }
        
        horizons = [7, 30, 90, 365]
        probabilities = {}
        
        for horizon in horizons:
            result = predictor.predict_failure(system_data, horizon_days=horizon)
            probabilities[horizon] = result["failure_probability"]
        
        # Longer horizons should have higher failure probability
        assert probabilities[365] > probabilities[7]
        
        # But probabilities should be reasonable
        assert all(0 <= p <= 1.0 for p in probabilities.values())
    
    def test_feature_importance(self, sample_system_data):
        """Test that feature importance is calculated."""
        predictor = SystemFailurePredictor()
        
        # Train on sample data to get feature importance
        system_data = sample_system_data["socio_technical_complex"]
        result = predictor.predict_failure(system_data)
        
        risk_factors = result["key_risk_factors"]
        assert len(risk_factors) > 0
        
        # Risk factors should be actionable
        for factor in risk_factors:
            assert any(keyword in factor.lower() 
                      for keyword in ["complexity", "age", "dependency", "team", "monitoring", "update"])
    
    def test_maintenance_recommendations(self):
        """Test generation of maintenance recommendations."""
        predictor = SystemFailurePredictor()
        
        # System needing maintenance
        needy_system = {
            "system_age_days": 730,  # 2 years old
            "update_frequency_days": 180,  # Updates every 6 months (too infrequent)
            "complexity_score": 0.9,
            "dependency_count": 50,
            "previous_failures": 3,
            "team_size": 2,  # Small team
            "monitoring_coverage": 0.3  # Poor monitoring
        }
        
        result = predictor.predict_failure(needy_system, horizon_days=30)
        recommendations = result["maintenance_recommendations"]
        
        assert len(recommendations) > 0
        
        # Should recommend improvements for identified issues
        recommendation_text = " ".join(recommendations).lower()
        
        if needy_system["update_frequency_days"] > 60:
            assert any(word in recommendation_text 
                      for word in ["update", "patch", "upgrade"])
        
        if needy_system["monitoring_coverage"] < 0.5:
            assert any(word in recommendation_text 
                      for word in ["monitor", "alert", "observability"])
    
    def test_confidence_calculation(self):
        """Test confidence calculation in predictions."""
        predictor = SystemFailurePredictor()
        
        # Complete system data (high confidence)
        complete_data = {
            "system_age_days": 450,
            "update_frequency_days": 30,
            "complexity_score": 0.75,
            "dependency_count": 23,
            "previous_failures": 2,
            "team_size": 5,
            "monitoring_coverage": 0.8,
            "code_coverage": 0.85,
            "test_automation": 0.9
        }
        
        # Minimal system data (lower confidence)
        minimal_data = {
            "system_age_days": 450,
            "complexity_score": 0.75
        }
        
        complete_result = predictor.predict_failure(complete_data)
        minimal_result = predictor.predict_failure(minimal_data)
        
        # Complete data should have higher confidence
        assert complete_result["confidence"] > minimal_result["confidence"]
    
    def test_edge_cases(self):
        """Test edge cases in failure prediction."""
        predictor = SystemFailurePredictor()
        
        # Test 1: Brand new system (low age)
        new_system = {
            "system_age_days": 1,
            "update_frequency_days": 7,
            "complexity_score": 0.3,
            "dependency_count": 5,
            "previous_failures": 0,
            "team_size": 8,
            "monitoring_coverage": 0.9
        }
        
        result = predictor.predict_failure(new_system)
        # New systems often have "infant mortality" risk
        assert result["failure_probability"] > 0
        
        # Test 2: Very old system
        old_system = {
            "system_age_days": 3650,  # 10 years
            "update_frequency_days": 365,  # Yearly updates
            "complexity_score": 0.8,
            "dependency_count": 30,
            "previous_failures": 5,
            "team_size": 2,
            "monitoring_coverage": 0.4
        }
        
        result = predictor.predict_failure(old_system)
        # Old systems should have higher failure probability
        assert result["failure_probability"] > 0.5
        
        # Test 3: System with many previous failures
        failure_prone = {
            "system_age_days": 180,
            "update_frequency_days": 14,
            "complexity_score": 0.6,
            "dependency_count": 15,
            "previous_failures": 10,  # Many failures
            "team_size": 3,
            "monitoring_coverage": 0.6
        }
        
        result = predictor.predict_failure(failure_prone)
        # Should reflect high risk
        assert result["failure_probability"] > 0.7
    
    @pytest.mark.performance
    def test_prediction_performance(self):
        """Test prediction performance with multiple systems."""
        import time
        
        predictor = SystemFailurePredictor()
        
        # Create 1000 test systems
        np.random.seed(42)
        n_systems = 1000
        
        test_systems = []
        for i in range(n_systems):
            system = {
                "system_age_days": np.random.randint(1, 3650),
                "update_frequency_days": np.random.randint(1, 365),
                "complexity_score": np.random.random(),
                "dependency_count": np.random.randint(0, 100),
                "previous_failures": np.random.randint(0, 10),
                "team_size": np.random.randint(1, 20),
                "monitoring_coverage": np.random.random()
            }
            test_systems.append(system)
        
        start_time = time.time()
        
        for system in test_systems:
            result = predictor.predict_failure(system, horizon_days=30)
            assert "failure_probability" in result
        
        end_time = time.time()
        total_time = end_time - start_time
        
        # Should process at least 100 systems per second
        systems_per_second = n_systems / total_time
        assert systems_per_second > 100, f"Too slow: {systems_per_second:.1f} systems/sec"
    
    @pytest.mark.integration
    def test_integration_with_trend_analysis(self, historical_risk_data):
        """Test integration with trend analysis pattern."""
        from foundry.forecasting.risk_trend_predictor import RiskTrendPredictor
        
        reliability_predictor = SystemFailurePredictor()
        trend_predictor = RiskTrendPredictor()
        
        # Use trend analysis to predict future risk scores
        risk_series = historical_risk_data.set_index('date')['risk_score']
        trend_result = trend_predictor.analyze_trends(risk_series, forecast_periods=30)
        
        # Convert forecasted risk scores to failure probabilities
        forecast_scores = trend_result["forecast"]
        
        # Map risk scores to system features for reliability prediction
        failure_probabilities = []
        
        for score in forecast_scores:
            # Higher risk scores correlate with worse system state
            system_data = {
                "system_age_days": 365,  # Assume 1 year old
                "update_frequency_days": max(7, int(30 * (1 + score))),  # Worse systems update less
                "complexity_score": score * 0.8,  # Higher risk = higher complexity
                "dependency_count": int(20 * (1 + score)),
                "previous_failures": int(score * 5),
                "team_size": max(2, int(10 * (1 - score))),  # Worse systems have smaller teams
                "monitoring_coverage": max(0.1, 0.9 - score)  # Worse systems have poorer monitoring
            }
            
            result = reliability_predictor.predict_failure(system_data, horizon_days=7)
            failure_probabilities.append(result["failure_probability"])
        
        # Failure probabilities should follow risk trend
        if len(failure_probabilities) > 5:
            # Check correlation between risk scores and failure probabilities
            correlation = np.corrcoef(forecast_scores.values[:len(failure_probabilities)], 
                                    failure_probabilities)[0, 1]
            assert correlation > 0.5, "Failure probabilities should correlate with risk scores"
    
    def test_plundering_integrity(self):
        """Verify that churn prediction mathematical integrity is preserved."""
        predictor = SystemFailurePredictor()
        
        # The core survival analysis should follow:
        # S(t) = P(T > t) = exp(-∫₀ᵗ h(u) du)
        # where h(t) is hazard function
        
        # Test with known hazard pattern (increasing hazard with age)
        system_data = {
            "system_age_days": 365,
            "update_frequency_days": 30,
            "complexity_score": 0.7,
            "dependency_count": 25,
            "previous_failures": 2,
            "team_size": 5,
            "monitoring_coverage": 0.8
        }
        
        # Get predictions for different horizons
        horizons = [30, 90, 180, 365]
        survival_probabilities = []
        
        for horizon in horizons:
            result = predictor.predict_failure(system_data, horizon_days=horizon)
            survival_probabilities.append(1 - result["failure_probability"])
        
        # Survival probabilities should decrease with longer horizons
        for i in range(len(survival_probabilities) - 1):
            assert survival_probabilities[i] >= survival_probabilities[i + 1], \
                "Survival probability should decrease with longer horizon"
    
    @pytest.mark.validation
    def test_uurf_context_in_reliability(self):
        """Test that reliability predictions consider UURF context."""
        predictor = SystemFailurePredictor()
        
        # Different system types have different failure patterns
        test_cases = [
            {
                "system_type": "digital",
                "features": {
                    "system_age_days": 180,
                    "update_frequency_days": 7,  # Frequent updates
                    "complexity_score": 0.8,     # High complexity
                    "dependency_count": 40,       # Many dependencies
                    "previous_failures": 1,
                    "team_size": 8,
                    "monitoring_coverage": 0.9
                },
                "expected_risk_factors": ["complexity", "dependency"],
                "description": "Digital system with technical risk factors"
            },
            {
                "system_type": "socio_technical",
                "features": {
                    "system_age_days": 365,
                    "update_frequency_days": 90,  # Infrequent updates
                    "complexity_score": 0.6,
                    "dependency_count": 20,
                    "previous_failures": 0,
                    "team_size": 3,              # Small team
                    "monitoring_coverage": 0.4   # Poor monitoring
                },
                "expected_risk_factors": ["team", "monitoring", "update"],
                "description": "Socio-technical system with organizational risk factors"
            }
        ]
        
        for test_case in test_cases:
            result = predictor.predict_failure(test_case["features"])
            risk_factors_text = " ".join(result["key_risk_factors"]).lower()
            
            # Check that expected risk factors are mentioned
            for expected_factor in test_case["expected_risk_factors"]:
                assert expected_factor in risk_factors_text, \
                    f"Missing {expected_factor} in risk factors for {test_case['description']}"