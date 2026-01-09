# Patterns Directory

## Overview
This directory contains documentation for the pattern-based development approach used throughout risk-throne. We adapt proven solutions from diverse domains to technology risk assessment.

## What Are Patterns?
Patterns are reusable mental models and algorithms extracted from one domain and adapted to another. In risk-throne, we take patterns from finance, marketing, operations, and other fields, and transform them for technology risk assessment.

## Core Patterns

### 1. Classification Constraint
**Source**: Programming language type systems  
**Adaptation**: Forces categorical thinking about technology incidents  
**Implementation**: `instruments/sceptre/`

### 2. Risk Score Transformation
**Source**: Credit scoring algorithms  
**Adaptation**: Financial risk assessment → Technology risk assessment  
**Implementation**: `foundry/risk-scorer/`

### 3. Trend Decomposition  
**Source**: Sales forecasting models
**Adaptation**: Revenue prediction → Risk trend prediction  
**Implementation**: `foundry/forecasting/`

### 4. System Reliability
**Source**: Customer churn prediction  
**Adaptation**: Customer retention → System failure prediction  
**Implementation**: `foundry/reliability/`

### 5. Systemic Dependency
**Source**: Supply chain optimization  
**Adaptation**: Inventory dependencies → Technology dependencies  
**Implementation**: `foundry/systems/`

## Using Patterns
Each pattern is implemented as a standalone tool. See the implementation directories for usage examples.

## Learn More
- [Pattern Catalog](PATTERN_CATALOG.md) - Complete list of patterns
- [Core Pattern Definitions](UURF_CORE_PATTERNS.md) - Detailed pattern descriptions
- [Pattern Extraction Methodology](PATTERN_EXTRACTION_METHODOLOGY.md) - How we adapt patterns