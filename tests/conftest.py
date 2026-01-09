"""
Shared pytest fixtures and configuration for Risk-Throne tests.
"""
import pytest
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import os

@pytest.fixture
def sample_incident_descriptions():
    """Sample incident descriptions for testing classification."""
    return {
        "ai_trading_exploit": "AI trading algorithm exploited due to oracle manipulation",
        "smart_contract_hack": "Smart contract vulnerability leads to $50M DeFi hack",
        "autonomous_vehicle_failure": "Autonomous vehicle fails to recognize pedestrian in fog",
        "social_media_misinformation": "Social media algorithm amplifies misinformation before election",
        "iot_botnet": "IoT device botnet launches DDoS attack on critical infrastructure",
        "governance_failure": "Regulatory compliance failure in banking algorithm due to unclear accountability",
    }

@pytest.fixture
def sample_system_data():
    """Sample system data for testing risk scoring."""
    return {
        "digital_simple": {
            "system_complexity": 35,
            "user_scale": 1000,
            "dependency_count": 5,
            "incident_history": 0,
            "team_experience": 8.5,
            "update_frequency_days": 7,
            "code_coverage": 0.85
        },
        "socio_technical_complex": {
            "system_complexity": 85,
            "user_scale": 1000000,
            "dependency_count": 75,
            "incident_history": 3,
            "team_experience": 2.5,
            "update_frequency_days": 90,
            "code_coverage": 0.45
        },
        "autonomous_critical": {
            "system_complexity": 95,
            "user_scale": 50000,
            "dependency_count": 45,
            "incident_history": 1,
            "team_experience": 4.0,
            "update_frequency_days": 30,
            "code_coverage": 0.70
        }
    }

@pytest.fixture
def historical_risk_data():
    """Generate historical risk data for trend analysis testing."""
    dates = pd.date_range(start='2024-01-01', end='2024-06-01', freq='D')
    n = len(dates)
    
    # Create realistic risk patterns
    np.random.seed(42)
    base_trend = np.linspace(0.3, 0.6, n)  # Gradual increase
    seasonality = 0.1 * np.sin(np.linspace(0, 4*np.pi, n))  # Quarterly cycles
    noise = 0.05 * np.random.randn(n)  # Random noise
    
    risk_scores = base_trend + seasonality + noise
    risk_scores = np.clip(risk_scores, 0, 1)  # Keep in 0-1 range
    
    return pd.DataFrame({
        'date': dates,
        'risk_score': risk_scores,
        'incident_count': np.random.poisson(2, n) + (risk_scores > 0.7).astype(int) * 3
    })

@pytest.fixture
def sample_dependency_graph():
    """Sample dependency graph for systemic risk testing."""
    return {
        "web_server": {
            "dependencies": ["database", "cache", "auth_service"],
            "failure_impact": "HIGH",
            "recovery_time_minutes": 15,
            "system_type": "digital"
        },
        "database": {
            "dependencies": ["storage", "backup_service"],
            "failure_impact": "CRITICAL",
            "recovery_time_minutes": 120,
            "system_type": "digital"
        },
        "cache": {
            "dependencies": [],
            "failure_impact": "MEDIUM",
            "recovery_time_minutes": 5,
            "system_type": "digital"
        },
        "auth_service": {
            "dependencies": ["database", "logging"],
            "failure_impact": "HIGH",
            "recovery_time_minutes": 30,
            "system_type": "digital"
        },
        "storage": {
            "dependencies": [],
            "failure_impact": "CRITICAL",
            "recovery_time_minutes": 240,
            "system_type": "digital"
        },
        "backup_service": {
            "dependencies": ["storage"],
            "failure_impact": "LOW",
            "recovery_time_minutes": 60,
            "system_type": "digital"
        },
        "logging": {
            "dependencies": ["storage"],
            "failure_impact": "LOW",
            "recovery_time_minutes": 10,
            "system_type": "digital"
        }
    }

@pytest.fixture
def uurf_taxonomy():
    """UURF taxonomy for validation testing."""
    return {
        "system_types": {
            "digital": "Software-only systems",
            "hybrid": "Digital systems with physical interaction",
            "autonomous": "Systems acting independently",
            "embedded_iot": "Resource-constrained devices",
            "socio_technical": "Systems in institutions/markets"
        },
        "failure_modes": {
            "technical": "Errors in code/hardware/integration",
            "incentive": "Optimization against intended goals",
            "information": "Incomplete/delayed/biased information",
            "coordination": "Multiple actors unable to align",
            "governance": "Weak oversight or unclear accountability",
            "adversarial": "Deliberate misuse or manipulation"
        }
    }

@pytest.fixture
def mock_external_apis():
    """Mock external APIs for intelligence gathering tests."""
    class MockCVEAPI:
        def get_recent_vulnerabilities(self, days=30):
            return [
                {"id": "CVE-2024-1234", "severity": "HIGH", "products": ["web_server", "database"]},
                {"id": "CVE-2024-5678", "severity": "MEDIUM", "products": ["cache"]}
            ]
    
    class MockIncidentAPI:
        def get_industry_incidents(self, domain, timeframe_days):
            return [
                {"title": "Major cloud provider outage", "impact": "HIGH", "date": "2024-05-15"},
                {"title": "Supply chain attack on open source", "impact": "MEDIUM", "date": "2024-05-10"}
            ]
    
    return {
        "cve_api": MockCVEAPI(),
        "incident_api": MockIncidentAPI()
    }

# Configuration
def pytest_configure(config):
    """Configure pytest for Risk-Throne tests."""
    config.addinivalue_line(
        "markers", "performance: mark test as performance benchmark"
    )
    config.addinivalue_line(
        "markers", "integration: mark test as integration test"
    )
    config.addinivalue_line(
        "markers", "validation: mark test as UURF validation test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow (skip in CI)"
    )

def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--run-slow",
        action="store_true",
        default=False,
        help="run slow tests"
    )

def pytest_collection_modifyitems(config, items):
    """Skip slow tests unless --run-slow is given."""
    if config.getoption("--run-slow"):
        return
    
    skip_slow = pytest.mark.skip(reason="need --run-slow option to run")
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(skip_slow)