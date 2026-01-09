# Testing Philosophy

## Our Testing Principles

### 1. Tests That Teach
Every test should demonstrate correct usage and teach the pattern's purpose.

### 2. Testing the Taxonomy, Not Just the Code
We test that UURF taxonomy is correctly applied and preserved.

### 3. Plundering Verification
We verify that pattern adaptations maintain mathematical integrity.

### 4. Graduated Testing
Tests progress from unit → integration → validation → performance.

## Test Structure

### Layer 1: Unit Tests
- Test individual instruments and patterns in isolation
- Verify mathematical correctness of adaptations
- Ensure UURF taxonomy integration

### Layer 2: Integration Tests
- Test pattern combinations working together
- Verify end-to-end workflows
- Test integration with external systems

### Layer 3: Validation Tests
- Validate UURF taxonomy consistency
- Test edge cases and boundary conditions
- Verify error handling and graceful degradation

### Layer 4: Performance Tests
- Benchmark pattern performance
- Test scalability and resource usage
- Verify acceptable response times

## Running Tests

### Quick Test (Developer)
```bash
pytest tests/test_instruments/ -v
```

### Full Test Suite
```bash
pytest tests/ -v --cov=instruments --cov=foundry --cov=core
```

### Specific Pattern Tests
```bash
# Test just risk scoring
pytest tests/test_foundry/test_risk_scorer.py -v

# Test with specific markers
pytest tests/ -m "performance" -v
```

### Generate Reports
```bash
pytest tests/ --cov-report=html --cov-report=xml
```

## Test Data Philosophy

### Realistic but Sanitized
- Use realistic data patterns
- Remove sensitive/identifying information
- Include edge cases and anomalies
- Document data generation assumptions

### Fixture Organization
- Group fixtures by domain/pattern
- Share common fixtures via conftest.py
- Use parameterized tests for data variations
- Clean up test data after runs

## Test Coverage Goals

### Minimum Coverage
- **Instruments**: 95%+ (pure UURF tools must be rock-solid)
- **Foundry Patterns**: 85%+ (plundered patterns with known behavior)
- **Core Components**: 80%+ (foundational but evolving)
- **Integration Tests**: 70%+ (complex interactions)

### What We Don't Test Extensively
- Third-party library internals (test integration points only)
- Temporary debugging code (should be removed before commit)
- Experimental features (until they graduate to stable)

## Contributing Tests

### For New Patterns
1. Start with unit tests for the mathematical core
2. Add UURF integration tests
3. Create integration tests with related patterns
4. Add performance benchmarks
5. Document test assumptions and data sources

### For Bug Fixes
1. Create a failing test that reproduces the bug
2. Fix the bug
3. Verify the test passes
4. Add regression tests for similar scenarios

## Test Quality Checklist
- Tests are deterministic (same input → same output)
- Tests are independent (don't rely on other test state
- Tests clean up after themselves
- Tests document their purpose and assumptions
- Tests include edge cases and error conditions
- Tests verify UURF taxonomy preservation

## Continuous Integration
Tests run automatically on:
- **Push to main**: Full test suite with coverage
- **Pull requests**: Unit and integration tests
- **Nightly builds**: Performance and validation tests
- **Releases**: All tests plus security scanning

## Debugging Tests

### Common Issues
```python
# 1. UURF taxonomy mismatch
# Check: Are you using correct system_types/failure_modes?

# 2. Plundering integrity violation
# Check: Did you change the mathematical core?

# 3. Performance degradation
# Check: Has algorithm complexity increased unexpectedly?

# 4. Integration failures
# Check: Are patterns using compatible data formats?
```

## Test Helpers
See conftest.py for shared fixtures and helper functions.
**Remember**: Good tests don't just verify code works—they verify the thinking behind the code is sound.
