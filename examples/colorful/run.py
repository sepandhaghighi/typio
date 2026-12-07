"""Print rainbow-colored text with Typio's typing effects."""

from rich.console import Console
from typio import TypioContext, type_print


console = Console()


def rainbow(ctx: TypioContext, text: str) -> None:
    """
    Type rainbow-colored characters, shifting the colors by one each line.
    
    :param ctx: Typio context
    :param text: text to print
    """
    colors = ["red", "orange1", "yellow", "green", "blue", "#4b0082", "#8f00ff"]
    for line_number, line in enumerate(text.splitlines(keepends=True)):
        for index, character in enumerate(line):
            color = colors[(index + line_number) % len(colors)]
            console.print(character, style=f"bold {color}", end="", highlight=False)
            ctx.sleep()


type_print("\n".join(["Love is Love!"] * 7), mode=rainbow, delay=0.06)
