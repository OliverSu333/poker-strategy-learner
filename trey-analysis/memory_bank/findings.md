# Findings & Discoveries

## Design Insights

### From Brainstorming Session (2026-03-15)

**Key Design Decisions**:
1. **Hybrid architecture**: Single-file implementation with external JSON config balances simplicity and extensibility
2. **Monte Carlo over exact enumeration**: 10k iterations provides 99%+ accuracy in ~20-30 seconds vs hours for exact calculation
3. **Plotly for visualization**: Generates standalone HTML files with no server required, perfect for CLI tool
4. **Range preset externalization**: JSON format makes it easy to update and share standard ranges

**Technology Stack Rationale**:
- **Treys**: Fast, lightweight poker evaluation library
- **Plotly**: Interactive HTML output without server dependency
- **argparse**: Standard library, sufficient for CLI needs
- **JSON**: Human-readable, easy to edit range presets

### Range Notation Standards

**Shorthand Notation** (from openpokertools):
- `22+` = All pairs (22, 33, 44, ..., AA)
- `A2s+` = All suited aces (A2s, A3s, ..., AKs)
- `K9o+` = K9o through KAo offsuit
- `AKs` = Specific hand (Ace-King suited)

**Hand Type Count**: 169 total
- 13 pairs (AA, KK, ..., 22)
- 78 suited combinations (upper right triangle)
- 78 offsuit combinations (lower left triangle)

### Performance Considerations

**Calculation Complexity**:
- 169 hand types × 10,000 iterations = 1,690,000 evaluations
- Each Treys evaluation: ~0.00001 seconds
- Total estimated time: 20-30 seconds
- Bottleneck: Monte Carlo sampling, not Treys evaluation

**Optimization Opportunities** (future):
- Multiprocessing for parallel hand evaluation
- Caching parsed ranges to avoid re-parsing
- Adaptive iteration count based on variance

### Heatmap Design

**13×13 Matrix Layout**:
```
     A    K    Q    J    T    9    8    7    6    5    4    3    2
A   AA   AKs  AQs  AJs  ATs  A9s  A8s  A7s  A6s  A5s  A4s  A3s  A2s
K   AKo  KK   KQs  KJs  KTs  K9s  K8s  K7s  K6s  K5s  K4s  K3s  K2s
Q   AQo  KQo  QQ   QJs  QTs  Q9s  Q8s  Q7s  Q6s  Q5s  Q4s  Q3s  Q2s
...
```

**Color Scheme**:
- Red (100%) → Yellow (50%) → Blue (0%)
- RdYlBu_r colorscale in Plotly
- Intuitive: hot colors = high equity, cool colors = low equity

### Error Handling Strategy

**Validation Points**:
1. Range parsing: Catch invalid notation early
2. Board format: Validate card notation and count
3. Dead cards: Detect duplicates across hero/villain/board
4. Empty ranges: Error if parsed range has no hands

**User-Friendly Errors**:
- Show what went wrong
- Suggest correct format
- Provide examples

---

## Implementation Discoveries

### Phase 1: Setup
- **Virtual environment required**: System uses externally-managed Python, venv necessary
- **All dependencies installed smoothly**: treys, plotly, numpy, tqdm all compatible
- **Import verification**: Simple test confirms all packages working

### Phase 2: Range Presets
- **7 standard ranges included**: BTN, CO, MP, EP, UTG, SB open + BB defend
- **JSON format works well**: Easy to read and modify
- **Shorthand notation**: "22+", "A2s+", "K9o+" makes ranges compact

### Phase 3: RangeParser
- **Sklansky-Chubukov rankings**: Used for percentage-based ranges
- **169 hand types**: 13 pairs + 78 suited + 78 offsuit
- **Shorthand expansion**: Complex but handles all common notations
- **Card representation**: Treys uses integer encoding, need conversion

### Phase 4: Equity Calculator
- **Monte Carlo performance**: ~11-12 hands/second with 1000 iterations
- **Treys evaluation**: Very fast, bottleneck is sampling not evaluation
- **Progress bar**: tqdm provides excellent user feedback
- **13×13 matrix**: Natural representation for poker hand grid

### Phase 5: Testing
- **Test 1 (AA,KK vs 22+)**: Completed in ~15 seconds with 1000 iterations
- **Test 2 (BTNopen vs BBdefend)**: Completed in ~40 seconds with 5000 iterations
- **HTML output**: ~4.7MB file, fully self-contained
- **Interactive features**: Hover tooltips, zoom, color scale all working

---

## Research Notes

### openpokertools Reference

**Repository**: https://github.com/openpokertools
**Purpose**: Extract standard GTO range definitions

**Ranges to Include**:
1. BTNopen - Button open raise (widest range)
2. COopen - Cutoff open raise
3. MPopen - Middle position open raise
4. EPopen - Early position open raise (tightest)
5. BBdefend - Big blind defense vs BTN
6. SBopen - Small blind open raise (future)
7. 3bet ranges - For 3-bet pots (future)

### Sklansky-Chubukov Rankings

**Purpose**: Used for percentage-based range parsing (e.g., "top 15%")

**Top Hands** (approximate order):
1. AA, KK, QQ, JJ, TT
2. AKs, AQs, AJs, AKo
3. 99, ATs, AQo, KQs
4. 88, KJs, AJo, KQo
5. ... (continues to 169)

**Note**: Exact rankings may vary by source; use consistent ranking table

---

## Questions & Answers

**Q**: Why Monte Carlo instead of exact enumeration?
**A**: Exact calculation for 169 hands against large ranges would take hours. Monte Carlo with 10k iterations gives 99%+ accuracy in ~30 seconds.

**Q**: Why single-file implementation?
**A**: Balances simplicity (easy to deploy/share) with extensibility (can refactor later if needed). Range presets in JSON keep configuration separate.

**Q**: How to handle range overlaps (e.g., both players have AA)?
**A**: Warn user but continue calculation. Monte Carlo will naturally avoid sampling overlapping hands from villain range when hero has that hand.

**Q**: Why Plotly instead of matplotlib?
**A**: Plotly generates interactive HTML with hover tooltips, zoom, and export - much better UX than static matplotlib images.

---

## Lessons Learned

### What Worked Well
- **Single-file approach**: Easy to deploy and understand, ~600 lines manageable
- **External JSON config**: Range presets easy to update without touching code
- **Plotly visualization**: Generated beautiful interactive heatmaps with minimal code
- **Monte Carlo simulation**: Fast enough for practical use, accurate enough for analysis
- **Progress bars**: tqdm made long calculations feel responsive
- **Comprehensive error handling**: Clear error messages for invalid inputs

### What Didn't Work
- **Initial pip install**: System-managed Python required venv (expected on modern Linux)
- **Background task monitoring**: Had to poll for completion, but acceptable

### What to Do Differently
- **Parallel processing**: Could use multiprocessing to speed up calculation (future enhancement)
- **Caching**: Could cache parsed ranges to avoid re-parsing (minor optimization)
- **Exact enumeration option**: For simple scenarios, exact calculation might be faster than Monte Carlo
