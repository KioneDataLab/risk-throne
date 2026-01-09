"""
THE SCEPTRE - Classification Instrument v0.1

Author: Kione Mjigelo
Repository: risk-throne/instruments/sceptre/

Description: Deterministic UURF taxonomy enforcer for technology incidents.
"""

UURF_SYSTEM_TYPES = {
    "digital": "Software-only systems (AI models, algorithms, platforms).",
    "hybrid": "Digital systems with physical infrastructure interaction.",
    "human_in_loop": "Systems requiring human judgment or approval.",
    "autonomous": "Systems acting independently after deployment.",
    "embedded_iot": "Resource-constrained devices deployed at scale.",
    "socio_technical": "Systems embedded in institutions, markets, or governance.",
}

UURF_FAILURE_MODES = {
    "technical": "Errors in code, models, hardware, or integration.",
    "incentive": "Optimization against the system's intended goal.",
    "information": "Incomplete, delayed, biased, or asymmetric information.",
    "coordination": "Multiple actors unable to align actions.",
    "governance": "Weak oversight or unclear accountability.",
    "adversarial": "Deliberate misuse or strategic manipulation.",
}

def classify_incident(description: str) -> dict:
    """
    Classify a technology incident using UURF taxonomy.
    
    Args:
        description (str): Description of the technology incident
        
    Returns:
        dict: Classification results with system types and failure modes
    """
    
    description_lower = description.lower()
    system_types = []
    failure_modes = []
    
    # System Type Detection
    if any(word in description_lower for word in ["ai", "algorithm", "model", "software", "code"]):
        system_types.append(("digital", UURF_SYSTEM_TYPES["digital"]))
    
    if any(word in description_lower for word in ["robot", "drone", "vehicle", "manufacturing", "physical"]):
        if "digital" not in [st[0] for st in system_types]:
            system_types.append(("hybrid", UURF_SYSTEM_TYPES["hybrid"]))
    
    if any(word in description_lower for word in ["human", "review", "approval", "operator", "in the loop"]):
        system_types.append(("human_in_loop", UURF_SYSTEM_TYPES["human_in_loop"]))
    
    if any(word in description_lower for word in ["self-driving", "auto", "no human", "autonomous"]):
        system_types.append(("autonomous", UURF_SYSTEM_TYPES["autonomous"]))
    
    if any(word in description_lower for word in ["iot", "sensor", "device", "embedded", "smart home"]):
        system_types.append(("embedded_iot", UURF_SYSTEM_TYPES["embedded_iot"]))
    
    if any(word in description_lower for word in ["social", "market", "regulation", "policy", "institution"]):
        system_types.append(("socio_technical", UURF_SYSTEM_TYPES["socio_technical"]))
    
    # Default: If no system type detected, assign most complex
    if not system_types:
        system_types.append(("socio_technical", UURF_SYSTEM_TYPES["socio_technical"]))
    
    # Failure Mode Detection
    if any(word in description_lower for word in ["hack", "exploit", "attack", "malicious", "fraud"]):
        failure_modes.append(("adversarial", UURF_FAILURE_MODES["adversarial"]))
    
    if any(word in description_lower for word in ["bug", "crash", "error", "failure", "downtime", "technical"]):
        failure_modes.append(("technical", UURF_FAILURE_MODES["technical"]))
    
    if any(word in description_lower for word in ["profit", "token", "reward", "incentive", "money", "financial"]):
        failure_modes.append(("incentive", UURF_FAILURE_MODES["incentive"]))
    
    if any(word in description_lower for word in ["data", "information", "bias", "false", "lie", "misinformation"]):
        failure_modes.append(("information", UURF_FAILURE_MODES["information"]))
    
    if any(word in description_lower for word in ["regulation", "law", "compliance", "oversight", "government"]):
        failure_modes.append(("governance", UURF_FAILURE_MODES["governance"]))
    
    # Default: If no failure mode detected, assign governance
    if not failure_modes:
        failure_modes.append(("governance", UURF_FAILURE_MODES["governance"]))
    
    return {
        "input": description,
        "system_types": system_types,
        "failure_modes": failure_modes,
        "analysis": f"This suggests a {system_types[0][0].replace('_', ' ').title()} context "
                   f"where {failure_modes[0][0].title()} risks are prominent."
    }

if __name__ == "__main__":
    """
    Main execution for Sceptre classifier testing.
    """
    test_cases = [
        "AI trading algorithm exploited due to oracle manipulation",
        "Smart contract vulnerability leads to $50M DeFi hack",
        "Autonomous vehicle fails to recognize pedestrian in fog",
        "Social media algorithm amplifies misinformation before election"
    ]
    
    print("🔴 THE SCEPTRE - Classification Instrument")
    print("=" * 50)
    
    for i, test in enumerate(test_cases, 1):
        result = classify_incident(test)
        print(f"\nTest {i}: {result['input'][:60]}...")
        print(f"  System Types: {[st[0] for st in result['system_types']]}")
        print(f"  Failure Modes: {[fm[0] for fm in result['failure_modes']]}")
        print(f"  Analysis: {result['analysis']}")
    
    print("\n" + "=" * 50)
    print("Classification complete. Study the categories.")
    print("To use: from instruments.sceptre.classifier import classify_incident")