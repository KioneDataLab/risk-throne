"""
Tests for Risk Score Transformation pattern.
"""
import pytest
import numpy as np
from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment

class TestRiskScorer:
    """Test the risk scoring pattern."""
    
    def test_scorer_initialization(self):
        """Test that scorer initializes correctly."""
        scorer = TechnologyRiskAssessment()
        assert scorer is not None
        assert hasattr(scorer, 'risk_factors')
        assert hasattr(scorer, 'risk_bands')
    
    def test_basic_scoring(self, sample_system_data):
        """Test basic risk scoring functionality."""
        scorer = TechnologyRiskAssessment()
        
        for system_name, system_data in sample_system_data.items():
            result = scorer.assess_system(system_data)
            
            # Check structure
            assert "risk_score" in result
            assert "risk_band" in result
            assert "confidence" in result
            assert "feature_breakdown" in result
            assert "recommendations" in result
            assert "uurf_context" in result
            
            # Check score bounds
            assert 0 <= result["risk_score"] <= 1.0
            
            # Check confidence bounds
            assert 0 <= result["confidence"] <= 1.0
            
            # Check UURF integration
            assert "system_types" in result["uurf_context"]
            assert "failure_modes" in result["uurf_context"]
    
    def test_score_ordering(self, sample_system_data):
        """Test that more complex systems get higher risk scores."""
        scorer = TechnologyRiskAssessment()
        
        scores = {}
        for system_name, system_data in sample_system_data.items():
            result = scorer.assess_system(system_data)
            scores[system_name] = result["risk_score"]
        
        # Complex system should have higher score than simple system
        assert scores["socio_technical_complex"] > scores["digital_simple"]
    
    def test_missing_features(self):
        """Test scoring with missing features."""
        scorer = TechnologyRiskAssessment()
        
        # Minimal system data
        minimal_data = {"system_complexity": 50}
        
        result = scorer.assess_system(minimal_data)
        
        # Should still work with defaults for missing features
        assert "risk_score" in result
        assert 0 <= result["risk_score"] <= 1.0
        
        # Confidence should be lower with missing data
        assert result["confidence"] < 0.9
    
    def test_extreme_values(self):
        """Test scoring with extreme feature values."""
        scorer = TechnologyRiskAssessment()
        
        extreme_systems = {
            "worst_possible": {
                "system_complexity": 100,
                "user_scale": 10000000,
                "dependency_count": 100,
                "incident_history": 10,
                "team_experience": 0.1
            },
            "best_possible": {
                "system_complexity": 0,
                "user_scale": 10,
                "dependency_count": 0,
                "incident_history": 0,
                "team_experience": 20
            }
        }
        
        for system_name, system_data in extreme_systems.items():
            result = scorer.assess_system(system_data)
            
            if system_name == "worst_possible":
                # Should be very high risk
                assert result["risk_score"] > 0.8
                assert result["risk_band"] == "CRITICAL"
            else:
                # Should be very low risk
                assert result["risk_score"] < 0.3
                assert result["risk_band"] == "LOW"
    
    def test_risk_band_assignment(self):
        """Test that scores are correctly assigned to risk bands."""
        scorer = TechnologyRiskAssessment()
        
        test_cases = [
            (0.15, "LOW"),
            (0.45, "MEDIUM"),
            (0.75, "HIGH"),
            (0.95, "CRITICAL")
        ]
        
        for score, expected_band in test_cases:
            # Mock a score by temporarily overriding calculation
            class MockScorer(TechnologyRiskAssessment):
                def _calculate_risk_score(self, features):
                    return score
            
            mock_scorer = MockScorer()
            test_data = {"system_complexity": 50}
            result = mock_scorer.assess_system(test_data)
            
            assert result["risk_band"] == expected_band, \
                f"Score {score} should be {expected_band}, got {result['risk_band']}"
    
    def test_feature_engineering(self):
        """Test that features are properly engineered and normalized."""
        scorer = TechnologyRiskAssessment()
        
        system_data = {
            "system_complexity": 75,      # Should normalize to 0.75
            "user_scale": 500000,         # Should normalize (depends on max)
            "dependency_count": 30,       # Should normalize (depends on max)
            "incident_history": 2,        # Should normalize (depends on max)
            "team_experience": 5.0        # Should normalize (depends on max)
        }
        
        result = scorer.assess_system(system_data)
        features = result["feature_breakdown"]
        
        # Check feature normalization
        for feature_name, feature_info in features.items():
            assert "raw_value" in feature_info
            assert "normalized" in feature_info
            assert "weight" in feature_info
            
            # Normalized values should be between 0 and 1
            assert 0 <= feature_info["normalized"] <= 1.0
    
    def test_recommendations_generation(self, sample_system_data):
        """Test that appropriate recommendations are generated."""
        scorer = TechnologyRiskAssessment()
        
        # Test with high dependency system
        high_dep_system = sample_system_data["socio_technical_complex"]
        result = scorer.assess_system(high_dep_system)
        
        recommendations = result["recommendations"]
        assert len(recommendations) > 0
        
        # High dependency system should get dependency-related recommendations
        dependency_recs = [r for r in recommendations if "dependency" in r.lower()]
        assert len(dependency_recs) > 0
    
    @pytest.mark.performance
    def test_scoring_performance(self):
        """Test scoring performance with multiple systems."""
        import time
        
        scorer = TechnologyRiskAssessment()
        
        # Create 1000 test systems
        np.random.seed(42)
        n_systems = 1000
        
        test_systems = []
        for i in range(n_systems):
            system = {
                "system_complexity": np.random.randint(0, 100),
                "user_scale": np.random.randint(100, 1000000),
                "dependency_count": np.random.randint(0, 100),
                "incident_history": np.random.randint(0, 10),
                "team_experience": np.random.uniform(0.5, 15.0)
            }
            test_systems.append(system)
        
        start_time = time.time()
        
        for system in test_systems:
            result = scorer.assess_system(system)
            assert "risk_score" in result
        
        end_time = time.time()
        total_time = end_time - start_time
        
        # Should process at least 50 systems per second
        systems_per_second = n_systems / total_time
        assert systems_per_second > 50, f"Too slow: {systems_per_second:.1f} systems/sec"
    
    @pytest.mark.integration
    def test_integration_with_classification(self, sample_incident_descriptions):
        """Test integration with classification instrument."""
        from instruments.sceptre.classifier import classify_incident
        
        scorer = TechnologyRiskAssessment()
        
        # Test complete workflow
        incident = sample_incident_descriptions["ai_trading_exploit"]
        
        # 1. Classify incident
        classification = classify_incident(incident)
        
        # 2. Score system risk
        system_data = {
            "system_complexity": 80,
            "user_scale": 100000,
            "dependency_count": 40,
            "incident_history": 1,
            "team_experience": 4.0
        }
        risk_assessment = scorer.assess_system(system_data)
        
        # 3. Combine for comprehensive assessment
        comprehensive = {
            "incident": incident,
            "classification": classification,
            "risk_assessment": risk_assessment,
            "combined_risk_score": (risk_assessment["risk_score"] * 0.7 + 
                                   (1 if "adversarial" in [fm[0] for fm in classification["failure_modes"]] else 0) * 0.3)
        }
        
        assert comprehensive["combined_risk_score"] > 0
        assert comprehensive["combined_risk_score"] <= 1.0
    
    def test_plundering_integrity(self):
        """Verify that credit scoring mathematical integrity is preserved."""
        scorer = TechnologyRiskAssessment()
        
        # The core mathematical structure should be:
        # Weighted sum of normalized features
        
        test_system = {
            "system_complexity": 50,
            "user_scale": 10000,
            "dependency_count": 20,
            "incident_history": 1,
            "team_experience": 5.0
        }
        
        result = scorer.assess_system(test_system)
        features = result["feature_breakdown"]
        
        # Calculate weighted sum manually
        weighted_sum = 0
        total_weight = 0
        
        for feature_name, feature_info in features.items():
            weighted_sum += feature_info["normalized"] * feature_info["weight"]
            total_weight += feature_info["weight"]
        
        calculated_score = weighted_sum / total_weight if total_weight > 0 else 0.5
        
        # Should match (within floating point tolerance)
        assert abs(result["risk_score"] - calculated_score) < 0.001
    
    @pytest.mark.validation
    def test_uurf_context_inference(self):
        """Test that UURF context is correctly inferred from features."""
        scorer = TechnologyRiskAssessment()
        
        test_cases = [
            {
                "data": {"user_scale": 1000000, "dependency_count": 80},
                "expected_systems": ["socio_technical"],
                "description": "Large scale, many dependencies"
            },
            {
                "data": {"dependency_count": 60, "incident_history": 3},
                "expected_systems": ["digital"],
                "description": "Technical system with history"
            }
        ]
        
        for test_case in test_cases:
            result = scorer.assess_system(test_case["data"])
            inferred_systems = result["uurf_context"]["system_types"]
            
            # Should include expected system types
            for expected in test_case["expected_systems"]:
                assert expected in inferred_systems, \
                    f"Missing {expected} in {inferred_systems} for {test_case['description']}"