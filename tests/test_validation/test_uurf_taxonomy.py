"""
Tests for UURF taxonomy validation and integrity.
"""
import pytest
from instruments.sceptre.classifier import UURF_SYSTEM_TYPES, UURF_FAILURE_MODES

class TestUURFTaxonomy:
    """Test UURF taxonomy integrity across the framework."""
    
    def test_taxonomy_completeness(self):
        """Test that UURF taxonomy is complete and well-defined."""
        # System types should cover all major technology categories
        expected_system_types = [
            "digital", "hybrid", "human_in_loop", 
            "autonomous", "embedded_iot", "socio_technical"
        ]
        
        for system_type in expected_system_types:
            assert system_type in UURF_SYSTEM_TYPES, f"Missing system type: {system_type}"
        
        # Failure modes should cover all major risk categories
        expected_failure_modes = [
            "technical", "incentive", "information",
            "coordination", "governance", "adversarial"
        ]
        
        for failure_mode in expected_failure_modes:
            assert failure_mode in UURF_FAILURE_MODES, f"Missing failure mode: {failure_mode}"
    
    def test_taxonomy_mutual_exclusivity(self):
        """Test that taxonomy categories are mutually exclusive where appropriate."""
        # Some categories should be mutually exclusive
        # (A system can't be both purely digital and have physical components)
        # But we allow multiple categories where appropriate
        
        # Test that definitions don't overlap confusingly
        system_definitions = list(UURF_SYSTEM_TYPES.values())
        
        # Check for obvious definition overlaps
        for i, def1 in enumerate(system_definitions):
            for j, def2 in enumerate(system_definitions):
                if i != j:
                    # Definitions shouldn't be identical
                    assert def1 != def2, f"Duplicate definitions for system types"
                    
                    # Check for excessive keyword overlap (more than 50%)
                    words1 = set(def1.lower().split())
                    words2 = set(def2.lower().split())
                    overlap = len(words1.intersection(words2))
                    total_unique = len(words1.union(words2))
                    
                    if total_unique > 0:
                        overlap_ratio = overlap / total_unique
                        assert overlap_ratio < 0.5, \
                            f"Definitions too similar: {overlap_ratio:.0%} overlap"
    
    def test_taxonomy_consistency_across_patterns(self):
        """Test that all patterns use UURF taxonomy consistently."""
        # This is a framework-level test
        # All patterns should:
        # 1. Use the same taxonomy terms
        # 2. Map features to appropriate categories
        # 3. Maintain category integrity in adaptations
        
        # We'll test by importing all patterns and checking their UURF usage
        
        # Import patterns (they should be available)
        try:
            from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
            from foundry.forecasting.risk_trend_predictor import RiskTrendPredictor
            from foundry.reliability.system_failure_predictor import SystemFailurePredictor
            from foundry.systems.systemic_risk_mapper import SystemicRiskMapper
            from core.intelligence.risk_intelligence_gatherer import RiskIntelligenceGatherer
            
            patterns = [
                ("RiskScorer", TechnologyRiskAssessment),
                ("TrendPredictor", RiskTrendPredictor),
                ("ReliabilityPredictor", SystemFailurePredictor),
                ("DependencyMapper", SystemicRiskMapper),
                ("IntelligenceGatherer", RiskIntelligenceGatherer)
            ]
            
            for pattern_name, pattern_class in patterns:
                # Check that pattern references UURF
                class_doc = pattern_class.__doc__ or ""
                
                # Should mention UURF or taxonomy
                assert "UURF" in class_doc or "taxonomy" in class_doc.lower(), \
                    f"{pattern_name} should reference UURF taxonomy"
                
                # Check that pattern has UURF integration
                instance = pattern_class()
                if hasattr(instance, 'uurf_system_types'):
                    # Should use valid UURF system types
                    for system_type in instance.uurf_system_types:
                        assert system_type in UURF_SYSTEM_TYPES, \
                            f"{pattern_name} uses invalid system type: {system_type}"
                
                if hasattr(instance, 'uurf_failure_modes'):
                    # Should use valid UURF failure modes
                    for failure_mode in instance.uurf_failure_modes:
                        assert failure_mode in UURF_FAILURE_MODES, \
                            f"{pattern_name} uses invalid failure mode: {failure_mode}"
                        
        except ImportError as e:
            pytest.skip(f"Cannot import patterns for taxonomy test: {e}")
    
    def test_taxonomy_evolution_tracking(self):
        """Test that taxonomy changes are tracked and documented."""
        # Taxonomy should have version information
        assert hasattr(UURF_SYSTEM_TYPES, '__version__') or \
               hasattr(UURF_FAILURE_MODES, '__version__'), \
               "Taxonomy should have version tracking"
        
        # Current taxonomy version (example)
        current_version = "1.0.0"
        
        # Check that patterns are compatible with current version
        # (This would be more elaborate in practice)
        
        # Document any taxonomy changes needed
        taxonomy_improvements = []
        
        # Example checks for taxonomy improvements
        if "human_in_loop" not in UURF_SYSTEM_TYPES:
            taxonomy_improvements.append("Add 'human_in_loop' system type")
        
        if "supply_chain" not in UURF_FAILURE_MODES:
            taxonomy_improvements.append("Consider adding 'supply_chain' failure mode")
        
        # Log improvements for future consideration
        if taxonomy_improvements:
            print(f"Taxonomy improvements suggested: {taxonomy_improvements}")
        
        # Taxonomy should be stable for framework consistency
        assert len(UURF_SYSTEM_TYPES) >= 5, "Taxonomy should have sufficient system types"
        assert len(UURF_FAILURE_MODES) >= 5, "Taxonomy should have sufficient failure modes"
    
    def test_taxonomy_mapping_validation(self):
        """Test that pattern adaptations correctly map to UURF taxonomy."""
        # Test specific mapping cases
        
        test_cases = [
            {
                "original_domain": "finance",
                "original_concept": "credit score",
                "uurf_mapping": "risk score",
                "validation": "Should map quantitative assessment"
            },
            {
                "original_domain": "marketing", 
                "original_concept": "customer churn",
                "uurf_mapping": "system failure",
                "validation": "Should map attrition/failure prediction"
            },
            {
                "original_domain": "operations",
                "original_concept": "supply chain node",
                "uurf_mapping": "system component",
                "validation": "Should map network nodes"
            },
            {
                "original_domain": "business",
                "original_concept": "sales seasonality",
                "uurf_mapping": "risk cyclicality",
                "validation": "Should map temporal patterns"
            }
        ]
        
        for test_case in test_cases:
            # Verify mapping makes sense
            original = test_case["original_concept"].lower()
            uurf = test_case["uurf_mapping"].lower()
            
            # Mapping should transform domain but preserve concept type
            if "score" in original:
                assert "score" in uurf or "assessment" in uurf, \
                    f"Score concepts should map to assessments: {test_case['validation']}"
            
            if "chain" in original or "network" in original:
                assert "component" in uurf or "dependency" in uurf or "system" in uurf, \
                    f"Network concepts should map to systems: {test_case['validation']}"
    
    def test_cross_pattern_taxonomy_alignment(self):
        """Test that taxonomy is used consistently across all patterns."""
        # Collect all UURF references from pattern outputs
        
        try:
            from instruments.sceptre.classifier import classify_incident
            from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
            
            # Test incident
            incident = "AI algorithm manipulation for profit"
            
            # Get classification
            classification = classify_incident(incident)
            classification_systems = [st[0] for st in classification["system_types"]]
            classification_failures = [fm[0] for fm in classification["failure_modes"]]
            
            # Get risk scoring with UURF context
            scorer = TechnologyRiskAssessment()
            system_data = {"system_complexity": 75, "user_scale": 50000}
            scoring = scorer.assess_system(system_data)
            
            if "uurf_context" in scoring:
                scoring_systems = scoring["uurf_context"].get("system_types", [])
                scoring_failures = scoring["uurf_context"].get("failure_modes", [])
                
                # Check alignment
                # Systems identified in classification should be plausible in scoring
                for system in classification_systems:
                    # Digital systems from classification should be in scoring if appropriate
                    if system == "digital":
                        # Digital systems are common, should often appear
                        assert "digital" in scoring_systems or len(scoring_systems) == 0
                
                # Failure modes should align
                common_failures = set(classification_failures).intersection(set(scoring_failures))
                if classification_failures and scoring_failures:
                    # Should have some overlap in identified failure modes
                    assert len(common_failures) > 0 or \
                           len(classification_failures) == 0 or \
                           len(scoring_failures) == 0
            
        except ImportError as e:
            pytest.skip(f"Cannot test cross-pattern alignment: {e}")
    
    @pytest.mark.validation
    def test_taxonomy_coverage_analysis(self):
        """Analyze taxonomy coverage across real-world incidents."""
        # Test with diverse incident descriptions
        test_incidents = [
            "Zero-day vulnerability in web server software",
            "Cryptocurrency exchange hack stealing $100M",
            "Autonomous delivery robot causes sidewalk obstruction",
            "Social media algorithm promotes harmful content to minors",
            "IoT botnet launches DDoS attack on internet infrastructure",
            "Cloud configuration error exposes customer data",
            "AI hiring tool discriminates against certain demographics",
            "Smart contract bug allows infinite token minting",
            "Self-driving car fails in heavy rain conditions",
            "Data poisoning attack corrupts ML training data"
        ]
        
        from instruments.sceptre.classifier import classify_incident
        
        coverage_stats = {
            "system_types": set(),
            "failure_modes": set(),
            "incidents_covered": 0,
            "incidents_missing_categories": 0
        }
        
        for incident in test_incidents:
            result = classify_incident(incident)
            
            system_types = [st[0] for st in result["system_types"]]
            failure_modes = [fm[0] for fm in result["failure_modes"]]
            
            # Update coverage
            coverage_stats["system_types"].update(system_types)
            coverage_stats["failure_modes"].update(failure_modes)
            
            # Check if incident is well-categorized
            if len(system_types) > 0 and len(failure_modes) > 0:
                coverage_stats["incidents_covered"] += 1
            else:
                coverage_stats["incidents_missing_categories"] += 1
        
        # Analyze coverage
        total_system_types = len(UURF_SYSTEM_TYPES)
        total_failure_modes = len(UURF_FAILURE_MODES)
        
        covered_system_types = len(coverage_stats["system_types"])
        covered_failure_modes = len(coverage_stats["failure_modes"])
        
        system_coverage = covered_system_types / total_system_types
        failure_coverage = covered_failure_modes / total_failure_modes
        incident_coverage = coverage_stats["incidents_covered"] / len(test_incidents)
        
        print(f"\nTaxonomy Coverage Analysis:")
        print(f"System Types: {covered_system_types}/{total_system_types} ({system_coverage:.0%})")
        print(f"Failure Modes: {covered_failure_modes}/{total_failure_modes} ({failure_coverage:.0%})")
        print(f"Incidents Well-Categorized: {incident_coverage:.0%}")
        
        # Coverage thresholds
        assert system_coverage >= 0.8, f"Insufficient system type coverage: {system_coverage:.0%}"
        assert failure_coverage >= 0.8, f"Insufficient failure mode coverage: {failure_coverage:.0%}"
        assert incident_coverage >= 0.9, f"Too many incidents poorly categorized: {incident_coverage:.0%}"
    
    def test_taxonomy_extensibility(self):
        """Test that taxonomy can be extended without breaking existing patterns."""
        # Taxonomy should allow for future extensions
        
        # Current taxonomy
        current_systems = set(UURF_SYSTEM_TYPES.keys())
        current_failures = set(UURF_FAILURE_MODES.keys())
        
        # Proposed extensions (examples)
        proposed_system_extensions = ["quantum", "biological_digital", "swarm"]
        proposed_failure_extensions = ["environmental", "temporal", "emergent"]
        
        # Check that extensions don't conflict with existing
        for extension in proposed_system_extensions:
            assert extension not in current_systems, \
                f"Proposed system extension '{extension}' already exists"
            
            # Check naming conventions
            assert extension.islower(), "System types should be lowercase"
            assert "_" in extension or extension.isalpha(), \
                "System types should use snake_case or single words"
        
        for extension in proposed_failure_extensions:
            assert extension not in current_failures, \
                f"Proposed failure extension '{extension}' already exists"
            
            # Check naming conventions
            assert extension.islower(), "Failure modes should be lowercase"
            assert "_" in extension or extension.isalpha(), \
                "Failure modes should use snake_case or single words"
        
        # Test backward compatibility
        # Adding new categories shouldn't break existing mappings
        
        # Simulate extended taxonomy
        extended_systems = current_systems.union(set(proposed_system_extensions[:1]))
        extended_failures = current_failures.union(set(proposed_failure_extensions[:1]))
        
        # Verify existing categories still work
        for system in ["digital", "autonomous", "socio_technical"]:
            assert system in extended_systems, \
                f"Existing system type '{system}' missing from extended taxonomy"
        
        for failure in ["technical", "adversarial", "governance"]:
            assert failure in extended_failures, \
                f"Existing failure mode '{failure}' missing from extended taxonomy"
        
        print(f"\nTaxonomy extensibility check passed.")
        print(f"Can add {len(proposed_system_extensions)} new system types")
        print(f"Can add {len(proposed_failure_extensions)} new failure modes")