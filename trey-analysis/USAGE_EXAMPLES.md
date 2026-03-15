# Usage Examples

## Quick Start

### 1. List Available Presets
```bash
source venv/bin/activate
python equity_calc.py --list-presets
```

Output:
```
Available preset ranges:
  BTNopen         - Button open raise range (RFI)
  COopen          - Cutoff open raise range
  BBdefend        - Big blind defend vs BTN open
  EPopen          - Early position open raise range
  MPopen          - Middle position open raise range
  SBopen          - Small blind open raise range
  UTGopen         - Under the gun open raise range (tightest)
```

### 2. Basic Equity Calculation (Preflop)
```bash
python equity_calc.py --range1 BTNopen --range2 BBdefend
```

This calculates how each of the 169 hand types performs when BTN opens and BB defends.

### 3. Specific Hands vs Range
```bash
python equity_calc.py --range1 "AA,KK,QQ,JJ" --range2 "top 30%"
```

Shows equity for premium pairs against a wide 30% range.

### 4. Postflop Analysis
```bash
python equity_calc.py --range1 "AA,KK" --range2 BTNopen --board "Ah Kh Qh"
```

Calculates equity on a specific flop (Ah Kh Qh).

### 5. Custom Iterations for Higher Accuracy
```bash
python equity_calc.py --range1 BTNopen --range2 BBdefend --iterations 50000 --output high_accuracy.html
```

More iterations = more accurate but slower.

## Advanced Examples

### Example 1: Shorthand Notation
```bash
python equity_calc.py --range1 "22+,A2s+,K9o+" --range2 "77+,ATs+,KQs"
```

- `22+` = All pairs
- `A2s+` = All suited aces
- `K9o+` = K9o through KAo offsuit

### Example 2: Percentage Ranges
```bash
python equity_calc.py --range1 "top 10%" --range2 "top 25%"
```

Uses Sklansky-Chubukov rankings to select top hands.

### Example 3: Mixed Notation
```bash
python equity_calc.py --range1 "AA,KK,AKs,AKo" --range2 "22+,A2s+"
```

Combine specific hands with shorthand.

### Example 4: Turn Analysis
```bash
python equity_calc.py --range1 "AA,KK" --range2 "AKs,AQs,KQs" --board "Ah Kh Qh Jh"
```

Four board cards = turn analysis.

### Example 5: River Analysis
```bash
python equity_calc.py --range1 "AA" --range2 "KK,QQ" --board "Ah Kh Qh Jh Th"
```

Five board cards = river analysis (equity is deterministic here).

## Python Module Usage

### Basic Usage
```python
from equity_calc import EquityCalculator, RangeParser

# Initialize
calc = EquityCalculator(iterations=10000)
parser = RangeParser()

# Parse ranges
hero_range = parser.parse("AA,KK,QQ")
villain_range = parser.parse("BTNopen")

# Calculate equity for specific hand
equity = calc.calculate_equity(
    hero_hand=('Ah', 'Ad'),
    villain_range=villain_range,
    board=[]
)
print(f"AA equity vs BTNopen: {equity:.1f}%")
```

### Generate Heatmap Programmatically
```python
from equity_calc import EquityCalculator

calc = EquityCalculator(iterations=5000)

# Generate heatmap
calc.generate_heatmap(
    range1="BTNopen",
    range2="BBdefend",
    board=[],
    output="btn_vs_bb_preflop.html"
)
print("Heatmap generated!")
```

### Parse Different Range Formats
```python
from equity_calc import RangeParser

parser = RangeParser()

# Text notation
range1 = parser.parse("AA,KK,AKs,AKo")
print(f"Range 1: {len(range1)} combinations")

# Shorthand
range2 = parser.parse("22+,A2s+")
print(f"Range 2: {len(range2)} combinations")

# Percentage
range3 = parser.parse("top 15%")
print(f"Range 3: {len(range3)} combinations")

# Preset
range4 = parser.parse("BTNopen")
print(f"Range 4: {len(range4)} combinations")
```

### List Presets Programmatically
```python
from equity_calc import RangeParser

parser = RangeParser()
presets = parser.list_presets()

for name, description in presets.items():
    print(f"{name}: {description}")
```

## Performance Tips

### Fast Testing (1000 iterations)
```bash
python equity_calc.py --range1 "AA,KK" --range2 "22+" --iterations 1000
```
~15 seconds, good for quick tests.

### Standard Accuracy (10000 iterations, default)
```bash
python equity_calc.py --range1 BTNopen --range2 BBdefend
```
~20-30 seconds, 99%+ accuracy.

### High Accuracy (50000 iterations)
```bash
python equity_calc.py --range1 BTNopen --range2 BBdefend --iterations 50000
```
~2-3 minutes, 99.9%+ accuracy.

## Common Use Cases

### 1. Position Analysis
Compare how different positions play:
```bash
# BTN vs BB
python equity_calc.py --range1 BTNopen --range2 BBdefend --output btn_vs_bb.html

# CO vs BB
python equity_calc.py --range1 COopen --range2 BBdefend --output co_vs_bb.html

# EP vs BB
python equity_calc.py --range1 EPopen --range2 BBdefend --output ep_vs_bb.html
```

### 2. Hand Strength Analysis
See how specific hands perform:
```bash
# Premium pairs
python equity_calc.py --range1 "AA,KK,QQ,JJ,TT" --range2 "top 50%"

# Broadway hands
python equity_calc.py --range1 "AKs,AKo,AQs,AQo,KQs,KQo" --range2 "top 50%"

# Small pairs
python equity_calc.py --range1 "22,33,44,55,66" --range2 "top 50%"
```

### 3. Board Texture Analysis
Compare equity on different flops:
```bash
# Dry board
python equity_calc.py --range1 BTNopen --range2 BBdefend --board "Ah 7d 2c" --output dry_board.html

# Wet board
python equity_calc.py --range1 BTNopen --range2 BBdefend --board "Th 9h 8h" --output wet_board.html

# Paired board
python equity_calc.py --range1 BTNopen --range2 BBdefend --board "Kh Kd 7c" --output paired_board.html
```

## Interpreting the Heatmap

### Color Coding
- **Red (80-100%)**: Very strong equity, dominant hands
- **Orange (60-80%)**: Strong equity, ahead of range
- **Yellow (40-60%)**: Roughly even, coin flip territory
- **Light Blue (20-40%)**: Weak equity, behind range
- **Dark Blue (0-20%)**: Very weak equity, dominated hands

### Matrix Layout
```
     A    K    Q    J    T    9    8    7    6    5    4    3    2
A   AA   AKs  AQs  AJs  ATs  A9s  A8s  A7s  A6s  A5s  A4s  A3s  A2s
K   AKo  KK   KQs  KJs  KTs  K9s  K8s  K7s  K6s  K5s  K4s  K3s  K2s
Q   AQo  KQo  QQ   QJs  QTs  Q9s  Q8s  Q7s  Q6s  Q5s  Q4s  Q3s  Q2s
...
```

- **Diagonal**: Pocket pairs (AA, KK, QQ, ...)
- **Upper right triangle**: Suited hands (AKs, AQs, ...)
- **Lower left triangle**: Offsuit hands (AKo, AQo, ...)

### Interactive Features
- **Hover**: Shows exact equity percentage
- **Zoom**: Click and drag to zoom into specific area
- **Pan**: Drag to move around zoomed view
- **Reset**: Double-click to reset view
- **Download**: Click camera icon to save as PNG

## Troubleshooting

### Error: "Preset 'XXX' not found"
Make sure the preset name is correct. Use `--list-presets` to see available options.

### Error: "Invalid range format"
Check your range notation:
- Specific hands: `AA`, `AKs`, `AKo`
- Shorthand: `22+`, `A2s+`, `K9o+`
- Percentage: `top 15%`
- Preset: `BTNopen`

### Error: "Invalid board format"
Board cards must be space-separated with valid notation:
- Correct: `"Ah Kh Qh"`
- Wrong: `"AhKhQh"` (no spaces)
- Wrong: `"Ah Kh Xh"` (invalid rank)

### Slow Performance
- Reduce iterations: `--iterations 1000`
- Use smaller ranges
- Close other applications

## Next Steps

After generating heatmaps, you can:
1. Open HTML files in any browser
2. Compare different scenarios side-by-side
3. Share heatmaps with study partners
4. Use insights to improve your poker strategy

For more information, see [README.md](README.md).
