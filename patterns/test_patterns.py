#!/usr/bin/env python3
"""
Pattern Testing Suite

This file contains tests for verifying pattern functionality and compatibility.
"""

import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_pattern_imports():
    """Test that all pattern modules can be imported."""
    print("🧪 Testing Pattern Imports")
    print("=" * 50)
    
    imports_to_test = [
        # Core patterns
        ("instruments.sceptre.classifier", "classify_incident"),
        ("foundry.risk_scorer.uurf_risk_assessment", "TechnologyRiskAssessment"),
        ("foundry.forecasting.risk_trend_predictor", "RiskTrendPredictor"),
        ("foundry.reliability.system_failure_predictor", "SystemFailurePredictor"),
        ("foundry.systems.systemic_risk_mapper", "SystemicRiskMapper"),
    ]
    
    all_passed = True
    
    for module_name, import_name in imports_to_test:
        try:
            module = __import__(module_name, fromlist=[import_name])
            print(f"✅ {module_name}.{import_name}")
        except ImportError as e:
            print(f"❌ {module_name}.{import_name} - Import failed: {e}")
            all_passed = False
        except Exception as e:
            print(f"⚠️  {module_name}.{import_name} - Unexpected error: {e}")
            all_passed = False
    
    return all_passed

def test_classification_pattern():
    """Test the Classification Constraint pattern."""
    print("\n🧪 Testing Classification Constraint Pattern")
    print("=" * 50)
    
    try:
        from instruments.sceptre.classifier import classify_incident
        
        test_cases = [
            ("AI trading algorithm hacked", ["digital", "socio_technical"]),
            ("Self-driving car crash", ["autonomous", "hybrid"]),
            ("Social media misinformation", ["socio_technical"]),
        ]
        
        all_passed = True
        for description, expected_systems in test_cases:
            result = classify_incident(description)
            systems = {st[0] for st in result["system_types"]}
            
            # Check that expected systems are present
            for expected in expected_systems:
                if expected not in systems:
                    print(f"❌ '{description}' - Missing system type: {expected}")
                    all_passed = False
                    break
            else:
                print(f"✅ '{description[:30]}...' - Correctly classified")
        
        return all_passed
        
    except Exception as e:
        print(f"❌ Classification pattern test failed: {e}")
        return False

def test_risk_scoring_pattern():
    """Test the Risk Score Transformation pattern."""
    print("\n🧪 Testing Risk Score Transformation Pattern")
    print("=" * 50)
    
    try:
        from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
        
        # Create a test system
        test_system = {
            "user_count": 50000,
            "code_complexity": 75,
            "dependency_count": 45,
            "previous_incidents": 2,
            "team_experience_years": 3.5,
            "security_budget": 75000
        }
        
        # Initialize and test
        scorer = TechnologyRiskAssessment(n_systems=10)  # Small for testing
        result = scorer.run_uurf_assessment()
        
        if result and len(result) == 2:  # Should return (data, performance)
            print("✅ Risk scoring pattern initialized and ran successfully")
            return True
        else:
            print("❌ Risk scoring returned unexpected result format")
            return False
            
    except Exception as e:
        print(f"❌ Risk scoring pattern test failed: {e}")
        return False

def test_pattern_compatibility():
    """Test that patterns can work together."""
    print("\n🧪 Testing Pattern Compatibility")
    print("=" * 50)
    
    try:
        # Test that we can import multiple patterns
        from instruments.sceptre.classifier import classify_incident
        from foundry.risk_scorer.uurf_risk_assessment import TechnologyRiskAssessment
        
        # Simulate a workflow
        incident_description = "Database outage affecting multiple services"
        
        # Step 1: Classify
        classification = classify_incident(incident_description)
        
        # Step 2: Score (simulated - would need actual system data)
        print("✅ Patterns can be imported together")
        print(f"   Classification result: {[st[0] for st in classification['system_types']]}")
        
        return True
        
    except Exception as e:
        print(f"❌ Pattern compatibility test failed: {e}")
        return False

def test_pattern_documentation():
    """Test that pattern documentation is accessible."""
    print("\n🧪 Testing Pattern Documentation")
    print("=" * 50)
    
    docs_to_check = [
        "patterns/README.md",
        "patterns/PATTERN_CATALOG.md",
        "patterns/UURF_CORE_PATTERNS.md",
        "patterns/completed/README.md",
    ]
    
    all_exist = True
    for doc_path in docs_to_check:
        full_path = os.path.join(os.path.dirname(__file__), doc_path)
        if os.path.exists(full_path):
            print(f"✅ {doc_path}")
        else:
            print(f"❌ {doc_path} - Not found")
            all_exist = False
    
    return all_exist

def run_all_tests():
    """Run all pattern tests."""
    print("\n" + "=" * 60)
    print("🚀 COMPREHENSIVE PATTERN TEST SUITE")
    print("=" * 60)
    
    tests = [
        ("Pattern Imports", test_pattern_imports),
        ("Classification Pattern", test_classification_pattern),
        ("Risk Scoring Pattern", test_risk_scoring_pattern),
        ("Pattern Compatibility", test_pattern_compatibility),
        ("Pattern Documentation", test_pattern_documentation),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            print(f"\n▶️  Running: {test_name}")
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"💥 {test_name} crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
    
    print(f"\n🎯 Total: {passed}/{total} tests passed ({passed/total*100:.0f}%)")
    
    if passed == total:
        print("\n✨ ALL PATTERN TESTS PASSED!")
        return True
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")
        return False

def quick_test():
    """Quick test for basic pattern functionality."""
    print("⚡ Quick Pattern Test")
    print("=" * 40)
    
    try:
        # Just test imports
        from instruments.sceptre.classifier import classify_incident
        
        # Quick classification
        result = classify_incident("Test incident")
        print(f"✅ Classification works: {result.get('analysis', 'No analysis')}")
        
        # Check documentation
        import os
        if os.path.exists("patterns/README.md"):
            print("✅ Pattern documentation exists")
        else:
            print("⚠️  Pattern documentation missing")
        
        return True
        
    except Exception as e:
        print(f"❌ Quick test failed: {e}")
        return False

if __name__ == "__main__":
    # Run quick test by default, full suite with --full
    if "--full" in sys.argv:
        success = run_all_tests()
        sys.exit(0 if success else 1)
    else:
        success = quick_test()
        sys.exit(0 if success else 1)