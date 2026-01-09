"""
Tests for Systemic Dependency pattern.
"""
import pytest
import networkx as nx
import json
from foundry.systems.systemic_risk_mapper import SystemicRiskMapper

class TestSystemicDependency:
    """Test the systemic dependency mapping pattern."""
    
    def test_mapper_initialization(self):
        """Test that mapper initializes correctly."""
        mapper = SystemicRiskMapper()
        assert mapper is not None
        assert hasattr(mapper, 'graph')
        assert hasattr(mapper, 'risk_metrics')
    
    def test_graph_building(self, sample_dependency_graph):
        """Test building dependency graph from architecture."""
        mapper = SystemicRiskMapper()
        
        graph = mapper.build_dependency_graph(sample_dependency_graph)
        
        # Should create a networkx graph
        assert isinstance(graph, nx.DiGraph)
        
        # Should have correct number of nodes
        assert len(graph.nodes()) == len(sample_dependency_graph)
        
        # Should have correct dependencies
        assert graph.has_edge("web_server", "database")
        assert graph.has_edge("web_server", "cache")
        assert graph.has_edge("database", "storage")
    
    def test_critical_path_identification(self, sample_dependency_graph):
        """Test identification of critical paths."""
        mapper = SystemicRiskMapper()
        
        analysis = mapper.analyze_architecture(sample_dependency_graph)
        
        assert "critical_paths" in analysis
        assert "single_points_of_failure" in analysis
        
        # Database should be on critical path
        critical_paths = analysis["critical_paths"]
        assert any("database" in path for path in critical_paths)
        
        # Storage should be a single point of failure
        spof = analysis["single_points_of_failure"]
        assert "storage" in spof
    
    def test_cascade_effect_modeling(self, sample_dependency_graph):
        """Test modeling of failure cascade effects."""
        mapper = SystemicRiskMapper()
        
        # Simulate storage failure
        cascade_result = mapper.simulate_cascade_effect(
            sample_dependency_graph,
            failed_component="storage"
        )
        
        assert "affected_components" in cascade_result
        assert "cascade_depth" in cascade_result
        assert "business_impact" in cascade_result
        
        # Storage failure should affect many components
        affected = cascade_result["affected_components"]
        assert "database" in affected
        assert "web_server" in affected  # Through database
        assert "auth_service" in affected  # Through database
        
        # Should calculate business impact
        assert cascade_result["business_impact"] > 0
    
    def test_resilience_scoring(self, sample_dependency_graph):
        """Test calculation of system resilience score."""
        mapper = SystemicRiskMapper()
        
        analysis = mapper.analyze_architecture(sample_dependency_graph)
        
        assert "resilience_score" in analysis
        assert "vulnerability_score" in analysis
        
        # Scores should be between 0 and 1
        assert 0 <= analysis["resilience_score"] <= 1.0
        assert 0 <= analysis["vulnerability_score"] <= 1.0
        
        # Resilience and vulnerability should be complementary
        assert abs((1 - analysis["resilience_score"]) - analysis["vulnerability_score"]) < 0.1
    
    def test_dependency_analysis(self):
        """Test detailed dependency analysis."""
        mapper = SystemicRiskMapper()
        
        # Create a more complex architecture
        complex_architecture = {
            "load_balancer": {
                "dependencies": ["web_server_1", "web_server_2"],
                "failure_impact": "HIGH",
                "recovery_time_minutes": 10
            },
            "web_server_1": {
                "dependencies": ["app_server", "cache"],
                "failure_impact": "HIGH",
                "recovery_time_minutes": 15
            },
            "web_server_2": {
                "dependencies": ["app_server", "cache"],
                "failure_impact": "HIGH",
                "recovery_time_minutes": 15
            },
            "app_server": {
                "dependencies": ["database", "message_queue"],
                "failure_impact": "CRITICAL",
                "recovery_time_minutes": 30
            },
            "database": {
                "dependencies": ["storage"],
                "failure_impact": "CRITICAL",
                "recovery_time_minutes": 120
            },
            "cache": {
                "dependencies": [],
                "failure_impact": "MEDIUM",
                "recovery_time_minutes": 5
            },
            "message_queue": {
                "dependencies": [],
                "failure_impact": "HIGH",
                "recovery_time_minutes": 20
            },
            "storage": {
                "dependencies": [],
                "failure_impact": "CRITICAL",
                "recovery_time_minutes": 240
            }
        }
        
        analysis = mapper.analyze_architecture(complex_architecture)
        
        # Should identify redundancy (web servers)
        assert "redundant_components" in analysis
        redundant = analysis["redundant_components"]
        assert "web_server" in redundant.get("description", "").lower()
        
        # Should identify critical chain
        assert "critical_chain" in analysis
        critical_chain = analysis["critical_chain"]
        assert len(critical_chain) > 0
        assert "database" in critical_chain or "storage" in critical_chain
    
    def test_impact_calculation(self, sample_dependency_graph):
        """Test business impact calculation."""
        mapper = SystemicRiskMapper()
        
        # Test impact of different component failures
        test_cases = [
            ("cache", "LOW", "Cache failure should have low impact"),
            ("web_server", "HIGH", "Web server failure should have high impact"),
            ("database", "CRITICAL", "Database failure should have critical impact"),
            ("storage", "CRITICAL", "Storage failure should have critical impact")
        ]
        
        for component, expected_impact, description in test_cases:
            cascade = mapper.simulate_cascade_effect(sample_dependency_graph, component)
            impact_score = cascade["business_impact"]
            
            # Convert expected impact to numeric score
            impact_scores = {"LOW": 0.3, "MEDIUM": 0.5, "HIGH": 0.7, "CRITICAL": 0.9}
            expected_score = impact_scores.get(expected_impact, 0.5)
            
            # Allow some tolerance
            assert abs(impact_score - expected_score) < 0.3, \
                f"{description}: expected ~{expected_score}, got {impact_score}"
    
    def test_recovery_analysis(self, sample_dependency_graph):
        """Test recovery time and sequencing analysis."""
        mapper = SystemicRiskMapper()
        
        analysis = mapper.analyze_architecture(sample_dependency_graph)
        
        assert "recovery_sequence" in analysis
        assert "bottleneck_recovery" in analysis
        
        recovery_seq = analysis["recovery_sequence"]
        
        # Recovery should start with dependencies
        if len(recovery_seq) > 1:
            # Storage (long recovery) should come before database
            if "storage" in recovery_seq and "database" in recovery_seq:
                storage_idx = recovery_seq.index("storage")
                database_idx = recovery_seq.index("database")
                assert storage_idx < database_idx, "Dependencies should be recovered first"
    
    def test_edge_cases(self):
        """Test edge cases in dependency analysis."""
        mapper = SystemicRiskMapper()
        
        # Test 1: Empty architecture
        empty_architecture = {}
        analysis = mapper.analyze_architecture(empty_architecture)
        assert analysis["resilience_score"] == 1.0  # Nothing to fail
        
        # Test 2: Single component
        single_component = {
            "standalone": {
                "dependencies": [],
                "failure_impact": "HIGH",
                "recovery_time_minutes": 10
            }
        }
        analysis = mapper.analyze_architecture(single_component)
        assert "standalone" in analysis["single_points_of_failure"]
        
        # Test 3: Circular dependency
        circular = {
            "A": {"dependencies": ["B"], "failure_impact": "HIGH", "recovery_time_minutes": 10},
            "B": {"dependencies": ["A"], "failure_impact": "HIGH", "recovery_time_minutes": 10}
        }
        analysis = mapper.analyze_architecture(circular)
        # Both should be single points of failure
        assert len(analysis["single_points_of_failure"]) == 2
        
        # Test 4: Deep dependency chain
        deep_chain = {}
        prev = None
        for i in range(10):
            node_name = f"node_{i}"
            deps = [prev] if prev else []
            deep_chain[node_name] = {
                "dependencies": deps,
                "failure_impact": "MEDIUM",
                "recovery_time_minutes": 5
            }
            prev = node_name
        
        analysis = mapper.analyze_architecture(deep_chain)
        # Should have deep cascade potential
        assert analysis["max_cascade_depth"] >= 9
    
    @pytest.mark.performance
    def test_analysis_performance(self):
        """Test performance with large dependency graphs."""
        import time
        
        mapper = SystemicRiskMapper()
        
        # Create large random dependency graph
        n_components = 500
        architecture = {}
        
        for i in range(n_components):
            component_name = f"component_{i}"
            # Each component depends on 0-5 random other components
            n_deps = min(5, int(np.random.exponential(2)))
            dependencies = []
            
            if n_deps > 0 and i > 0:
                possible_deps = [f"component_{j}" for j in range(i)]
                dependencies = list(np.random.choice(possible_deps, size=n_deps, replace=False))
            
            architecture[component_name] = {
                "dependencies": dependencies,
                "failure_impact": np.random.choice(["LOW", "MEDIUM", "HIGH", "CRITICAL"]),
                "recovery_time_minutes": np.random.randint(1, 240)
            }
        
        start_time = time.time()
        
        analysis = mapper.analyze_architecture(architecture)
        
        end_time = time.time()
        processing_time = end_time - start_time
        
        # Should process 500 nodes in reasonable time
        assert processing_time < 10.0, f"Too slow: {processing_time:.2f} seconds for {n_components} nodes"
        
        # Should produce analysis results
        assert "resilience_score" in analysis
        assert "critical_paths" in analysis
    
    @pytest.mark.integration
    def test_integration_with_reliability(self, sample_dependency_graph):
        """Test integration with reliability prediction pattern."""
        from foundry.reliability.system_failure_predictor import SystemFailurePredictor
        
        mapper = SystemicRiskMapper()
        reliability_predictor = SystemFailurePredictor()
        
        # Analyze architecture to identify critical components
        architecture_analysis = mapper.analyze_architecture(sample_dependency_graph)
        critical_components = architecture_analysis["single_points_of_failure"]
        
        # For each critical component, predict failure probability
        component_reliability = {}
        
        for component in critical_components:
            # Map component characteristics to reliability features
            component_data = sample_dependency_graph[component]
            
            reliability_features = {
                "system_age_days": 365,  # Assume 1 year
                "update_frequency_days": 30,
                "complexity_score": 0.7 if component in ["database", "storage"] else 0.5,
                "dependency_count": len(component_data.get("dependencies", [])),
                "previous_failures": 1 if component == "database" else 0,
                "team_size": 3,
                "monitoring_coverage": 0.8 if component in critical_components else 0.5
            }
            
            # Predict failure probability
            reliability_result = reliability_predictor.predict_failure(
                reliability_features,
                horizon_days=30
            )
            
            component_reliability[component] = {
                "failure_probability": reliability_result["failure_probability"],
                "expected_ttf": reliability_result["expected_time_to_failure"],
                "risk_factors": reliability_result["key_risk_factors"]
            }
        
        # Critical components should have reasonable failure probabilities
        for component, reliability in component_reliability.items():
            assert 0 <= reliability["failure_probability"] <= 1.0
            assert reliability["expected_ttf"] > 0
        
        # Calculate systemic risk considering component reliability
        systemic_risk = mapper.calculate_systemic_risk(
            sample_dependency_graph,
            component_reliability
        )
        
        assert "systemic_failure_probability" in systemic_risk
        assert "expected_system_downtime" in systemic_risk
        assert "mitigation_priority" in systemic_risk
    
    def test_plundering_integrity(self):
        """Verify that supply chain mathematical integrity is preserved."""
        mapper = SystemicRiskMapper()
        
        # The core network analysis should follow supply chain principles:
        # 1. Critical path = longest path through network (bottleneck)
        # 2. Resilience = redundancy + recovery capacity
        # 3. Cascade effect = percolation through dependency network
        
        # Create a simple serial chain (least resilient)
        serial_chain = {
            "A": {"dependencies": ["B"], "failure_impact": "HIGH", "recovery_time_minutes": 10},
            "B": {"dependencies": ["C"], "failure_impact": "HIGH", "recovery_time_minutes": 10},
            "C": {"dependencies": [], "failure_impact": "HIGH", "recovery_time_minutes": 10}
        }
        
        # Create a parallel redundant system (more resilient)
        parallel_system = {
            "load_balancer": {
                "dependencies": ["server_1", "server_2"],
                "failure_impact": "HIGH",
                "recovery_time_minutes": 10
            },
            "server_1": {
                "dependencies": ["database"],
                "failure_impact": "MEDIUM",
                "recovery_time_minutes": 15
            },
            "server_2": {
                "dependencies": ["database"],
                "failure_impact": "MEDIUM",
                "recovery_time_minutes": 15
            },
            "database": {
                "dependencies": [],
                "failure_impact": "CRITICAL",
                "recovery_time_minutes": 30
            }
        }
        
        serial_analysis = mapper.analyze_architecture(serial_chain)
        parallel_analysis = mapper.analyze_architecture(parallel_system)
        
        # Parallel system should be more resilient
        assert parallel_analysis["resilience_score"] > serial_analysis["resilience_score"]
        
        # Serial chain should have more single points of failure
        assert len(serial_analysis["single_points_of_failure"]) > \
               len(parallel_analysis["single_points_of_failure"])
    
    @pytest.mark.validation
    def test_uurf_context_in_dependencies(self):
        """Test that dependency analysis considers UURF context."""
        mapper = SystemicRiskMapper()
        
        # Different system types have different dependency patterns
        test_architectures = [
            {
                "name": "digital_microservices",
                "components": {
                    "api_gateway": {
                        "dependencies": ["user_service", "product_service", "order_service"],
                        "failure_impact": "HIGH",
                        "recovery_time_minutes": 15,
                        "system_type": "digital"
                    },
                    "user_service": {
                        "dependencies": ["auth_service", "database"],
                        "failure_impact": "HIGH",
                        "recovery_time_minutes": 20,
                        "system_type": "digital"
                    },
                    # ... more digital components
                },
                "expected_pattern": "distributed_dependencies",
                "description": "Digital microservices with distributed dependencies"
            },
            {
                "name": "socio_technical_platform",
                "components": {
                    "content_moderation": {
                        "dependencies": ["ai_classifier", "human_review_queue", "policy_engine"],
                        "failure_impact": "CRITICAL",
                        "recovery_time_minutes": 60,
                        "system_type": "socio_technical"
                    },
                    "ai_classifier": {
                        "dependencies": ["model_serving", "training_pipeline"],
                        "failure_impact": "HIGH",
                        "recovery_time_minutes": 30,
                        "system_type": "digital"
                    },
                    "human_review_queue": {
                        "dependencies": ["workforce_management", "ui_dashboard"],
                        "failure_impact": "HIGH",
                        "recovery_time_minutes": 120,  # Humans take time
                        "system_type": "socio_technical"
                    }
                },
                "expected_pattern": "mixed_recovery_times",
                "description": "Socio-technical system with mixed recovery times"
            }
        ]
        
        for test_case in test_architectures:
            analysis = mapper.analyze_architecture(test_case["components"])
            
            # Check that analysis captures expected patterns
            if test_case["expected_pattern"] == "distributed_dependencies":
                # Should have multiple critical paths
                assert len(analysis["critical_paths"]) > 1
            elif test_case["expected_pattern"] == "mixed_recovery_times":
                # Should have wide range of recovery times
                recovery_times = [
                    test_case["components"][c]["recovery_time_minutes"]
                    for c in test_case["components"]
                ]
                assert max(recovery_times) - min(recovery_times) > 60