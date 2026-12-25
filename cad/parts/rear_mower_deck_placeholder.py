"""P2 placeholder volume for the rear-mounted 600 mm mower deck.

Two 300 mm discs at 20 mm overlap are specified for P3; this box is only the
deck volume (depth 300 x width 600 x height 100 mm).
"""

import build123d as bd
from cad import model


@model
def rear_mower_deck_placeholder():
    deck = bd.Box(300.0, 600.0, 100.0)
    deck.label = "mower_rear_deck_600_placeholder"
    deck.color = "#dc2626"
    return deck


if __name__ == "__main__":
    rear_mower_deck_placeholder()
