"""
Tests for Risk Intelligence pattern.
"""
import pytest
import pandas as pd
from datetime import datetime, timedelta
from unittest.mock import Mock, patch
from core.intelligence.risk_intelligence_gatherer import RiskIntelligenceGatherer

class TestRiskIntelligence:
    """Test the risk intelligence gathering pattern."""
    
    def test_gatherer_initialization(self):
        """Test that gatherer initializes correctly."""
        gatherer = RiskIntelligenceGatherer()
        assert gatherer is not None
        assert hasattr(gatherer, 'sources')
        assert hasattr(gatherer, 'cache')
        assert hasattr(gatherer, 'normalizers')
    
    def test_source_configuration(self):
        """Test configuration of intelligence sources."""
        gatherer = RiskIntelligenceGatherer()
        
        # Configure sources
        gatherer.configure_sources({
            'cve_database': {'enabled': True, 'update_frequency': 'daily'},
            'incident_reports': {'enabled': True, 'sources': ['cert', 'security_feeds']},
            'industry_news': {'enabled': True, 'keywords': ['breach', 'vulnerability']},
            'social_sentiment': {'enabled': False}
        })
        
        # Check configuration
        sources = gatherer.sources
        assert sources['cve_database']['enabled'] == True
        assert sources['social_sentiment']['enabled'] == False
        
        # Should have default update frequencies
        assert 'update_frequency' in sources['cve_database']
    
    @patch('core.intelligence.risk_intelligence_gatherer.requests')
    def test_cve_data_collection(self, mock_requests):
        """Test collection of CVE data."""
        # Mock API response
        mock_response = Mock()
        mock_response.json.return_value = {
            "results": [
                {"cve_id": "CVE-2024-1234", "cvss_score": 8.5, "description": "Critical vulnerability"},
                {"cve_id": "CVE-2024-5678", "cvss_score": 5.0, "description": "Medium vulnerability"}
            ]
        }
        mock_response.status_code = 200
        mock_requests.get.return_value = mock_response
        
        gatherer = RiskIntelligenceGatherer()
        gatherer.configure_sources({
            'cve_database': {'enabled': True}
        })
        
        # Collect CVE data
        cve_data = gatherer._collect_cve_data(days=7)
        
        assert len(cve_data) > 0
        assert all('cve_id' in item for item in cve_data)
        assert all('cvss_score' in item for item in cve_data)
        
        # Should filter by severity if configured
        critical_cves = [cve for cve in cve_data if cve.get('cvss_score', 0) >= 7.0]
        assert len(critical_cves) > 0
    
    @patch('core.intelligence.risk_intelligence_gatherer.requests')
    def test_incident_data_collection(self, mock_requests):
        """Test collection of incident reports."""
        # Mock incident feed
        mock_response = Mock()
        mock_response.json.return_value = {
            "incidents": [
                {
                    "title": "Major cloud provider outage",
                    "date": "2024-05-15",
                    "severity": "HIGH",
                    "affected_services": ["compute", "storage"]
                },
                {
                    "title": "Supply chain attack",
                    "date": "2024-05-10", 
                    "severity": "MEDIUM",
                    "affected_services": ["package_manager"]
                }
            ]
        }
        mock_response.status_code = 200
        mock_requests.get.return_value = mock_response
        
        gatherer = RiskIntelligenceGatherer()
        
        incidents = gatherer._collect_incident_reports(days=30)
        
        assert len(incidents) > 0
        assert all('title' in item for item in incidents)
        assert all('date' in item for item in incidents)
        assert all('severity' in item for item in incidents)
    
    def test_news_sentiment_analysis(self):
        """Test sentiment analysis of news articles."""
        gatherer = RiskIntelligenceGatherer()
        
        test_articles = [
            {
                "title": "Critical vulnerability discovered in widely used library",
                "content": "Security researchers have found a severe flaw that could allow remote code execution.",
                "date": "2024-05-20",
                "source": "Security Blog"
            },
            {
                "title": "New security update improves protection",
                "content": "The latest patch addresses several issues and enhances overall security.",
                "date": "2024-05-18", 
                "source": "Vendor Announcement"
            }
        ]
        
        sentiment_results = []
        for article in test_articles:
            sentiment = gatherer._analyze_article_sentiment(article)
            sentiment_results.append(sentiment)
        
        # First article should have negative sentiment
        assert sentiment_results[0]["sentiment_score"] < 0
        
        # Second article should have positive sentiment  
        assert sentiment_results[1]["sentiment_score"] > 0
        
        # Should extract keywords
        for result in sentiment_results:
            assert len(result["keywords"]) > 0
            assert result["confidence"] > 0.5
    
    def test_data_normalization(self):
        """Test normalization of data from different sources."""
        gatherer = RiskIntelligenceGatherer()
        
        # Raw data from different sources
        raw_data = {
            "cve_entries": [
                {"cve_id": "CVE-1", "cvss_score": 8.5, "published_date": "2024-05-20"},
                {"cve_id": "CVE-2", "cvss_score": 5.0, "published_date": "2024-05-18"}
            ],
            "incident_reports": [
                {"title": "Outage", "severity": "HIGH", "date": "2024-05-15", "impact_score": 0.8},
                {"title": "Vulnerability", "severity": "MEDIUM", "date": "2024-05-10", "impact_score": 0.5}
            ],
            "news_articles": [
                {"title": "Critical flaw", "sentiment": -0.7, "date": "2024-05-20", "source_credibility": 0.9},
                {"title": "Security patch", "sentiment": 0.3, "date": "2024-05-18", "source_credibility": 0.8}
            ]
        }
        
        normalized = gatherer._normalize_intelligence_data(raw_data)
        
        # Should combine all sources
        assert "all_entries" in normalized
        assert len(normalized["all_entries"]) > 0
        
        # Should calculate overall metrics
        assert "risk_indicator" in normalized
        assert "sentiment_indicator" in normalized
        assert "volume_indicator" in normalized
        
        # Indicators should be between -1 and 1
        assert -1 <= normalized["risk_indicator"] <= 1
        assert -1 <= normalized["sentiment_indicator"] <= 1
        assert 0 <= normalized["volume_indicator"] <= 1
    
    def test_intelligence_caching(self):
        """Test caching of intelligence data."""
        gatherer = RiskIntelligenceGatherer()
        
        test_domain = "cloud_security"
        test_data = {
            "risk_indicator": 0.7,
            "sentiment_indicator": -0.3,
            "volume_indicator": 0.8,
            "timestamp": datetime.now()
        }
        
        # Store in cache
        gatherer._cache_intelligence(test_domain, test_data)
        
        # Retrieve from cache
        cached = gatherer._get_cached_intelligence(test_domain)
        
        assert cached is not None
        assert cached["risk_indicator"] == test_data["risk_indicator"]
        
        # Test cache expiration
        old_timestamp = datetime.now() - timedelta(hours=25)  # 25 hours old
        expired_data = test_data.copy()
        expired_data["timestamp"] = old_timestamp
        
        gatherer._cache_intelligence("expired_domain", expired_data)
        expired_cached = gatherer._get_cached_intelligence("expired_domain")
        
        # Should return None for expired cache (default 24 hour TTL)
        assert expired_cached is None
    
    def test_domain_specific_intelligence(self):
        """Test gathering intelligence for specific domains."""
        gatherer = RiskIntelligenceGatherer()
        
        domains = ["ai_safety", "blockchain_security", "iot_security", "cloud_native"]
        
        for domain in domains:
            intelligence = gatherer.gather_intelligence(
                domain=domain,
                timeframe_days=7
            )
            
            # Should return structured intelligence
            assert "risk_indicator" in intelligence
            assert "sentiment_indicator" in intelligence
            assert "key_incidents" in intelligence
            assert "trend" in intelligence
            assert "confidence" in intelligence
            
            # Confidence should be reasonable
            assert 0 <= intelligence["confidence"] <= 1.0
            
            # Trend should be categorical
            assert intelligence["trend"] in ["increasing", "decreasing", "stable", "volatile"]
    
    def test_trend_calculation(self):
        """Test calculation of risk trends from intelligence."""
        gatherer = RiskIntelligenceGatherer()
        
        # Create historical intelligence data
        historical_data = []
        for i in range(30):
            date = datetime.now() - timedelta(days=29 - i)
            data_point = {
                "date": date,
                "risk_indicator": 0.5 + (i * 0.01),  # Increasing trend
                "sentiment_indicator": 0.0,
                "volume_indicator": 0.5,
                "key_incidents": []
            }
            historical_data.append(data_point)
        
        trend = gatherer._calculate_trend(historical_data)
        
        # Should detect increasing trend
        assert trend["direction"] == "increasing"
        assert trend["slope"] > 0
        assert trend["confidence"] > 0.5
        
        # Test decreasing trend
        decreasing_data = []
        for i in range(30):
            date = datetime.now() - timedelta(days=29 - i)
            data_point = {
                "date": date,
                "risk_indicator": 0.8 - (i * 0.01),  # Decreasing trend
                "sentiment_indicator": 0.0,
                "volume_indicator": 0.5,
                "key_incidents": []
            }
            decreasing_data.append(data_point)
        
        decreasing_trend = gatherer._calculate_trend(decreasing_data)
        assert decreasing_trend["direction"] == "decreasing"
    
    def test_anomaly_detection(self):
        """Test detection of anomalies in intelligence data."""
        gatherer = RiskIntelligenceGatherer()
        
        # Create normal data with one anomaly
        normal_data = []
        for i in range(20):
            risk_indicator = 0.5 + 0.1 * (i % 7) / 7  # Weekly pattern
            normal_data.append({
                "date": datetime.now() - timedelta(days=19 - i),
                "risk_indicator": risk_indicator,
                "sentiment_indicator": 0.0,
                "volume_indicator": 0.5
            })
        
        # Add anomaly
        anomalous_day = normal_data[10].copy()
        anomalous_day["risk_indicator"] = 0.9  # Spike
        normal_data[10] = anomalous_day
        
        anomalies = gatherer._detect_anomalies(normal_data)
        
        # Should detect the anomaly
        assert len(anomalies) > 0
        assert any(abs(a["date"].day - anomalous_day["date"].day) <= 1 for a in anomalies)
    
    @pytest.mark.performance
    def test_intelligence_gathering_performance(self):
        """Test performance of intelligence gathering."""
        import time
        
        gatherer = RiskIntelligenceGatherer()
        
        # Configure minimal sources for performance test
        gatherer.configure_sources({
            'cve_database': {'enabled': True},
            'incident_reports': {'enabled': True},
            'industry_news': {'enabled': False},  # Disable slow sources
            'social_sentiment': {'enabled': False}
        })
        
        # Test multiple domains
        domains = ["ai_safety", "cloud_security", "supply_chain"]
        
        start_time = time.time()
        
        for domain in domains:
            intelligence = gatherer.gather_intelligence(
                domain=domain,
                timeframe_days=7,
                use_cache=False  # Force fresh collection
            )
            assert "risk_indicator" in intelligence
        
        end_time = time.time()
        total_time = end_time - start_time
        
        # Should process 3 domains in reasonable time
        assert total_time < 10.0, f"Too slow: {total_time:.2f} seconds for 3 domains"
    
    @pytest.mark.integration  
    def test_integration_with_forecasting(self):
        """Test integration with trend forecasting pattern."""
        from foundry.forecasting.risk_trend_predictor import RiskTrendPredictor
        
        gatherer = RiskIntelligenceGatherer()
        predictor = RiskTrendPredictor()
        
        # Gather intelligence for a domain
        intelligence = gatherer.gather_intelligence(
            domain="autonomous_vehicles",
            timeframe_days=90
        )
        
        # Convert intelligence to time series for forecasting
        # (In practice, you'd have historical intelligence data)
        dates = pd.date_range(start='2024-01-01', periods=90, freq='D')
        
        # Simulate risk indicator time series based on intelligence
        base_risk = 0.5
        if intelligence["trend"] == "increasing":
            trend = np.linspace(base_risk - 0.1, base_risk + 0.1, 90)
        elif intelligence["trend"] == "decreasing":
            trend = np.linspace(base_risk + 0.1, base_risk - 0.1, 90)
        else:
            trend = np.full(90, base_risk)
        
        # Add noise and spikes for incidents
        risk_series = trend + 0.05 * np.random.randn(90)
        
        # Add spikes for key incidents
        for incident in intelligence.get("key_incidents", []):
            if "date" in incident:
                # Find closest date in series
                incident_date = pd.to_datetime(incident["date"])
                if dates[0] <= incident_date <= dates[-1]:
                    idx = (dates - incident_date).abs().argmin()
                    risk_series[idx] += 0.2  # Incident spike
        
        risk_series = np.clip(risk_series, 0, 1)
        risk_time_series = pd.Series(risk_series, index=dates)
        
        # Forecast using trend predictor
        forecast_result = predictor.analyze_trends(risk_time_series, forecast_periods=30)
        
        # Intelligence should inform forecast
        forecast = forecast_result["forecast"]
        
        # Check that forecast direction aligns with intelligence trend
        if intelligence["trend"] == "increasing" and len(forecast) > 5:
            assert forecast.iloc[-1] > forecast.iloc[0], \
                "Forecast should increase when intelligence trend is increasing"
        elif intelligence["trend"] == "decreasing" and len(forecast) > 5:
            assert forecast.iloc[-1] < forecast.iloc[0], \
                "Forecast should decrease when intelligence trend is decreasing"
    
    def test_plundering_integrity(self):
        """Verify that stock analysis mathematical integrity is preserved."""
        gatherer = RiskIntelligenceGatherer()
        
        # The core technical analysis should follow:
        # 1. Moving averages for trend identification
        # 2. Volatility measures for risk assessment
        # 3. Volume analysis for significance
        # 4. Sentiment analysis for market psychology
        
        # Create test intelligence time series
        dates = pd.date_range(start='2024-01-01', periods=100, freq='D')
        
        # Simulate risk indicator with trend and noise
        trend = np.linspace(0.4, 0.6, 100)
        noise = 0.05 * np.random.randn(100)
        risk_indicators = trend + noise
        
        # Calculate technical indicators
        risk_series = pd.Series(risk_indicators, index=dates)
        
        # Moving average (adapted from stock analysis)
        short_ma = risk_series.rolling(window=10).mean()
        long_ma = risk_series.rolling(window=30).mean()
        
        # Risk RSI (Relative Strength Index)
        delta = risk_series.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        
        # Test that these calculations work
        assert len(short_ma) == len(risk_series)
        assert len(long_ma) == len(risk_series)
        assert len(rsi) == len(risk_series)
        
        # RSI should be between 0 and 100 (when defined)
        valid_rsi = rsi.dropna()
        if len(valid_rsi) > 0:
            assert valid_rsi.min() >= 0
            assert valid_rsi.max() <= 100
    
    @pytest.mark.validation
    def test_uurf_context_in_intelligence(self):
        """Test that intelligence considers UURF context."""
        gatherer = RiskIntelligenceGatherer()
        
        # Test intelligence gathering for different UURF domains
        uurf_domains = [
            {
                "domain": "autonomous_systems",
                "keywords": ["self-driving", "autonomous vehicle", "robot", "sensor failure"],
                "expected_system_types": ["autonomous", "hybrid"],
                "description": "Autonomous systems intelligence"
            },
            {
                "domain": "digital_platforms", 
                "keywords": ["api", "microservice", "cloud", "serverless", "container"],
                "expected_system_types": ["digital"],
                "description": "Digital platforms intelligence"
            },
            {
                "domain": "socio_technical",
                "keywords": ["regulation", "compliance", "governance", "policy", "ethics"],
                "expected_system_types": ["socio_technical"],
                "description": "Socio-technical systems intelligence"
            }
        ]
        
        for test_case in uurf_domains:
            # Configure gatherer for this domain
            gatherer.configure_sources({
                'industry_news': {
                    'enabled': True,
                    'keywords': test_case["keywords"]
                },
                'cve_database': {'enabled': True},
                'incident_reports': {'enabled': True}
            })
            
            # Gather intelligence
            intelligence = gatherer.gather_intelligence(
                domain=test_case["domain"],
                timeframe_days=7
            )
            
            # Intelligence should include UURF context
            assert "uurf_context" in intelligence
            
            # Should identify relevant system types
            context = intelligence["uurf_context"]
            assert "primary_system_types" in context
            
            for expected_type in test_case["expected_system_types"]:
                assert expected_type in context["primary_system_types"], \
                    f"Missing {expected_type} for {test_case['description']}"