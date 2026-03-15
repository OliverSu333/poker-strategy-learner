#!/usr/bin/env python3
"""
Poker Equity Calculator with Heatmap Visualization

This tool calculates equity for all 169 poker hand types against a given opponent range
and generates a PNG heatmap for visual analysis.

Usage:
    python equity_calc.py --range1 BTNopen --range2 BBdefend
    python equity_calc.py --range1 "AA,KK,QQ" --range2 "top 20%" --board "Ah Kh Qh"
"""

import json
import random
import argparse
from typing import List, Tuple, Dict, Optional
from itertools import combinations
import sys

try:
    from treys import Card, Evaluator, Deck
    import numpy as np
    from tqdm import tqdm
    import matplotlib.pyplot as plt
    import matplotlib.colors as mcolors
except ImportError as e:
    print(f"Error: Missing required package. Please install dependencies:")
    print("  pip install treys numpy tqdm matplotlib")
    sys.exit(1)


# Custom Exceptions
class RangeParseError(Exception):
    """Raised when range parsing fails"""
    pass


class BoardFormatError(Exception):
    """Raised when board format is invalid"""
    pass


class PresetNotFoundError(Exception):
    """Raised when preset range is not found"""
    pass


class DeadCardError(Exception):
    """Raised when duplicate cards are detected"""
    pass


class RangeParser:
    """Parse various range input formats into hand combinations"""

    RANKS = ['A', 'K', 'Q', 'J', 'T', '9', '8', '7', '6', '5', '4', '3', '2']
    SUITS = ['h', 'd', 'c', 's']

    # Sklansky-Chubukov hand rankings for percentage ranges
    HAND_RANKINGS = [
        'AA', 'KK', 'QQ', 'JJ', 'TT', 'AKs', '99', 'AQs', 'AKo', 'AJs', 'KQs',
        '88', 'ATs', 'AQo', 'KJs', 'QJs', 'KTs', 'AJo', '77', 'JTs', 'QTs',
        'A9s', 'KQo', '66', 'ATo', 'JTo', 'QJo', 'A8s', 'K9s', 'KJo', 'Q9s',
        'T9s', 'A7s', 'QTo', '55', 'J9s', 'KTo', 'A6s', 'Q8s', 'K8s', '98s',
        'T8s', 'A5s', 'J8s', '44', 'A4s', 'Q7s', 'K7s', 'A3s', '97s', 'T7s',
        'J7s', 'Q6s', 'K6s', 'A2s', '87s', '33', '96s', 'Q5s', 'K5s', 'J6s',
        'T6s', '86s', '76s', 'Q4s', 'K4s', 'J5s', '22', 'Q3s', 'K3s', 'T5s',
        '95s', 'J4s', 'Q2s', 'K2s', '85s', 'J3s', 'T4s', '75s', '94s', 'J2s',
        'T3s', '65s', '84s', '93s', 'T2s', '74s', '54s', '92s', '64s', '83s',
        '82s', '73s', '53s', '63s', '43s', '72s', '52s', '62s', '42s', '32s',
        'AJo', 'ATo', 'KQo', 'A9o', 'KJo', 'QJo', 'A8o', 'KTo', 'QTo', 'A7o',
        'JTo', 'K9o', 'A6o', 'Q9o', 'K8o', 'J9o', 'A5o', 'T9o', 'Q8o', 'K7o',
        'A4o', 'J8o', 'Q7o', 'K6o', 'A3o', 'T8o', 'Q6o', 'K5o', 'J7o', 'A2o',
        'Q5o', 'K4o', 'T7o', 'J6o', 'Q4o', 'K3o', '97o', 'J5o', 'Q3o', 'K2o',
        'T6o', 'J4o', 'Q2o', '96o', 'J3o', 'T5o', 'J2o', '86o', 'T4o', '95o',
        'T3o', '76o', 'T2o', '85o', '94o', '75o', '93o', '65o', '84o', '92o',
        '74o', '54o', '83o', '64o', '82o', '73o', '53o', '72o', '63o', '43o',
        '52o', '62o', '42o', '32o'
    ]

    def __init__(self, presets_file='range_presets.json'):
        """Initialize parser and load range presets"""
        self.presets = {}
        try:
            with open(presets_file, 'r') as f:
                self.presets = json.load(f)
        except FileNotFoundError:
            print(f"Warning: {presets_file} not found. Preset ranges will not be available.")
        except json.JSONDecodeError as e:
            print(f"Warning: Invalid JSON in {presets_file}: {e}")

    def list_presets(self) -> Dict[str, str]:
        """Return dictionary of preset names and descriptions"""
        return {name: data['description'] for name, data in self.presets.items()}

    def parse(self, range_str: str) -> List[Tuple[str, str]]:
        """
        Parse range string into list of hand combinations

        Supports:
        - Text notation: "AA,KK,AKs"
        - Shorthand: "22+,A2s+,K9o+"
        - Percentage: "top 15%"
        - Preset: "BTNopen"
        """
        range_str = range_str.strip()

        # Check if it's a percentage
        if 'top' in range_str.lower() and '%' in range_str:
            return self._parse_percentage(range_str)

        # Check if it's a preset
        if range_str in self.presets:
            return self._parse_preset(range_str)

        # Otherwise parse as text notation
        return self._parse_text_notation(range_str)

    def _parse_text_notation(self, text: str) -> List[Tuple[str, str]]:
        """Parse comma-separated hand notation"""
        hands = []
        parts = [p.strip() for p in text.split(',')]

        for part in parts:
            try:
                expanded = self._expand_shorthand(part)
                for hand_str in expanded:
                    hands.extend(self._hand_to_combos(hand_str))
            except Exception as e:
                raise RangeParseError(f"Invalid hand notation '{part}': {e}")

        return hands

    def _parse_percentage(self, pct_str: str) -> List[Tuple[str, str]]:
        """Parse percentage range (e.g., 'top 15%')"""
        try:
            # Extract percentage number
            pct = float(pct_str.lower().replace('top', '').replace('%', '').strip())
            num_hands = int(len(self.HAND_RANKINGS) * pct / 100)
            top_hands = self.HAND_RANKINGS[:num_hands]

            hands = []
            for hand_str in top_hands:
                hands.extend(self._hand_to_combos(hand_str))

            return hands
        except Exception as e:
            raise RangeParseError(f"Invalid percentage format '{pct_str}': {e}")

    def _parse_preset(self, name: str) -> List[Tuple[str, str]]:
        """Parse preset range from JSON"""
        if name not in self.presets:
            raise PresetNotFoundError(f"Preset '{name}' not found. Available: {list(self.presets.keys())}")

        hand_notations = self.presets[name]['hands']
        hands = []

        for notation in hand_notations:
            expanded = self._expand_shorthand(notation)
            for hand_str in expanded:
                hands.extend(self._hand_to_combos(hand_str))

        return hands

    def _expand_shorthand(self, notation: str) -> List[str]:
        """
        Expand shorthand notation to list of hands

        Examples:
        - "22+" → ["22", "33", ..., "AA"]
        - "A2s+" → ["A2s", "A3s", ..., "AKs"]
        - "K9o+" → ["K9o", "KTo", "KJo", "KQo", "KAo"]
        - "AKs" → ["AKs"]
        """
        notation = notation.strip()

        # Check if it's a range (ends with +)
        if notation.endswith('+'):
            base = notation[:-1]

            # Pair range (e.g., "22+")
            if len(base) == 2 and base[0] == base[1]:
                rank = base[0]
                start_idx = self.RANKS.index(rank)
                return [r + r for r in self.RANKS[:start_idx + 1]]

            # Suited range (e.g., "A2s+")
            elif len(base) == 3 and base[2] == 's':
                high_rank = base[0]
                low_rank = base[1]
                low_idx = self.RANKS.index(low_rank)
                high_idx = self.RANKS.index(high_rank)
                return [high_rank + r + 's' for r in self.RANKS[high_idx + 1:low_idx + 1]]

            # Offsuit range (e.g., "K9o+")
            elif len(base) == 3 and base[2] == 'o':
                high_rank = base[0]
                low_rank = base[1]
                low_idx = self.RANKS.index(low_rank)
                high_idx = self.RANKS.index(high_rank)
                return [high_rank + r + 'o' for r in self.RANKS[high_idx + 1:low_idx + 1]]

            else:
                raise RangeParseError(f"Invalid shorthand notation: {notation}")

        # Single hand
        else:
            return [notation]

    def _hand_to_combos(self, hand_str: str) -> List[Tuple[str, str]]:
        """
        Convert hand string to list of card combinations

        Examples:
        - "AA" → [('Ah', 'Ad'), ('Ah', 'Ac'), ...]  (6 combos)
        - "AKs" → [('Ah', 'Kh'), ('Ad', 'Kd'), ...]  (4 combos)
        - "AKo" → [('Ah', 'Kd'), ('Ah', 'Kc'), ...]  (12 combos)
        """
        if len(hand_str) == 2:
            # Pair
            rank = hand_str[0]
            cards = [rank + suit for suit in self.SUITS]
            return list(combinations(cards, 2))

        elif len(hand_str) == 3:
            high_rank = hand_str[0]
            low_rank = hand_str[1]
            suited = hand_str[2] == 's'

            combos = []
            for suit1 in self.SUITS:
                for suit2 in self.SUITS:
                    if suited and suit1 == suit2:
                        combos.append((high_rank + suit1, low_rank + suit2))
                    elif not suited and suit1 != suit2:
                        combos.append((high_rank + suit1, low_rank + suit2))

            return combos

        else:
            raise RangeParseError(f"Invalid hand format: {hand_str}")


class EquityCalculator:
    """Calculate equity using Monte Carlo simulation"""

    def __init__(self, iterations=10000):
        """Initialize calculator with number of Monte Carlo iterations"""
        self.iterations = iterations
        self.evaluator = Evaluator()

    def calculate_equity(self, hero_hand: Tuple[str, str],
                        villain_range: List[Tuple[str, str]],
                        board: List[str] = []) -> float:
        """
        Calculate hero's equity against villain's range

        Args:
            hero_hand: Tuple of two cards (e.g., ('Ah', 'Kh'))
            villain_range: List of possible villain hands
            board: List of board cards (0-5 cards)

        Returns:
            Win rate as percentage (0-100)
        """
        if not villain_range:
            raise RangeParseError("Villain range is empty")

        # Convert cards to Treys format
        hero_cards = [Card.new(c) for c in hero_hand]
        board_cards = [Card.new(c) for c in board]
        dead_cards = set(hero_cards + board_cards)

        wins = 0
        ties = 0

        for _ in range(self.iterations):
            # Sample random villain hand from range
            villain_hand = random.choice(villain_range)
            villain_cards = [Card.new(c) for c in villain_hand]

            # Skip if villain hand conflicts with dead cards
            if any(c in dead_cards for c in villain_cards):
                continue

            # Deal remaining board cards
            current_board = board_cards.copy()
            current_dead = dead_cards | set(villain_cards)

            while len(current_board) < 5:
                deck = Deck()
                deck.cards = [c for c in deck.cards if c not in current_dead]
                card = deck.draw(1)[0]
                current_board.append(card)
                current_dead.add(card)

            # Evaluate both hands
            hero_score = self.evaluator.evaluate(current_board, hero_cards)
            villain_score = self.evaluator.evaluate(current_board, villain_cards)

            # Compare (lower score is better in Treys)
            if hero_score < villain_score:
                wins += 1
            elif hero_score == villain_score:
                ties += 0.5

        equity = (wins + ties) / self.iterations * 100
        return equity

    def generate_heatmap(self, range1: str, range2: str,
                        board: List[str] = [],
                        output: str = 'equity_heatmap.png',
                        parser: Optional[RangeParser] = None):
        """
        Generate equity heatmap for all 169 hand types

        Args:
            range1: Hero's range (not used for heatmap, but for context)
            range2: Villain's range to calculate against
            board: Board cards
            output: Output HTML filename
            parser: RangeParser instance (creates new if None)
        """
        if parser is None:
            parser = RangeParser()

        # Parse villain range
        villain_range = parser.parse(range2)
        print(f"Villain range ({range2}): {len(villain_range)} combinations")

        # Get all 169 hand types
        hand_types = self._get_all_hand_types()

        # Calculate equity for each hand type
        equity_data = {}
        print(f"\nCalculating equity for 169 hand types ({self.iterations} iterations each)...")

        for hand_type, card1, card2, is_suited in tqdm(hand_types, desc="Progress"):
            # Use first combo of this hand type
            hero_hand = (card1, card2)

            try:
                equity = self.calculate_equity(hero_hand, villain_range, board)
                equity_data[hand_type] = equity
            except Exception as e:
                print(f"\nWarning: Failed to calculate {hand_type}: {e}")
                equity_data[hand_type] = 0.0

        # Generate heatmap
        generator = HeatmapGenerator()
        generator.create_and_save(equity_data, range2, board, output)

        print(f"\n✓ Heatmap saved to: {output}")

    def _get_all_hand_types(self) -> List[Tuple[str, str, str, bool]]:
        """
        Get all 169 hand types with representative cards

        Returns:
            List of (hand_type, card1, card2, is_suited)
        """
        ranks = RangeParser.RANKS
        hand_types = []

        # Pairs (13 types)
        for rank in ranks:
            hand_type = rank + rank
            card1 = rank + 'h'
            card2 = rank + 'd'
            hand_types.append((hand_type, card1, card2, False))

        # Non-pairs (156 types: 78 suited + 78 offsuit)
        for i, high_rank in enumerate(ranks):
            for low_rank in ranks[i + 1:]:
                # Suited
                hand_type = high_rank + low_rank + 's'
                card1 = high_rank + 'h'
                card2 = low_rank + 'h'
                hand_types.append((hand_type, card1, card2, True))

                # Offsuit
                hand_type = high_rank + low_rank + 'o'
                card1 = high_rank + 'h'
                card2 = low_rank + 'd'
                hand_types.append((hand_type, card1, card2, False))

        return hand_types


class HeatmapGenerator:
    """Generate heatmap PNG using Matplotlib"""

    RANKS = ['A', 'K', 'Q', 'J', 'T', '9', '8', '7', '6', '5', '4', '3', '2']

    def create_and_save(self, equity_data: Dict[str, float],
                       villain_range: str, board: List[str],
                       output: str):
        """Create heatmap and save to PNG file"""
        matrix, labels = self._create_matrix(equity_data)
        self._generate_matplotlib_figure(matrix, labels, villain_range, board, output)

    def _create_matrix(self, equity_data: Dict[str, float]) -> Tuple[np.ndarray, np.ndarray]:
        """
        Create 13x13 matrix from equity data

        Layout:
        - Diagonal: Pairs (AA, KK, ...)
        - Upper right: Suited hands
        - Lower left: Offsuit hands
        """
        matrix = np.zeros((13, 13))
        labels = np.empty((13, 13), dtype=object)

        for i, rank1 in enumerate(self.RANKS):
            for j, rank2 in enumerate(self.RANKS):
                if i == j:
                    # Pair
                    hand = rank1 + rank2
                    equity = equity_data.get(hand, 0.0)
                    matrix[i][j] = equity
                    labels[i][j] = f"{hand}<br>{equity:.1f}%"

                elif i < j:
                    # Suited (upper right)
                    hand = rank1 + rank2 + 's'
                    equity = equity_data.get(hand, 0.0)
                    matrix[i][j] = equity
                    labels[i][j] = f"{hand}<br>{equity:.1f}%"

                else:
                    # Offsuit (lower left)
                    hand = rank2 + rank1 + 'o'
                    equity = equity_data.get(hand, 0.0)
                    matrix[i][j] = equity
                    labels[i][j] = f"{hand}<br>{equity:.1f}%"

        return matrix, labels

    def _generate_matplotlib_figure(self, matrix: np.ndarray, labels: np.ndarray,
                                    villain_range: str, board: List[str], output: str):
        """Generate Matplotlib heatmap figure and save to PNG"""
        board_str = ' '.join(board) if board else 'Preflop'
        title = f"Equity vs {villain_range}\nBoard: {board_str}"

        # Create figure
        fig, ax = plt.subplots(figsize=(12, 10))

        # Create heatmap with RdYlBu_r colormap (Red-Yellow-Blue reversed)
        im = ax.imshow(matrix, cmap='RdYlBu_r', aspect='auto', vmin=0, vmax=100)

        # Set ticks
        ax.set_xticks(np.arange(len(self.RANKS)))
        ax.set_yticks(np.arange(len(self.RANKS)))
        ax.set_xticklabels(self.RANKS)
        ax.set_yticklabels(self.RANKS)

        # Labels
        ax.set_xlabel('Second Card', fontsize=12)
        ax.set_ylabel('First Card', fontsize=12)
        ax.set_title(title, fontsize=14, pad=20)

        # Add text annotations
        for i in range(len(self.RANKS)):
            for j in range(len(self.RANKS)):
                # Extract hand label and equity from labels array
                label_text = labels[i][j]
                if '<br>' in label_text:
                    hand, equity_str = label_text.split('<br>')
                else:
                    hand = label_text
                    equity_str = f"{matrix[i][j]:.1f}%"

                # Choose text color based on background
                text_color = 'white' if matrix[i][j] < 50 else 'black'
                ax.text(j, i, f"{hand}\n{equity_str}",
                       ha="center", va="center", color=text_color, fontsize=8)

        # Add colorbar
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Equity %', rotation=270, labelpad=20)

        # Tight layout
        plt.tight_layout()

        # Save to file
        plt.savefig(output, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"\n✓ Heatmap saved to: {output}")


def parse_board(board_str: str) -> List[str]:
    """Parse board string into list of cards"""
    if not board_str:
        return []

    cards = board_str.strip().split()

    if len(cards) > 5:
        raise BoardFormatError(f"Board cannot have more than 5 cards: {board_str}")

    # Validate card format
    for card in cards:
        if len(card) != 2:
            raise BoardFormatError(f"Invalid card format: {card}")
        if card[0] not in RangeParser.RANKS:
            raise BoardFormatError(f"Invalid rank: {card[0]}")
        if card[1] not in RangeParser.SUITS:
            raise BoardFormatError(f"Invalid suit: {card[1]}")

    # Check for duplicates
    if len(cards) != len(set(cards)):
        raise BoardFormatError(f"Duplicate cards in board: {board_str}")

    return cards


def main():
    """CLI entry point"""
    parser = argparse.ArgumentParser(
        description='Poker Equity Calculator with Heatmap Visualization',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --range1 BTNopen --range2 BBdefend
  %(prog)s --range1 "AA,KK,QQ" --range2 "top 20%%"
  %(prog)s --range1 BTNopen --range2 "AA,KK" --board "Ah Kh Qh"
  %(prog)s --list-presets
        """
    )

    parser.add_argument('--range1', help='Hero range (for context)')
    parser.add_argument('--range2', help='Villain range to calculate against')
    parser.add_argument('--board', default='', help='Board cards (e.g., "Ah Kh Qh")')
    parser.add_argument('--iterations', type=int, default=10000,
                       help='Monte Carlo iterations (default: 10000)')
    parser.add_argument('--output', default='equity_heatmap.png',
                       help='Output PNG file (default: equity_heatmap.png)')
    parser.add_argument('--list-presets', action='store_true',
                       help='List available preset ranges')

    args = parser.parse_args()

    # Initialize parser
    range_parser = RangeParser()

    # List presets if requested
    if args.list_presets:
        print("\nAvailable preset ranges:")
        for name, desc in range_parser.list_presets().items():
            print(f"  {name:15s} - {desc}")
        return

    # Validate required arguments
    if not args.range2:
        parser.error("--range2 is required (or use --list-presets)")

    try:
        # Parse board
        board = parse_board(args.board)

        # Calculate and generate heatmap
        calc = EquityCalculator(iterations=args.iterations)
        calc.generate_heatmap(args.range1 or "All hands", args.range2, board, args.output, range_parser)

    except (RangeParseError, BoardFormatError, PresetNotFoundError, DeadCardError) as e:
        print(f"\nError: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
