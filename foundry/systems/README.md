# Systemic Dependency Pattern

**Adapted from**: Supply Chain Optimization (Operations)
**Original Purpose**: Mapping and optimizing physical supply chains
**UURF Adaptation**: Mapping and analyzing technology dependency networks
**Status**: 🔄 **ALPHA** (v0.8.0)

## The Plundering

### What We Took
From supply chain management, we plundered:
- **Network graph analysis** for dependency mapping
- **Critical path identification** that finds weakest links
- **Risk propagation modeling** for cascade effect analysis
- **Resilience optimization** techniques for network hardening

### What We Changed
- **Physical nodes** → **System components** (servers, services, databases)
- **Supply chain links** → **Technology dependencies** (API calls, data flows, triggers)
- **Inventory stockouts** → **System failures**
- **Lead times** → **Recovery times**
- **Supplier risk** → **Dependency risk**

## Usage

### Basic Dependency Mapping
```python
from foundry.systems.systemic_risk_mapper import SystemicRiskMapper

# Create mapper
mapper = SystemicRiskMapper()

# Define system architecture
architecture = {
    'web_server': {
        'dependencies': ['database', 'cache', 'auth_service'],
        'failure_impact': 'HIGH',
        'recovery_time_minutes': 15
    },
    'database': {
        'dependencies': ['storage', 'backup_service'],
        'failure_impact': 'CRITICAL',
        'recovery_time_minutes': 120
    },
    # ... more components
}

# Analyze systemic risk
analysis = mapper.analyze_architecture(architecture)

print(f"Critical path: {analysis['critical_path']}")
print(f"Single points of failure: {analysis['single_points_of_failure']}")
print(f"Max cascade depth: {analysis['max_cascade_depth']}")
print(f"Systemic risk score: {analysis['systemic_risk_score']}/1.0")
```
### Failure Impact Analysis
```python
def simulate_failure_impact(mapper, architecture, failed_component):
    """Simulate the ripple effects of a component failure."""
    
    # Get dependency graph
    graph = mapper.build_dependency_graph(architecture)
    
    # Find all components that depend on failed component
    affected_components = mapper.find_downstream_dependencies(
        graph, failed_component
    )
    
    # Calculate business impact
    total_impact = 0
    for component in affected_components:
        impact = architecture[component]['failure_impact']
        recovery = architecture[component]['recovery_time_minutes']
        total_impact += impact_score(impact) * recovery
    
    return {
        'failed_component': failed_component,
        'affected_components': affected_components,
        'total_impact_score': total_impact,
        'recovery_priority': determine_priority(affected_components)
    }
```

## Key Features
	
### 1. Dependency Graph Analysis
```python
# Builds directed graph of system dependencies:
G = (V, E) where:
V = vertices (system components)
E = edges (dependencies between components)

# With properties:
- Edge weight = dependency strength/criticality
- Vertex size = component impact/criticality
- Vertex color = component type/domain
```

### 2. Critical Path Identification
```python
# Finds the weakest links using:
criticality = f(
    betweenness_centrality,    # How many paths go through this component
    dependency_count,          # How many components depend on this
    recovery_time,             # How long to restore if failed
    failure_impact            # Business impact if failed
)
```

### 3. Cascade Effect Modeling
```python
# Simulates failure propagation:
def simulate_cascade(failed_node, graph):
    affected = {failed_node}
    queue = [failed_node]
    
    while queue:
        current = queue.pop()
        for dependent in graph.dependents(current):
            if dependent not in affected:
                affected.add(dependent)
                queue.append(dependent)
    
    return affected
```

### 4. Resilience Scoring
```python
# Calculates system resilience:
resilience = 1 - (
    single_points_of_failure_ratio +
    critical_path_vulnerability +
    cascade_potential +
    recovery_time_penalty
)
```

## Mathematical Foundation

### Core Algorithm
Uses network theory adapted for technology systems:
```text
Systemic Risk = Σᵢ [ Criticality(i) × Vulnerability(i) × Exposure(i) ]

Where:
Criticality(i) = f(betweenness_centrality, degree_centrality)
Vulnerability(i) = 1 - Resilience(i)
Exposure(i) = Business_Impact(i) × Dependencies_Count(i)
```

### Cascade Probability
Models failure propagation using percolation theory:
```text
P(cascade|failure) = 1 - ∏ⱼ [1 - P(transmission|dependencyⱼ)]

Where P(transmission|dependency) depends on:
- Dependency type (strong/weak)
- Failure mode compatibility
- Mitigation mechanisms
- Recovery time mismatch
```

## When to Use This Pattern

### Use When:
- You have complex interconnected systems
- You need to understand failure propagation paths
- You're planning system architecture changes
- You need to prioritize reliability investments
- You want to quantify systemic risk for insurance/regulation
- You're recovering from incidents and want to prevent recurrence

### Don't Use When:
- Your systems are completely independent
- You lack dependency documentation (map first, analyze later)
- You need real-time dependency tracking (use monitoring instead)
- Your dependencies change too rapidly to model effectively

## Performance Characteristics
- Graph Building: O(n + m) where n=nodes, m=edges
- Analysis Complexity: O(n²) for full network analysis
- Memory Usage: Moderate (stores adjacency matrix)
- Update Speed: Incremental updates possible for small changes

## UURF Integration	

### System Type Considerations
- Digital systems: Often have complex API dependency webs
- Socio-technical systems: Include human/organizational dependencies
- Autonomous systems: May have learning/adaptation dependencies
- Hybrid systems: Mix of technical and physical dependencies

### Failure Mode Propagation
Different failure modes propagate differently:
- Technical failures: Often propagate through direct dependencies
- Information failures: Can propagate through data flows
- Coordination failures: Propagate through communication channels
- Governance failures: Propagate through oversight relationships

## Related Patterns
- System Reliability: Uses dependency analysis for failure prediction
- Risk Score Transformation: Provides component risk scores
- Trend Decomposition: Analyzes dependency risk trends over time
- Risk Intelligence: Provides external dependency benchmarks

## Contributing
This pattern welcomes improvements in:
- This pattern welcomes improvements in:
- Dynamic dependency tracking integration
- Visualization tools for dependency graphs
- Integration with architecture documentation systems
- Failure scenario simulation engines

Note: Like supply chain mapping, accuracy depends on complete dependency data. Start with known dependencies and expand through discovery.