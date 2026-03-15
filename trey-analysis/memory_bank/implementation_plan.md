# Implementation Plan: Equity Calculator with Heatmap

## Overview

This plan implements a poker equity calculator with interactive heatmap visualization. The implementation follows a single-file approach with external JSON configuration for range presets.

**Estimated Total Time**: 2-3 hours
**Phases**: 5

---

## Phase 1: Project Setup & Dependencies

**Goal**: Set up project structure and install required dependencies

**Status**: ⏳ Not Started

### Task 1.1: Create project structure
- [ ] Create `trey-analysis/` directory (already exists)
- [ ] Verify directory is empty and ready
- [ ] Expected outcome: Clean directory for implementation

**Steps**:
```bash
cd /home/olive/projects/poker/trey-analysis
ls -la  # Verify empty
```

### Task 1.2: Create requirements file
- [ ] Create `requirements.txt` with dependencies
- [ ] List: treys, plotly, numpy, tqdm (optional)
- [ ] Expected outcome: requirements.txt file created

**Steps**:
```bash
cat > requirements.txt << 'EOF'
treys>=0.1.0
plotly>=5.0.0
numpy>=1.20.0
tqdm>=4.60.0
EOF
```

### Task 1.3: Install dependencies
- [ ] Install packages using pip
- [ ] Verify installations
- [ ] Expected outcome: All packages installed successfully

**Steps**:
```bash
pip install -r requirements.txt
python -c "import treys; import plotly; import numpy; print('All imports successful')"
```

---

## Phase 2: Range Preset Configuration

**Goal**: Create JSON configuration file with standard poker range presets

**Status**: ⏳ Not Started

### Task 2.1: Research openpokertools ranges
- [ ] Visit https://github.com/openpokertools
- [ ] Extract standard range definitions for BTN, CO, BB
- [ ] Document range notation format
- [ ] Expected outcome: List of standard ranges identified

**Steps**:
1. Browse openpokertools repository
2. Find range definitions (likely in JSON or text format)
3. Note the notation used (e.g., "22+", "A2s+")
4. Prepare ranges for BTNopen, COopen, BBdefend, EPopen, MPopen

### Task 2.2: Create range_presets.json
- [ ] Create JSON file with preset ranges
- [ ] Include at least 5 standard presets
- [ ] Add descriptions for each preset
- [ ] Expected outcome: range_presets.json with valid JSON

**Steps**:
```bash
cat > range_presets.json << 'EOF'
{
  "BTNopen": {
    "description": "Button open raise range (RFI)",
    "hands": [
      "22+", "A2s+", "K2s+", "Q2s+", "J5s+", "T6s+",
      "96s+", "86s+", "75s+", "65s", "54s",
      "A2o+", "K5o+", "Q8o+", "J8o+", "T8o+", "98o"
    ]
  },
  "COopen": {
    "description": "Cutoff open raise range",
    "hands": [
      "22+", "A2s+", "K2s+", "Q2s+", "J6s+", "T7s+",
      "97s+", "87s", "76s",
      "A2o+", "K7o+", "Q9o+", "J9o+", "T9o"
    ]
  },
  "BBdefend": {
    "description": "Big blind defend vs BTN open",
    "hands": [
      "22+", "A2s+", "K2s+", "Q2s+", "J4s+", "T6s+",
      "96s+", "86s+", "75s+", "64s+", "54s",
      "A2o+", "K7o+", "Q9o+", "J9o+", "T9o"
    ]
  },
  "EPopen": {
    "description": "Early position open raise range",
    "hands": [
      "77+", "A9s+", "KTs+", "QTs+", "JTs",
      "AJo+", "KQo"
    ]
  },
  "MPopen": {
    "description": "Middle position open raise range",
    "hands": [
      "55+", "A5s+", "K9s+", "Q9s+", "J9s+", "T8s+", "98s",
      "ATo+", "KJo+"
    ]
  }
}
EOF
```

### Task 2.3: Validate JSON format
- [ ] Check JSON syntax is valid
- [ ] Verify all presets have description and hands
- [ ] Expected outcome: Valid JSON file

**Steps**:
```bash
python -c "import json; json.load(open('range_presets.json')); print('JSON valid')"
```

---

## Phase 3: Core Implementation - RangeParser

**Goal**: Implement range parsing logic to convert various input formats into hand combinations

**Status**: ⏳ Not Started

### Task 3.1: Create equity_calc.py skeleton
- [ ] Create main Python file
- [ ] Add imports and module docstring
- [ ] Define custom exception classes
- [ ] Expected outcome: File with basic structure

**Steps**:
```python
# Create file with:
# - Module docstring
# - Imports: treys, plotly, argparse, json, random, itertools, typing
# - Custom exceptions: RangeParseError, BoardFormatError, PresetNotFoundError
```

### Task 3.2: Implement RangeParser.__init__ and preset loading
- [ ] Create RangeParser class
- [ ] Load range_presets.json in __init__
- [ ] Implement list_presets() method
- [ ] Expected outcome: Can load and list presets

**Steps**:
```python
class RangeParser:
    def __init__(self, presets_file='range_presets.json'):
        # Load JSON file
        # Store presets in self.presets

    def list_presets(self) -> Dict[str, str]:
        # Return {name: description} for all presets
```

### Task 3.3: Implement shorthand expansion
- [ ] Create _expand_shorthand() method
- [ ] Handle "22+", "A2s+", "K9o+" notation
- [ ] Handle specific hands like "AKs", "QQ"
- [ ] Expected outcome: Shorthand expands to hand list

**Steps**:
```python
def _expand_shorthand(self, notation: str) -> List[str]:
    # Parse "22+" → ["22", "33", ..., "AA"]
    # Parse "A2s+" → ["A2s", "A3s", ..., "AKs"]
    # Parse "K9o+" → ["K9o", "KTo", "KJo", "KQo", "KAo"]
    # Parse "AKs" → ["AKs"]
```

### Task 3.4: Implement text notation parser
- [ ] Create _parse_text_notation() method
- [ ] Split by comma, expand each shorthand
- [ ] Convert to card tuples
- [ ] Expected outcome: "AA,KK,AKs" → list of tuples

**Steps**:
```python
def _parse_text_notation(self, text: str) -> List[Tuple[str, str]]:
    # Split by comma
    # For each part, expand shorthand
    # Convert hand strings to card tuples
    # Return list of (card1, card2) tuples
```

### Task 3.5: Implement percentage parser
- [ ] Create _parse_percentage() method
- [ ] Use Sklansky-Chubukov rankings
- [ ] Take top N% of hands
- [ ] Expected outcome: "top 15%" → list of top hands

**Steps**:
```python
def _parse_percentage(self, pct_str: str) -> List[Tuple[str, str]]:
    # Extract percentage number
    # Use hand rankings (hardcode or load from data)
    # Take top N% of 169 hands
    # Return as card tuples
```

### Task 3.6: Implement preset parser
- [ ] Create _parse_preset() method
- [ ] Look up preset in loaded JSON
- [ ] Parse hands using text notation parser
- [ ] Expected outcome: "BTNopen" → list of hands

**Steps**:
```python
def _parse_preset(self, name: str) -> List[Tuple[str, str]]:
    # Check if name in self.presets
    # Get hands list from preset
    # Join with commas and parse as text notation
    # Return card tuples
```

### Task 3.7: Implement main parse() method
- [ ] Create parse() method as entry point
- [ ] Detect input format (preset, percentage, text)
- [ ] Route to appropriate parser
- [ ] Expected outcome: Universal parser working

**Steps**:
```python
def parse(self, range_str: str) -> List[Tuple[str, str]]:
    # If starts with "top ", parse as percentage
    # Elif in presets, parse as preset
    # Else parse as text notation
    # Return card tuples
```

### Task 3.8: Test RangeParser
- [ ] Test with preset: "BTNopen"
- [ ] Test with text: "AA,KK,AKs"
- [ ] Test with percentage: "top 10%"
- [ ] Test with shorthand: "22+,A2s+"
- [ ] Expected outcome: All formats parse correctly

**Steps**:
```python
# Add test code at bottom:
if __name__ == '__main__':
    parser = RangeParser()
    print(parser.parse("BTNopen"))
    print(parser.parse("AA,KK,AKs"))
    print(parser.parse("top 10%"))
```

---

## Phase 4: Core Implementation - EquityCalculator

**Goal**: Implement Monte Carlo equity calculation engine

**Status**: ⏳ Not Started

### Task 4.1: Create EquityCalculator class skeleton
- [ ] Define class with __init__
- [ ] Initialize Treys evaluator
- [ ] Store iterations parameter
- [ ] Expected outcome: Class structure ready

**Steps**:
```python
from treys import Card, Evaluator, Deck

class EquityCalculator:
    def __init__(self, iterations=10000):
        self.iterations = iterations
        self.evaluator = Evaluator()
```

### Task 4.2: Implement card dealing helper
- [ ] Create _deal_remaining_cards() method
- [ ] Handle dead cards (hero, villain, board)
- [ ] Deal remaining board cards to complete 5
- [ ] Expected outcome: Can complete partial boards

**Steps**:
```python
def _deal_remaining_cards(self, board: List[str],
                         dead_cards: List[str]) -> List[str]:
    # Create deck
    # Remove dead cards
    # Deal (5 - len(board)) cards
    # Return as list of card strings
```

### Task 4.3: Implement single equity calculation
- [ ] Create calculate_equity() method
- [ ] Monte Carlo loop with iterations
- [ ] Sample villain hand, deal board, evaluate
- [ ] Expected outcome: Returns win rate for one hand

**Steps**:
```python
def calculate_equity(self, hero_hand: Tuple[str, str],
                    villain_range: List[Tuple[str, str]],
                    board: List[str] = []) -> float:
    wins = 0
    for _ in range(self.iterations):
        # Sample random villain hand from range
        # Deal remaining board cards
        # Evaluate both hands with Treys
        # Compare scores (lower is better in Treys)
        # Count wins (ties = 0.5)
    return wins / self.iterations
```

### Task 4.4: Implement hand type enumeration
- [ ] Create _get_all_hand_types() method
- [ ] Generate all 169 hand types
- [ ] Return as list with suited/offsuit flag
- [ ] Expected outcome: List of 169 hand types

**Steps**:
```python
def _get_all_hand_types(self) -> List[Tuple[str, str, bool]]:
    ranks = ['A', 'K', 'Q', 'J', 'T', '9', '8', '7', '6', '5', '4', '3', '2']
    hand_types = []
    for i, r1 in enumerate(ranks):
        for j, r2 in enumerate(ranks):
            if i < j:  # Suited
                hand_types.append((r1, r2, True))
            elif i == j:  # Pair
                hand_types.append((r1, r2, False))
            else:  # Offsuit
                hand_types.append((r1, r2, False))
    return hand_types  # 169 total
```

### Task 4.5: Implement heatmap generation
- [ ] Create generate_heatmap() method
- [ ] Parse both ranges
- [ ] Calculate equity for all 169 hands
- [ ] Show progress with tqdm
- [ ] Expected outcome: Returns equity data dict

**Steps**:
```python
def generate_heatmap(self, range1: str, range2: str,
                    board: List[str] = [],
                    output: str = 'equity_heatmap.html'):
    # Parse ranges
    parser = RangeParser()
    villain_range = parser.parse(range2)

    # Get all 169 hand types
    hand_types = self._get_all_hand_types()

    # Calculate equity for each
    equity_data = {}
    for hand_type in tqdm(hand_types, desc="Calculating equity"):
        # Convert hand_type to specific cards
        # Calculate equity
        # Store in equity_data

    # Generate heatmap (call HeatmapGenerator)
    # Save to output file
```

### Task 4.6: Test EquityCalculator
- [ ] Test single hand equity calculation
- [ ] Test with preflop (no board)
- [ ] Test with postflop (board specified)
- [ ] Expected outcome: Equity values reasonable

**Steps**:
```python
# Test code:
calc = EquityCalculator(iterations=1000)  # Fewer for testing
equity = calc.calculate_equity(
    ('Ah', 'Ad'),  # AA
    [('Kh', 'Kd'), ('Qh', 'Qd')],  # KK, QQ
    board=[]
)
print(f"AA vs KK,QQ: {equity:.1%}")  # Should be ~80%
```

---

## Phase 5: Visualization & CLI

**Goal**: Implement heatmap generation and command-line interface

**Status**: ⏳ Not Started

### Task 5.1: Create HeatmapGenerator class
- [ ] Define class structure
- [ ] Implement create_matrix() method
- [ ] Convert equity_data to 13x13 numpy array
- [ ] Expected outcome: Can create matrix from data

**Steps**:
```python
import numpy as np

class HeatmapGenerator:
    def create_matrix(self, equity_data: Dict) -> np.ndarray:
        # Create 13x13 matrix
        # Map hand types to matrix positions
        # Fill with equity values
        # Return numpy array
```

### Task 5.2: Implement Plotly figure generation
- [ ] Create generate_plotly_figure() method
- [ ] Configure heatmap with color scale
- [ ] Add hand labels and equity percentages
- [ ] Expected outcome: Returns Plotly figure

**Steps**:
```python
import plotly.graph_objects as go

def generate_plotly_figure(self, matrix: np.ndarray,
                          title: str = "Equity Heatmap") -> go.Figure:
    ranks = ['A', 'K', 'Q', 'J', 'T', '9', '8', '7', '6', '5', '4', '3', '2']

    fig = go.Figure(data=go.Heatmap(
        z=matrix,
        x=ranks,
        y=ranks,
        colorscale='RdYlBu_r',
        zmin=0,
        zmax=100,
        text=...,  # Hand labels
        texttemplate='%{text}<br>%{z:.1f}%',
        hovertemplate='Hand: %{text}<br>Equity: %{z:.1f}%<extra></extra>'
    ))

    fig.update_layout(
        title=title,
        xaxis_title="Second Card",
        yaxis_title="First Card",
        width=900,
        height=900
    )

    return fig
```

### Task 5.3: Implement HTML export
- [ ] Create save_html() method
- [ ] Write figure to HTML file
- [ ] Expected outcome: HTML file created

**Steps**:
```python
def save_html(self, fig: go.Figure, output: str):
    fig.write_html(output)
    print(f"Heatmap saved to: {output}")
```

### Task 5.4: Integrate HeatmapGenerator with EquityCalculator
- [ ] Update generate_heatmap() to use HeatmapGenerator
- [ ] Pass equity_data to create_matrix()
- [ ] Generate and save figure
- [ ] Expected outcome: Full pipeline working

**Steps**:
```python
# In EquityCalculator.generate_heatmap():
# After calculating equity_data...
heatmap_gen = HeatmapGenerator()
matrix = heatmap_gen.create_matrix(equity_data)
fig = heatmap_gen.generate_plotly_figure(matrix, title=f"{range1} vs {range2}")
heatmap_gen.save_html(fig, output)
```

### Task 5.5: Implement CLI argument parsing
- [ ] Create main() function
- [ ] Use argparse for CLI arguments
- [ ] Define all arguments (range1, range2, board, etc.)
- [ ] Expected outcome: CLI interface defined

**Steps**:
```python
import argparse

def main():
    parser = argparse.ArgumentParser(
        description='Poker equity calculator with heatmap visualization'
    )
    parser.add_argument('--range1', required=True, help='Hero range')
    parser.add_argument('--range2', required=True, help='Villain range')
    parser.add_argument('--board', default='', help='Board cards (e.g., "Ah Kh Qh")')
    parser.add_argument('--iterations', type=int, default=10000, help='Monte Carlo iterations')
    parser.add_argument('--output', default='equity_heatmap.html', help='Output HTML file')
    parser.add_argument('--list-presets', action='store_true', help='List available presets')

    args = parser.parse_args()

    # Handle --list-presets
    if args.list_presets:
        # List presets and exit
        return

    # Parse board
    board = args.board.split() if args.board else []

    # Create calculator and generate heatmap
    calc = EquityCalculator(iterations=args.iterations)
    calc.generate_heatmap(args.range1, args.range2, board, args.output)

if __name__ == '__main__':
    main()
```

### Task 5.6: Add error handling
- [ ] Wrap main logic in try-except
- [ ] Catch custom exceptions
- [ ] Print user-friendly error messages
- [ ] Expected outcome: Graceful error handling

**Steps**:
```python
# In main():
try:
    # ... main logic ...
except RangeParseError as e:
    print(f"Error parsing range: {e}")
    sys.exit(1)
except BoardFormatError as e:
    print(f"Error parsing board: {e}")
    sys.exit(1)
except PresetNotFoundError as e:
    print(f"Preset not found: {e}")
    print("Use --list-presets to see available presets")
    sys.exit(1)
except Exception as e:
    print(f"Unexpected error: {e}")
    sys.exit(1)
```

### Task 5.7: Create README.md
- [ ] Document installation steps
- [ ] Provide usage examples
- [ ] Explain range formats
- [ ] Expected outcome: Complete documentation

**Steps**:
```markdown
# Equity Calculator with Heatmap Visualization

## Installation
pip install -r requirements.txt

## Usage

### Basic usage with presets
python equity_calc.py --range1 BTNopen --range2 BBdefend

### With board cards (postflop)
python equity_calc.py --range1 BTNopen --range2 "AA,KK,QQ" --board "Ah Kh Qh"

### List available presets
python equity_calc.py --list-presets

## Range Formats
- Text notation: "AA,KK,AKs,QQ"
- Shorthand: "22+,A2s+,K9o+"
- Percentage: "top 15%"
- Preset: "BTNopen", "BBdefend", etc.
```

### Task 5.8: Final testing
- [ ] Test CLI with various inputs
- [ ] Test error cases
- [ ] Verify HTML output opens in browser
- [ ] Check heatmap interactivity
- [ ] Expected outcome: All features working

**Steps**:
```bash
# Test basic usage
python equity_calc.py --range1 BTNopen --range2 BBdefend

# Test with board
python equity_calc.py --range1 "AA,KK" --range2 "QQ,JJ" --board "Ah Kh Qh"

# Test list presets
python equity_calc.py --list-presets

# Test error handling
python equity_calc.py --range1 InvalidRange --range2 BBdefend

# Open HTML in browser
xdg-open equity_heatmap.html  # or open on macOS
```

---

## Completion Checklist

- [ ] All dependencies installed
- [ ] range_presets.json created with 5+ presets
- [ ] RangeParser fully implemented and tested
- [ ] EquityCalculator fully implemented and tested
- [ ] HeatmapGenerator fully implemented
- [ ] CLI interface working
- [ ] Error handling in place
- [ ] README.md documentation complete
- [ ] Final integration test passed
- [ ] HTML heatmap verified in browser

---

## Notes

- Keep code modular within single file (use classes)
- Add docstrings to all classes and methods
- Use type hints for better code clarity
- Consider adding logging for debugging
- Performance: 169 hands × 10k iterations ≈ 20-30 seconds

## Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Treys API changes | High | Pin version in requirements.txt |
| Slow calculation | Medium | Add progress bar, allow fewer iterations |
| Invalid range input | Medium | Comprehensive error handling |
| Memory usage | Low | Process hands sequentially, not in parallel |
