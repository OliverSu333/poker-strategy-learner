# Topic: Equity Calculator with Heatmap Visualization

## Core Objective

Build a poker equity calculator that computes win rates for all 169 hand combinations against a given opponent range and generates interactive HTML heatmaps for visual analysis.

## Context

This tool is part of the poker GTO learning system project. While the main project focuses on generating decision trees through ChatGPT automation, this equity calculator provides analytical capabilities for range analysis. Users need to understand how different hands perform against various opponent ranges in heads-up scenarios.

## Motivation

- Current poker tools lack flexible range input (text, percentages, presets)
- Visualization of equity across all hand types is crucial for learning
- Need a simple CLI/module interface without complex setup
- Want to reference standard ranges from openpokertools for accuracy

## Scope

**In Scope:**
- Calculate equity for all 169 hand types vs opponent range
- Support preflop and postflop (with board cards) calculations
- Parse ranges: text notation (AA,KK), shorthand (22+), percentages (top 15%), presets (BTNopen)
- Monte Carlo simulation with configurable iterations (default 10k)
- Generate interactive HTML heatmaps using Plotly
- CLI interface and Python module interface
- Include standard range presets (BTN, CO, BB defend, etc.)

**Out of Scope:**
- Real-time equity calculation during gameplay
- Multi-way pot analysis (only heads-up)
- Exact enumeration (Monte Carlo only)
- GUI application
- Range vs range equity (only hand vs range)

## Success Criteria

1. ✅ User can run CLI command with preset ranges and get HTML heatmap
2. ✅ Heatmap shows all 169 hands with color-coded equity percentages
3. ✅ Supports both preflop and postflop calculations
4. ✅ Calculation completes in <60 seconds for full heatmap
5. ✅ Range presets match openpokertools standards
6. ✅ Can be imported as Python module for programmatic use
7. ✅ Clear error messages for invalid inputs

## Key Constraints

- Single-file implementation (equity_calc.py) for simplicity
- External JSON for range presets (easy to update)
- Must use Treys library for poker evaluation
- Must use Plotly for visualization (no server required)
- Performance target: ~20-30 seconds for 169 hands

## Related Documents

- Design document: `docs/plans/2026-03-15-equity-calculator-heatmap-design.md`
- Main project: `.planning/PROJECT.md`
