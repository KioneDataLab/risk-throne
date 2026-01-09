"""
Tests for Trend Decomposition pattern.
"""
import pytest
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from foundry.forecasting.risk_trend_predictor import RiskTrendPredictor

class TestTrendDecomposition:
    """Test the trend decomposition and forecasting pattern."""
    
    def test_predictor_initialization(self):
        """Test that predictor initializes correctly."""
        predictor = RiskTrendPredictor()
        assert predictor is not None
        assert hasattr(predictor, 'window_size')
        assert hasattr(predictor, 'trend_params')
        assert hasattr(predictor, 'seasonality_params')
    
    def test_basic_trend_analysis(self, historical_risk_data):
        """Test basic trend analysis functionality."""
        predictor = RiskTrendPredictor()
        
        # Use risk scores for analysis
        risk_series = historical_risk_data.set_index('date')['risk_score']
        
        result = predictor.analyze_trends(risk_series)
        
        # Check structure
        assert "trend" in result
        assert "trend_direction" in result
        assert "seasonality" in result
        assert "residuals" in result
        assert "anomalies" in result
        assert "forecast" in result
        assert "confidence_intervals" in result
        
        # Trend direction should be categorical
        assert result["trend_direction"] in ["increasing", "decreasing", "stable"]
    
    def test_forecast_generation(self, historical_risk_data):
        """Test forecasting functionality."""
        predictor = RiskTrendPredictor()
        
        risk_series = historical_risk_data.set_index('date')['risk_score']
        
        # Test different forecast horizons
        for horizon in [7, 30, 90]:
            result = predictor.analyze_trends(risk_series, forecast_periods=horizon)
            
            forecast = result["forecast"]
            assert len(forecast) == horizon
            
            # Forecast should have dates
            assert all(isinstance(date, (pd.Timestamp, datetime)) for date in forecast.index)
            
            # Forecast values should be within bounds
            assert forecast.min() >= 0
            assert forecast.max() <= 1.0
    
    def test_confidence_intervals(self, historical_risk_data):
        """Test that confidence intervals are generated."""
        predictor = RiskTrendPredictor()
        
        risk_series = historical_risk_data.set_index('date')['risk_score']
        result = predictor.analyze_trends(risk_series, forecast_periods=30)
        
        confidence = result["confidence_intervals"]
        forecast = result["forecast"]
        
        assert "lower" in confidence
        assert "upper" in confidence
        
        # Confidence intervals should bound the forecast
        assert all(confidence["lower"] <= forecast)
        assert all(forecast <= confidence["upper"])
        
        # Intervals should widen over time
        if len(forecast) > 5:
            early_width = (confidence["upper"].iloc[5] - confidence["lower"].iloc[5])
            late_width = (confidence["upper"].iloc[-1] - confidence["lower"].iloc[-1])
            assert late_width >= early_width
    
    def test_anomaly_detection(self):
        """Test anomaly detection in risk metrics."""
        predictor = RiskTrendPredictor()
        
        # Create data with an obvious anomaly
        dates = pd.date_range(start='2024-01-01', periods=100, freq='D')
        np.random.seed(42)
        
        # Normal risk pattern with one anomaly
        normal_risk = 0.5 + 0.1 * np.sin(np.linspace(0, 4*np.pi, 100))
        normal_risk[50] = 0.9  # Insert anomaly
        
        risk_series = pd.Series(normal_risk, index=dates)
        
        result = predictor.analyze_trends(risk_series)
        
        anomalies = result["anomalies"]
        assert len(anomalies) > 0
        
        # Should detect the anomaly around day 50
        anomaly_dates = anomalies.index
        assert any((dates[50] - timedelta(days=2)) <= date <= (dates[50] + timedelta(days=2)) 
                  for date in anomaly_dates)
    
    def test_seasonality_detection(self):
        """Test detection of seasonal patterns."""
        predictor = RiskTrendPredictor()
        
        # Create data with strong weekly seasonality
        dates = pd.date_range(start='2024-01-01', periods=365, freq='D')
        
        # Weekly pattern (higher risk on weekdays)
        day_of_week = dates.dayofweek
        seasonality = np.where(day_of_week < 5, 0.1, -0.1)  # Higher on weekdays
        
        # Add trend and noise
        trend = np.linspace(0.4, 0.6, 365)
        noise = 0.02 * np.random.randn(365)
        
        risk_scores = trend + seasonality + noise
        risk_scores = np.clip(risk_scores, 0, 1)
        
        risk_series = pd.Series(risk_scores, index=dates)
        
        result = predictor.analyze_trends(risk_series)
        
        # Should detect weekly seasonality
        seasonality_component = result["seasonality"]
        assert seasonality_component is not None
        
        # Weekly pattern should be evident
        if hasattr(seasonality_component, 'std'):
            assert seasonality_component.std() > 0.05
    
    def test_minimal_data(self):
        """Test with minimal historical data."""
        predictor = RiskTrendPredictor()
        
        # Very short time series
        dates = pd.date_range(start='2024-01-01', periods=7, freq='D')
        risk_scores = pd.Series([0.5, 0.55, 0.52, 0.58, 0.6, 0.62, 0.65], index=dates)
        
        result = predictor.analyze_trends(risk_scores, forecast_periods=3)
        
        # Should still work with minimal data
        assert "forecast" in result
        assert len(result["forecast"]) == 3
        
        # Confidence should be lower with less data
        assert result.get("confidence", 0.5) < 0.7
    
    def test_missing_values(self):
        """Test handling of missing values in time series."""
        predictor = RiskTrendPredictor()
        
        dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
        risk_scores = pd.Series(0.5 + 0.1 * np.random.randn(30), index=dates)
        
        # Introduce missing values
        risk_scores.iloc[10:15] = np.nan
        risk_scores.iloc[20] = np.nan
        
        result = predictor.analyze_trends(risk_scores)
        
        # Should handle missing values gracefully
        assert "trend" in result
        assert not result["trend"].isna().any()
    
    @pytest.mark.performance
    def test_forecasting_performance(self):
        """Test forecasting performance with large datasets."""
        import time
        
        predictor = RiskTrendPredictor()
        
        # Create large dataset
        n_points = 1000
        dates = pd.date_range(start='2020-01-01', periods=n_points, freq='D')
        risk_scores = pd.Series(0.5 + 0.2 * np.sin(np.linspace(0, 10*np.pi, n_points)) + 
                               0.05 * np.random.randn(n_points), index=dates)
        
        start_time = time.time()
        
        result = predictor.analyze_trends(risk_scores, forecast_periods=30)
        
        end_time = time.time()
        processing_time = end_time - start_time
        
        # Should process 1000 points in reasonable time
        assert processing_time < 5.0, f"Too slow: {processing_time:.2f} seconds"
        
        # Check forecast was generated
        assert len(result["forecast"]) == 30
    
    @pytest.mark.integration
    def test_integration_with_risk_scorer(self, sample_system_data):
        """Test integration with risk scoring pattern."""
        from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
        
        scorer = TechnologyRiskAssessment()
        predictor = RiskTrendPredictor()
        
        # Generate historical risk scores for a system
        dates = pd.date_range(start='2024-01-01', periods=90, freq='D')
        historical_scores = []
        
        # Simulate system evolution
        for i in range(90):
            # System complexity increases over time
            system_data = {
                "system_complexity": 50 + (i * 0.5),
                "user_scale": 10000 + (i * 100),
                "dependency_count": 20 + (i * 0.3),
                "incident_history": max(0, (i - 30) // 30),  # Incident every 30 days
                "team_experience": 5.0 + (i * 0.02)
            }
            
            score_result = scorer.assess_system(system_data)
            historical_scores.append(score_result["risk_score"])
        
        risk_series = pd.Series(historical_scores, index=dates)
        
        # Analyze trends
        trend_result = predictor.analyze_trends(risk_series, forecast_periods=30)
        
        # Should detect increasing trend
        assert trend_result["trend_direction"] == "increasing"
        
        # Forecast should continue increasing trend
        forecast = trend_result["forecast"]
        if len(forecast) > 5:
            assert forecast.iloc[-1] > forecast.iloc[0]
    
    def test_plundering_integrity(self):
        """Verify that sales forecasting mathematical integrity is preserved."""
        predictor = RiskTrendPredictor()
        
        # The core decomposition should follow:
        # Y_t = T_t + S_t + R_t
        # Where T=trend, S=seasonality, R=residual
        
        # Create test data
        dates = pd.date_range(start='2024-01-01', periods=100, freq='D')
        
        # Known components
        trend = np.linspace(0.4, 0.6, 100)
        seasonality = 0.1 * np.sin(np.linspace(0, 4*np.pi, 100))
        residuals = 0.02 * np.random.randn(100)
        
        risk_scores = trend + seasonality + residuals
        risk_series = pd.Series(risk_scores, index=dates)
        
        result = predictor.analyze_trends(risk_series)
        
        # Reconstruct from components
        reconstructed = result["trend"] + result["seasonality"] + result["residuals"]
        
        # Should closely match original (allow for estimation error)
        reconstruction_error = np.mean((risk_series.values - reconstructed.values) ** 2)
        assert reconstruction_error < 0.01
    
    @pytest.mark.validation
    def test_uurf_context_in_forecasting(self):
        """Test that forecasts consider UURF context."""
        predictor = RiskTrendPredictor()
        
        # Different system types might have different seasonal patterns
        test_cases = [
            {
                "system_type": "digital",
                "pattern": "stable_with_updates",  # Risk spikes after updates
                "description": "Digital systems with regular updates"
            },
            {
                "system_type": "socio_technical",
                "pattern": "quarterly_cycles",  # Risk tied to business cycles
                "description": "Socio-technical systems with quarterly patterns"
            }
        ]
        
        for test_case in test_cases:
            # Create appropriate pattern
            dates = pd.date_range(start='2024-01-01', periods=180, freq='D')
            
            if test_case["pattern"] == "stable_with_updates":
                # Spikes every 30 days (monthly updates)
                risk_scores = 0.5 + 0.3 * (dates.day % 30 == 0) + 0.05 * np.random.randn(180)
            else:  # quarterly_cycles
                # Higher risk at quarter ends
                risk_scores = 0.5 + 0.2 * ((dates.month % 3) == 0) + 0.05 * np.random.randn(180)
            
            risk_scores = np.clip(risk_scores, 0, 1)
            risk_series = pd.Series(risk_scores, index=dates)
            
            result = predictor.analyze_trends(risk_series)
            
            # Seasonality component should capture the pattern
            seasonality = result["seasonality"]
            if hasattr(seasonality, 'std'):
                assert seasonality.std() > 0.05, \
                    f"Should detect seasonality for {test_case['description']}"
    
    def test_edge_cases(self):
        """Test edge cases in trend analysis."""
        predictor = RiskTrendPredictor()
        
        # Test 1: Constant risk
        dates = pd.date_range(start='2024-01-01', periods=50, freq='D')
        constant_risk = pd.Series([0.5] * 50, index=dates)
        
        result = predictor.analyze_trends(constant_risk)
        assert result["trend_direction"] == "stable"
        
        # Test 2: Rapidly changing risk
        alternating_risk = pd.Series([0.2, 0.8] * 25, index=dates[:50])
        result = predictor.analyze_trends(alternating_risk)
        
        # High volatility should be detected in residuals
        assert result["residuals"].std() > 0.2
        
        # Test 3: Single data point (should handle gracefully)
        single_point = pd.Series([0.6], index=[dates[0]])
        result = predictor.analyze_trends(single_point, forecast_periods=7)
        
        # Should still produce forecast (likely constant)
        assert len(result["forecast"]) == 7