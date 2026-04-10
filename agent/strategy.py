"""Simple Kuhn Poker strategy.

This is a working strategy that beginners can understand and modify.

Kuhn Poker Rules:
- 3 cards: Jack (J), Queen (Q), King (K)
- Each player gets 1 card
- Actions: check, bet, call, fold
- Pot starts at 2 chips (1 from each player)
- Bet size: 1 chip
"""

from typing import Dict, Any


def choose_action(observation: Dict[str, Any]) -> str:
    """Choose action for Kuhn Poker using simple heuristics.

    Strategy:
    - King (K): Always bet/call (strongest card)
    - Queen (Q): Bet sometimes, call if pot odds favorable
    - Jack (J): Check/fold (weakest card)

    Args:
        observation: Game state with:
            - legal_actions: ["check", "bet"] or ["call", "fold"]
            - own_card: "J", "Q", or "K"
            - pot: Current pot size
            - history: Previous actions in this hand

    Returns:
        action: Chosen action (must be in legal_actions)
    """
    legal_actions = observation["legal_actions"]
    card = observation["own_card"]
    history = observation.get("history", [])

    # === KING (STRONGEST) ===
    if card == "K":
        # Always bet with King
        if "bet" in legal_actions:
            return "bet"
        # Always call with King
        if "call" in legal_actions:
            return "call"
        # Check if we can't bet
        return "check"

    # === QUEEN (MEDIUM) ===
    if card == "Q":
        # Bet with Queen if opponent hasn't bet yet
        if "bet" in legal_actions and len(history) == 0:
            return "bet"

        # Call with Queen if pot odds are good
        if "call" in legal_actions:
            pot = observation.get("pot", 3)  # Default: 2 ante + 1 bet
            # Pot odds: We pay 1 to win pot+1
            # With Queen, we beat Jack (1/2 chance if opponent has random card)
            # Good pot odds if pot >= 2
            if pot >= 2:
                return "call"
            return "fold"

        # Check with Queen otherwise
        return "check"

    # === JACK (WEAKEST) ===
    if card == "J":
        # Never bet with Jack (worst card)
        if "bet" in legal_actions:
            return "check"

        # Fold to a bet with Jack (can't win)
        if "call" in legal_actions:
            return "fold"

        # Check if no bet
        return "check"

    # Fallback: Return first legal action
    return legal_actions[0]
