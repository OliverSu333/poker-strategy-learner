# Equity Calculator with Heatmap Visualization Design

**Date**: 2026-03-15
**Author**: Claude (via brainstorming session)
**Status**: Approved

## Overview

An equity calculator tool that computes win rates for every possible hand combination against a given opponent range, then generates an interactive HTML heatmap visualization. The tool uses Treys library for poker evaluation, supports both preflop and postflop scenarios, and includes preset ranges from standard poker positions (e.g., BTNopen, BBdefend).

## Problem Statement

Users need to analyze how different hand combinations perform against specific opponent ranges in heads-up poker scenarios. Current tools either lack visualization, don't support flexible range inputs, or require complex setup. This tool provides a simple CLI/module interface with rich interactive output.

## Goals

1. Calculate equity for all 169 hand types vs a given range
2. Support multiple range input formats (text notation, percentages, presets)
3. Generate interactive HTML heatmaps for easy analysis
4. Reference standard ranges from openpokertools
5. Support both preflop and postflop (with board cards) calculations

## Non-Goals

- Real-time equity calculation during gameplay
- Multi-way pot analysis (only heads-up)
- Exact enumeration (Monte Carlo only)
- GUI application (CLI and module only)

## Design Decisions

### Architecture Choice: Hybrid Approach

**Selected**: Single-file implementation with external JSON config for range presets

**Alternatives Considered**:
1. **Simple single-file**: Too limited for range preset management
2. **Fully modular**: Over-engineered for current scope

**Rationale**:
- Balances simplicity with extensibility
- Range presets in JSON are easy to update and share
- Single Python file keeps deployment simple
- Can evolve to modular design if needed

### Technology Stack

| Component | Technology | Rationale |
|-----------|-----------|-----------|
| Poker evaluation | Treys | Fast, lightweight, well-tested |
| Visualization | Plotly | Interactive HTML output, no server needed |
| CLI parsing | argparse | Standard library, sufficient for needs |
| Range storage | JSON | Human-readable, easy to edit |

### Calculation Method: Monte Carlo Simulation

**Selected**: Monte Carlo with 10,000 iterations default

**Why not exact enumeration?**
- Exact calculation for 169 hands × large ranges = too slow
- Monte Carlo provides 99%+ accuracy with reasonable speed
- User can increase iterations for higher precision if needed

**Performance**: ~20-30 seconds for full 169-hand heatmap

## Detailed Design

### File Structure

```
trey-analysis/
├── equity_calc.py        # Main script (~400-500 lines)
├── range_presets.json    # Range preset configurations
└── README.md             # Usage documentation
```

### Component Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    equity_calc.py                        │
├─────────────────────────────────────────────────────────┤
│  RangeParser                                             │
│    - parse_text_notation()    # "AA,KK,AKs"            │
│    - parse_percentage()        # "top 15%"              │
│    - parse_preset()            # "BTNopen"              │
│    - expand_shorthand()        # "22+" → all pairs      │
├─────────────────────────────────────────────────────────┤
│  EquityCalculator                                        │
│    - calculate_equity()        # Monte Carlo simulation │
│    - deal_remaining_cards()    # Complete board         │
│    - generate_heatmap()        # Full 169-hand calc     │
├─────────────────────────────────────────────────────────┤
│  HeatmapGenerator                                        │
│    - create_matrix()           # 13x13 equity matrix    │
│    - generate_plotly_figure()  # Interactive heatmap    │
│    - save_html()               # Export to file         │
├─────────────────────────────────────────────────────────┤
│  CLI Interface                                           │
│    - parse_arguments()         # argparse setup         │
│    - main()                    # Entry point            │
└─────────────────────────────────────────────────────────┘
```

### Data Flow

```
User Input
    ↓
RangeParser.parse()
    ↓
[List of hand combinations]
    ↓
EquityCalculator.generate_heatmap()
    ↓
For each of 169 hand types:
    ↓
    EquityCalculator.calculate_equity()
        ↓
        Monte Carlo simulation (10k iterations)
            ↓
            Random villain hand from range
            ↓
            Deal remaining board cards
            ↓
            Treys.evaluate() both hands
            ↓
            Compare scores
        ↓
        Return win rate
    ↓
[13x13 equity matrix]
    ↓
HeatmapGenerator.generate_plotly_figure()
    ↓
Interactive HTML file
```

### Range Preset Format

**range_presets.json**:
```json
{
  "BTNopen": {
    "description": "Button open raise range (RFI)",
    "hands": [
      "22+", "A2s+", "K2s+", "Q2s+", "J5s+", "T6s+",
      "96s+", "86s+", "75s+", "65s", "54s",
      "A2o+", "K5o+", "Q8o+", "J8o+", "T8o+", "98o"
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
  "COopen": {
    "description": "Cutoff open raise range",
    "hands": [
      "22+", "A2s+", "K2s+", "Q2s+", "J6s+", "T7s+",
      "97s+", "87s", "76s",
      "A2o+", "K7o+", "Q9o+", "J9o+", "T9o"
    ]
  }
}
```

**Shorthand Notation**:
- `22+` = All pairs (22, 33, ..., AA)
- `A2s+` = All suited aces (A2s, A3s, ..., AKs)
- `K9o+` = K9o through KAo offsuit
- `AKs` = Specific hand (Ace-King suited)

### Range Parsing Logic

**Input Types**:
1. **Text notation**: `"AA,KK,AKs,QQ,AKo"`
2. **Shorthand**: `"22+,A2s+,K9o+"`
3. **Percentage**: `"top 15%"` (uses Sklansky-Chubukov rankings)
4. **Preset name**: `"BTNopen"` (loads from JSON)

**Hand Representation**:
- 169 unique hand types in 13×13 matrix
- Diagonal: Pairs (AA, KK, ..., 22)
- Upper right: Suited (AKs, AQs, ...)
- Lower left: Offsuit (AKo, AQo, ...)

### Equity Calculation Algorithm

```python
def calculate_equity(hero_hand, villain_range, board=[], iterations=10000):
    """
    Monte Carlo simulation to calculate hero's equity

    Args:
        hero_hand: [Card, Card] - e.g., ['Ah', 'Kh']
        villain_range: [[Card, Card], ...] - list of possible villain hands
        board: [Card, ...] - 0-5 community cards
        iterations: int - number of simulations

    Returns:
        float - win rate (0.0 to 1.0)
    """
    wins = 0

    for _ in range(iterations):
        # 1. Random villain hand from range
        villain_hand = random.choice(villain_range)

        # 2. Deal remaining board cards (if needed)
        remaining_board = deal_remaining_cards(
            board, hero_hand, villain_hand
        )

        # 3. Evaluate both hands with Treys
        evaluator = Evaluator()
        hero_score = evaluator.evaluate(board + remaining_board, hero_hand)
        villain_score = evaluator.evaluate(board + remaining_board, villain_hand)

        # 4. Compare (lower score = better in Treys)
        if hero_score < villain_score:
            wins += 1
        elif hero_score == villain_score:
            wins += 0.5  # Tie

    return wins / iterations
```

**Key Features**:
- Dead card handling (no duplicate cards)
- Tie handling (0.5 equity each)
- Configurable iteration count
- Progress bar for long calculations

### Heatmap Visualization

**Design**:
- 13×13 grid (ranks A through 2)
- Color scale: Red (100%) → Yellow (50%) → Blue (0%)
- Cell content: Hand label + equity percentage
- Interactive features: hover tooltips, zoom, export

**Plotly Implementation**:
```python
import plotly.graph_objects as go

fig = go.Figure(data=go.Heatmap(
    z=equity_matrix,           # 13x13 numpy array
    x=['A','K','Q','J','T','9','8','7','6','5','4','3','2'],
    y=['A','K','Q','J','T','9','8','7','6','5','4','3','2'],
    text=hand_labels,          # ["AA", "AKs", "AKo", ...]
    texttemplate='%{text}<br>%{z:.1f}%',
    colorscale='RdYlBu_r',
    zmin=0,
    zmax=100,
    colorbar=dict(title="Equity %")
))

fig.update_layout(
    title=f"Equity vs {villain_range_name}",
    xaxis_title="Second Card",
    yaxis_title="First Card",
    width=900,
    height=900
)

fig.write_html(output_file)
```

**Output**:
- Single HTML file (~500KB-1MB)
- No server required
- Works offline
- Embeds all JavaScript

### CLI Interface

**Usage Examples**:

```bash
# Basic: preset vs preset
python equity_calc.py --range1 BTNopen --range2 BBdefend

# With board cards (postflop)
python equity_calc.py --range1 BTNopen --range2 "AA,KK,QQ" --board "Ah Kh Qh"

# Percentage range
python equity_calc.py --range1 "top 20%" --range2 "AA,KK,AKs"

# Custom iterations and output
python equity_calc.py --range1 BTNopen --range2 BBdefend \
    --iterations 50000 --output my_heatmap.html

# List available presets
python equity_calc.py --list-presets
```

**Arguments**:
- `--range1` (required): Hero's range
- `--range2` (required): Villain's range
- `--board` (optional): Community cards (e.g., "Ah Kh Qh")
- `--iterations` (optional): Monte Carlo iterations (default: 10000)
- `--output` (optional): Output filename (default: equity_heatmap.html)
- `--list-presets` (flag): Show all available preset ranges

### Python Module Interface

```python
from equity_calc import EquityCalculator, RangeParser

# Initialize
calc = EquityCalculator()
parser = RangeParser()

# Parse range
villain_range = parser.parse("BTNopen")

# Calculate single hand equity
equity = calc.calculate_equity(
    hero_hand=['Ah', 'Kh'],
    villain_range=villain_range,
    board=['Qh', 'Jh', 'Th']
)
print(f"Equity: {equity:.2%}")

# Generate full heatmap
calc.generate_heatmap(
    range1="BTNopen",
    range2="BBdefend",
    board=[],
    output="result.html"
)
```

### Error Handling

**Input Validation**:
```python
# Range overlap warning
if has_overlap(range1, range2):
    warnings.warn("Range1 and Range2 have overlapping hands")

# Board format validation
if not is_valid_board(board):
    raise BoardFormatError(f"Invalid board: {board}")

# Duplicate card detection
if has_duplicates(board):
    raise BoardFormatError("Board contains duplicate cards")

# Empty range check
if len(parsed_range) == 0:
    raise RangeParseError("Parsed range is empty")
```

**Exception Types**:
- `RangeParseError`: Invalid range format
- `BoardFormatError`: Invalid board specification
- `PresetNotFoundError`: Preset name not in JSON
- `DeadCardError`: Conflicting cards in hand/board

**User-Friendly Messages**:
```
Error: Invalid range format: 'XYZ'
  Supported formats:
    - Text: "AA,KK,AKs,QQ"
    - Shorthand: "22+,A2s+,K9o+"
    - Percentage: "top 15%"
    - Preset: "BTNopen" (use --list-presets to see all)
```

### Performance Optimizations

**Caching**:
- Cache parsed ranges to avoid re-parsing
- Cache hand combinations for percentage ranges

**Progress Display**:
```python
from tqdm import tqdm  # Optional dependency

for hand_type in tqdm(all_169_hands, desc="Calculating equity"):
    equity = calculate_equity(hand_type, villain_range)
```

**Early Stopping** (future enhancement):
- If equity > 95% or < 5% after 1000 iterations, reduce to 5000 total
- Saves time on obvious cases

**Estimated Performance**:
- Single equity calculation: ~0.1-0.2 seconds (10k iterations)
- Full 169-hand heatmap: ~20-30 seconds
- With 50k iterations: ~90-120 seconds

### Logging Output

```
Equity Calculator v1.0
======================

Parsing ranges...
  Range 1 (BTNopen): 326 hand combinations
  Range 2 (BBdefend): 412 hand combinations
  Board: Ah Kh Qh

Calculating equity for 169 hand types...
  Progress: [████████████████████] 100% (169/169)
  Elapsed: 25.3s

Generating heatmap...
  Output: equity_heatmap.html
  Size: 847 KB

Done! Open equity_heatmap.html in your browser.
```

## Testing Strategy

### Unit Tests
- Range parser for all input formats
- Equity calculator with known scenarios
- Dead card detection
- Shorthand expansion logic

### Integration Tests
- Full heatmap generation
- CLI argument parsing
- File I/O (JSON loading, HTML writing)

### Manual Validation
- Compare results with known equity calculators (e.g., PokerStove)
- Verify preset ranges match openpokertools
- Test edge cases (empty ranges, invalid boards)

## Dependencies

**Required**:
```
treys==0.1.8          # Poker hand evaluation
plotly==5.18.0        # Interactive visualization
```

**Optional**:
```
tqdm==4.66.1          # Progress bars
```

**Standard Library**:
- `argparse` - CLI parsing
- `json` - Range preset loading
- `random` - Monte Carlo sampling
- `itertools` - Hand combination generation

## Future Enhancements

**v2 Features** (out of scope for initial release):
1. Parallel processing (multiprocessing for faster calculation)
2. Range vs range equity (not just hand vs range)
3. Export to CSV/JSON for further analysis
4. Equity distribution graphs (not just win rate)
5. More preset ranges (EP, MP, 3bet ranges)
6. Exact enumeration option for simple scenarios
7. Terminal-based heatmap (colored ASCII art)

## References

- **openpokertools**: https://github.com/openpokertools (for range presets)
- **Treys library**: https://github.com/ihendley/treys
- **Plotly heatmaps**: https://plotly.com/python/heatmaps/
- **Poker hand rankings**: Sklansky-Chubukov rankings for percentage ranges

## Approval

**Design approved by**: User
**Date**: 2026-03-15
**Next step**: Implementation via full-plan skill

---

*This design document serves as the blueprint for implementation. All design decisions have been validated through the brainstorming process.*
