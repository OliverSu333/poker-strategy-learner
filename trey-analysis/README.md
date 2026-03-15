# Poker Equity Calculator with Heatmap Visualization

A tool that calculates equity for all 169 poker hand types against a given opponent range and generates interactive HTML heatmaps for visual analysis.

## Features

- **Multiple Range Input Formats**:
  - Text notation: `"AA,KK,AKs,QQ"`
  - Shorthand: `"22+,A2s+,K9o+"`
  - Percentage: `"top 15%"`
  - Preset ranges: `"BTNopen"`, `"BBdefend"`, etc.

- **Preflop and Postflop Support**: Calculate equity with or without board cards

- **Monte Carlo Simulation**: Fast, accurate equity calculation (default 10,000 iterations)

- **Interactive HTML Heatmap**: 13×13 matrix with color-coded equity percentages

- **Standard Range Presets**: Includes BTN, CO, MP, EP, UTG, SB open ranges and BB defend

## Installation

1. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

**Basic usage with preset ranges:**
```bash
python equity_calc.py --range1 BTNopen --range2 BBdefend
```

**With specific hands:**
```bash
python equity_calc.py --range1 "AA,KK,QQ" --range2 "22+"
```

**Postflop with board cards:**
```bash
python equity_calc.py --range1 BTNopen --range2 "AA,KK" --board "Ah Kh Qh"
```

**Custom iterations and output file:**
```bash
python equity_calc.py --range1 "top 20%" --range2 BBdefend --iterations 50000 --output my_heatmap.html
```

**List available presets:**
```bash
python equity_calc.py --list-presets
```

### Python Module

```python
from equity_calc import EquityCalculator, RangeParser

# Initialize
calc = EquityCalculator(iterations=10000)
parser = RangeParser()

# Parse a range
villain_range = parser.parse("BTNopen")

# Calculate equity for a specific hand
equity = calc.calculate_equity(
    hero_hand=('Ah', 'Kh'),
    villain_range=villain_range,
    board=['Qh', 'Jh', 'Th']
)
print(f"Equity: {equity:.1f}%")

# Generate full heatmap
calc.generate_heatmap(
    range1="AA,KK,QQ",
    range2="BTNopen",
    output="my_heatmap.html"
)
```

## Command Line Arguments

| Argument | Description | Required | Default |
|----------|-------------|----------|---------|
| `--range1` | Hero's range | Yes | - |
| `--range2` | Villain's range | Yes | - |
| `--board` | Board cards (e.g., "Ah Kh Qh") | No | None (preflop) |
| `--iterations` | Monte Carlo iterations | No | 10000 |
| `--output` | Output HTML filename | No | equity_heatmap.html |
| `--list-presets` | List available preset ranges | No | - |

## Range Notation

### Text Notation
- Specific hands: `AA`, `AKs`, `AKo`, `QQ`
- Multiple hands: `AA,KK,QQ,AKs`

### Shorthand Notation
- All pairs: `22+` (22, 33, ..., AA)
- Suited aces: `A2s+` (A2s, A3s, ..., AKs)
- Offsuit broadway: `K9o+` (K9o, KTo, KJo, KQo, KAo)
- Specific hand: `AKs`, `QQ`

### Percentage Ranges
- Top percentage: `top 15%` (uses Sklansky-Chubukov rankings)

### Preset Ranges
Available presets (from `range_presets.json`):
- `BTNopen` - Button open raise range (widest)
- `COopen` - Cutoff open raise range
- `MPopen` - Middle position open raise range
- `EPopen` - Early position open raise range
- `UTGopen` - Under the gun open raise (tightest)
- `SBopen` - Small blind open raise range
- `BBdefend` - Big blind defend vs BTN open

## Board Card Notation

Board cards use standard notation:
- Ranks: `A`, `K`, `Q`, `J`, `T`, `9`, `8`, `7`, `6`, `5`, `4`, `3`, `2`
- Suits: `h` (hearts), `d` (diamonds), `c` (clubs), `s` (spades)
- Example: `"Ah Kh Qh"` (flop), `"Ah Kh Qh Jh"` (turn), `"Ah Kh Qh Jh Th"` (river)

## Heatmap Interpretation

The generated HTML heatmap shows a 13×13 matrix:
- **Diagonal**: Pocket pairs (AA, KK, ..., 22)
- **Upper right**: Suited hands (AKs, AQs, ...)
- **Lower left**: Offsuit hands (AKo, AQo, ...)
- **Color scale**: Red (high equity) → Yellow (medium) → Blue (low equity)
- **Hover**: Shows exact equity percentage and hand notation

## Performance

- **Calculation time**: ~15-20 seconds for 169 hands with 10,000 iterations
- **Accuracy**: 99%+ with default 10,000 iterations
- **Output size**: ~4-5 MB HTML file (includes all JavaScript)

## Examples

### Example 1: BTN vs BB Preflop
```bash
python equity_calc.py --range1 BTNopen --range2 BBdefend
```
Shows how each hand performs when BTN opens and BB defends.

### Example 2: Premium Pairs vs Range
```bash
python equity_calc.py --range1 "AA,KK,QQ,JJ" --range2 "top 30%"
```
Analyzes premium pairs against a wide range.

### Example 3: Postflop Analysis
```bash
python equity_calc.py --range1 "AA,KK" --range2 BTNopen --board "Ah Kh Qh"
```
Shows equity on a specific flop texture.

## Troubleshooting

**Import errors**: Make sure you've activated the virtual environment and installed dependencies:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**Invalid range format**: Check your range notation matches the supported formats. Use `--list-presets` to see available presets.

**Board format error**: Board cards must be in format like `"Ah Kh Qh"` with space-separated cards.

## Project Structure

```
trey-analysis/
├── equity_calc.py          # Main script
├── range_presets.json      # Range preset configurations
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── venv/                  # Virtual environment (not in git)
└── memory_bank/           # Planning documents
    ├── topic.md
    ├── architecture.md
    ├── implementation_plan.md
    ├── progress.md
    └── findings.md
```

## License

This tool is part of the Poker GTO Decision Tree Generator project.

## Credits

- **Treys**: Poker hand evaluation library
- **Plotly**: Interactive visualization
- **Range definitions**: Based on openpokertools standards
