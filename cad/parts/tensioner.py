"""Tensioner block placeholder at the idler end."""

import build123d as bd
from cad import model


@model
def tensioner():
    block = bd.Box(40.0, 10.0, 40.0)
    result = bd.Compound(children=[block], label="tensioner_block")
    result.color = "#b45309"
    return result


if __name__ == "__main__":
    tensioner()
