"""
Mock external APIs for testing intelligence gathering.
"""

class MockCVEAPI:
    """Mock CVE database API."""
    
    def __init__(self):
        self.cve_data = [
            {
                "cve_id": "CVE-2024-12345",
                "cvss_score": 8.5,
                "description": "Critical vulnerability in web framework",
                "published_date": "2024-01-15",
                "affected_products": ["web_server", "app_server"],
                "severity": "CRITICAL"
            },
            {
                "cve_id": "CVE-2024-67890",
                "cvss_score": 6.2,
                "description": "Medium severity issue in database driver",
                "published_date": "2024-01-10",
                "affected_products": ["database"],
                "severity": "MEDIUM"
            },
            {
                "cve_id": "CVE-2024-54321",
                "cvss_score": 9.1,
                "description": "Remote code execution in authentication library",
                "published_date": "2024-01-05",
                "affected_products": ["auth_service", "api_gateway"],
                "severity": "CRITICAL"
            }
        ]
    
    def get_recent_vulnerabilities(self, days=30, min_severity=None):
        """Get recent vulnerabilities."""
        results = self.cve_data.copy()
        
        if min_severity:
            severity_map = {"LOW": 0, "MEDIUM": 4, "HIGH": 7, "CRITICAL": 9}
            min_score = severity_map.get(min_severity, 0)
            results = [cve for cve in results if cve["cvss_score"] >= min_score]
        
        return results
    
    def get_vulnerabilities_by_product(self, product_name):
        """Get vulnerabilities affecting specific product."""
        return [cve for cve in self.cve_data if product_name in cve["affected_products"]]


class MockIncidentAPI:
    """Mock incident reporting API."""
    
    def __init__(self):
        self.incidents = [
            {
                "id": "INC-2024-001",
                "title": "Major cloud provider outage affects multiple regions",
                "date": "2024-01-15",
                "severity": "HIGH",
                "affected_domains": ["cloud_compute", "cloud_storage"],
                "description": "Extended downtime due to network configuration error",
                "impact_score": 0.8,
                "recovery_time_hours": 4
            },
            {
                "id": "INC-2024-002",
                "title": "Supply chain attack compromises open-source package",
                "date": "2024-01-10",
                "severity": "CRITICAL",
                "affected_domains": ["software_supply_chain", "package_management"],
                "description": "Malicious code injected into widely used library",
                "impact_score": 0.9,
                "recovery_time_hours": 48
            },
            {
                "id": "INC-2024-003",
                "title": "Data breach at financial technology company",
                "date": "2024-01-05",
                "severity": "HIGH",
                "affected_domains": ["financial_services", "data_protection"],
                "description": "Unauthorized access to customer PII",
                "impact_score": 0.7,
                "recovery_time_hours": 72
            }
        ]
    
    def get_industry_incidents(self, domain=None, timeframe_days=30, min_severity=None):
        """Get industry incidents."""
        results = self.incidents.copy()
        
        if domain:
            results = [inc for inc in results if domain in inc["affected_domains"]]
        
        if min_severity:
            severity_order = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
            min_index = severity_order.index(min_severity) if min_severity in severity_order else 0
            results = [inc for inc in results if severity_order.index(inc["severity"]) >= min_index]
        
        return results


class MockNewsAPI:
    """Mock news and article API."""
    
    def __init__(self):
        self.articles = [
            {
                "title": "New AI Safety Regulations Announced by Government",
                "content": "The government has introduced new regulations for AI safety...",
                "date": "2024-01-20",
                "source": "Tech Policy Review",
                "sentiment_score": 0.3,
                "keywords": ["ai", "regulation", "safety", "governance"],
                "domain": "ai_safety"
            },
            {
                "title": "Critical Zero-Day Vulnerability Patched",
                "content": "Security researchers have discovered and patched a critical vulnerability...",
                "date": "2024-01-18",
                "source": "Security Bulletin",
                "sentiment_score": -0.2,
                "keywords": ["vulnerability", "patch", "security", "critical"],
                "domain": "cybersecurity"
            },
            {
                "title": "Autonomous Vehicle Standards Updated",
                "content": "Industry consortium releases updated safety standards for autonomous vehicles...",
                "date": "2024-01-12",
                "source": "Automotive Tech",
                "sentiment_score": 0.4,
                "keywords": ["autonomous", "vehicles", "safety", "standards"],
                "domain": "autonomous_systems"
            }
        ]
    
    def get_articles_by_keywords(self, keywords, timeframe_days=30):
        """Get articles containing specified keywords."""
        results = []
        for article in self.articles:
            if any(keyword.lower() in article["content"].lower() for keyword in keywords):
                results.append(article)
        
        return results
    
    def get_articles_by_domain(self, domain, timeframe_days=30):
        """Get articles for specific domain."""
        return [article for article in self.articles if article["domain"] == domain]