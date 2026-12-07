"""Animate Art-generated ASCII text with Typio."""

from art import text2art
from typio import TypeMode, type_print

ascii_text = text2art("I love U!", font="small")

type_print(ascii_text, mode=TypeMode.LINE, delay=0.5, end="", flush=True) # line by line
type_print(ascii_text, mode=TypeMode.CHAR, delay=0.01, end="", flush=True) # and character by character
