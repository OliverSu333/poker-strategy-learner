# Architecture: Equity Calculator

## Technology Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| Poker evaluation | treys | latest | Fast hand evaluation |
| Visualization | plotly | latest | Interactive HTML heatmaps |
| CLI parsing | argparse | stdlib | Command-line interface |
| Range storage | JSON | stdlib | Preset configurations |
| Progress display | tqdm | latest (optional) | Progress bars |

## File Structure

```
trey-analysis/
├── equity_calc.py        # Main script (~400-500 lines)
├── range_presets.json    # Range preset configurations
└── README.md             # Usage documentation
```

## Component Design

### 1. RangeParser Class

**Responsibility**: Parse various range input formats into list of hand combinations

**Methods**:
```python
class RangeParser:
    def __init__(self, presets_file='range_presets.json')
    def parse(self, range_str: str) -> List[Tuple[str, str]]
    def _parse_text_notation(self, text: str) -> List[Tuple[str, str]]
    def _parse_percentage(self, pct: str) -> List[Tuple[str, str]]
    def _parse_preset(self, name: str) -> List[Tuple[str, str]]
    def _expand_shorthand(self, notation: str) -> List[str]
    def list_presets(self) -> Dict[str, str]
```

**Input Formats**:
- Text: `"AA,KK,AKs,QQ"`
- Shorthand: `"22+,A2s+,K9o+"`
- Percentage: `"top 15%"`
- Preset: `"BTNopen"`

**Output**: List of hand tuples like `[('Ah', 'Ad'), ('Kh', 'Kd'), ...]`

### 2. EquityCalculator Class

**Responsibility**: Calculate equity using Monte Carlo simulation

**Methods**:
```python
class EquityCalculator:
    def __init__(self, iterations=10000)
    def calculate_equity(self, hero_hand: Tuple[str, str],
                        villain_range: List[Tuple[str, str]],
                        board: List[str] = []) -> float
    def _deal_remaining_cards(self, board: List[str],
                             dead_cards: List[str]) -> List[str]
    def generate_heatmap(self, range1: str, range2: str,
                        board: List[str] = [],
                        output: str = 'equity_heatmap.html')
    def _get_all_hand_types(self) -> List[Tuple[str, str, bool]]
```

**Algorithm**:
1. For each of 169 hand types
2. Run Monte Carlo simulation (10k iterations)
3. Each iteration: sample villain hand, deal board, evaluate both
4. Return win rate percentage

### 3. HeatmapGenerator Class

**Responsibility**: Generate interactive HTML heatmap from equity data

**Methods**:
```python
class HeatmapGenerator:
    def create_matrix(self, equity_data: Dict) -> np.ndarray
    def generate_plotly_figure(self, matrix: np.ndarray,
                              title: str) -> go.Figure
    def save_html(self, fig: go.Figure, output: str)
```

**Heatmap Layout**:
```
     A    K    Q    J    T    9    8    7    6    5    4    3    2
A   AA   AKs  AQs  AJs  ATs  A9s  A8s  A7s  A6s  A5s  A4s  A3s  A2s
K   AKo  KK   KQs  KJs  KTs  K9s  K8s  K7s  K6s  K5s  K4s  K3s  K2s
Q   AQo  KQo  QQ   QJs  QTs  Q9s  Q8s  Q7s  Q6s  Q5s  Q4s  Q3s  Q2s
...
```

- Diagonal: Pairs (AA, KK, ...)
- Upper right: Suited hands
- Lower left: Offsuit hands
- Color scale: Red (high equity) → Yellow → Blue (low equity)

### 4. CLI Interface

**Entry Point**: `if __name__ == '__main__':`

**Arguments**:
```bash
--range1 RANGE        # Hero's range (required)
--range2 RANGE        # Villain's range (required)
--board CARDS         # Board cards (optional, e.g., "Ah Kh Qh")
--iterations N        # Monte Carlo iterations (default: 10000)
--output FILE         # Output HTML file (default: equity_heatmap.html)
--list-presets        # List available preset ranges
```

## Data Flow

```
User Input (CLI args)
    ↓
RangeParser.parse(range1) → List[hand_combos]
RangeParser.parse(range2) → List[hand_combos]
    ↓
EquityCalculator.generate_heatmap()
    ↓
For each of 169 hand types:
    ↓
    EquityCalculator.calculate_equity(hand, villain_range, board)
        ↓
        Monte Carlo loop (10k iterations):
            - Sample random villain hand from range
            - Deal remaining board cards
            - Evaluate both hands with Treys
            - Compare scores
        ↓
        Return win_rate
    ↓
equity_data = {hand_type: win_rate, ...}
    ↓
HeatmapGenerator.create_matrix(equity_data) → 13x13 numpy array
    ↓
HeatmapGenerator.generate_plotly_figure(matrix) → Plotly Figure
    ↓
HeatmapGenerator.save_html(fig, output_file)
    ↓
Interactive HTML file saved
```

## Range Presets Format

**range_presets.json**:
```json
{
  "BTNopen": {
    "description": "Button open raise range (RFI)",
    "hands": ["22+", "A2s+", "K2s+", "Q2s+", "J5s+", "T6s+",
              "96s+", "86s+", "75s+", "65s", "54s",
              "A2o+", "K5o+", "Q8o+", "J8o+", "T8o+", "98o"]
  },
  "BBdefend": {
    "description": "Big blind defend vs BTN open",
    "hands": ["22+", "A2s+", "K2s+", "Q2s+", "J4s+", "T6s+",
              "96s+", "86s+", "75s+", "64s+", "54s",
              "A2o+", "K7o+", "Q9o+", "J9o+", "T9o"]
  }
}
```

## Error Handling

**Exception Types**:
- `RangeParseError`: Invalid range format
- `BoardFormatError`: Invalid board cards
- `PresetNotFoundError`: Preset doesn't exist
- `DeadCardError`: Duplicate cards detected

**Validation**:
- Range overlap detection (warn if range1 ∩ range2 ≠ ∅)
- Board format check (valid card notation, max 5 cards)
- Dead card detection (no duplicates in board)
- Empty range check (error if parsed range is empty)

## Performance Considerations

**Bottlenecks**:
- 169 hands × 10,000 iterations = 1.69M evaluations
- Each evaluation: ~0.00001s
- Total time: ~20-30 seconds

**Optimizations**:
- Cache parsed ranges (avoid re-parsing)
- Use tqdm for progress display (optional)
- Future: multiprocessing for parallel calculation

## Dependencies

```
treys>=0.1.0
plotly>=5.0.0
numpy>=1.20.0
tqdm>=4.60.0  # optional
```

## Module Interface

**Usage as library**:
```python
from equity_calc import EquityCalculator, RangeParser

# Initialize
calc = EquityCalculator(iterations=10000)
parser = RangeParser()

# Parse range
villain_range = parser.parse("BTNopen")

# Calculate single hand equity
equity = calc.calculate_equity(('Ah', 'Kh'), villain_range, board=['Qh', 'Jh', 'Th'])
print(f"Equity: {equity:.2f}%")

# Generate full heatmap
calc.generate_heatmap("BTNopen", "BBdefend", output="result.html")
```
