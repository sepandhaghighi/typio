<div align="center">
<img src="https://github.com/sepandhaghighi/typio/raw/main/otherfiles/logo.png" width="320">
<h1>Typio: Make Your Terminal Type Like a Human</h1>
<br/>
<a href="https://www.python.org/"><img src="https://img.shields.io/badge/built%20with-Python3-green.svg" alt="built with Python3"></a>
<a href="https://github.com/sepandhaghighi/typio"><img alt="GitHub repo size" src="https://img.shields.io/github/repo-size/sepandhaghighi/typio"></a>
<a href="https://badge.fury.io/py/typio"><img src="https://badge.fury.io/py/typio.svg" alt="PyPI version"></a>
<a href="https://anaconda.org/sepandhaghighi/typio"><img src="https://anaconda.org/sepandhaghighi/typio/badges/version.svg"></a>
<a href="https://codecov.io/gh/sepandhaghighi/typio"><img src="https://codecov.io/gh/sepandhaghighi/typio/graph/badge.svg?token=UPhwanwQVw"></a>
</div>			
				
## Overview	

<p align="justify">
Typio is a lightweight Python library that prints text to the terminal as if it were being typed by a human. It supports multiple typing modes (character, word, line, sentence, typewriter, and adaptive), configurable delays and jitter for natural variation, and seamless integration with existing code via a simple function, decorator, or context manager. Typio is designed to be minimal, extensible, and safe, making it ideal for demos, CLIs, tutorials, and storytelling in the terminal.
</p>

<table>
	<tr>
		<td align="center">PyPI Counter</td>
		<td align="center"><a href="http://pepy.tech/project/typio"><img src="http://pepy.tech/badge/typio"></a></td>
	</tr>
	<tr>
		<td align="center">Github Stars</td>
		<td align="center"><a href="https://github.com/sepandhaghighi/typio"><img src="https://img.shields.io/github/stars/sepandhaghighi/typio.svg?style=social&label=Stars"></a></td>
	</tr>
</table>



<table>
	<tr> 
		<td align="center">Branch</td>
		<td align="center">main</td>	
		<td align="center">dev</td>	
	</tr>
	<tr>
		<td align="center">CI</td>
		<td align="center"><img src="https://github.com/sepandhaghighi/typio/actions/workflows/test.yml/badge.svg?branch=main"></td>
		<td align="center"><img src="https://github.com/sepandhaghighi/typio/actions/workflows/test.yml/badge.svg?branch=dev"></td>
	</tr>
</table>

<table>
    <tr> 
        <td align="center">Code Quality</td>
        <td align="center"><a href="https://www.codefactor.io/repository/github/sepandhaghighi/typio"><img src="https://www.codefactor.io/repository/github/sepandhaghighi/typio/badge" alt="CodeFactor"></a></td>
        <td align="center"><a href="https://app.codacy.com/gh/sepandhaghighi/typio/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade"><img src="https://app.codacy.com/project/badge/Grade/e047db39052a4be2859f299dd7f7ce3c"></a></td>
    </tr>
</table>

## Installation		

### Source Code
- Download [Version 1.5](https://github.com/sepandhaghighi/typio/archive/v1.5.zip) or [Latest Source](https://github.com/sepandhaghighi/typio/archive/dev.zip)
- `pip install .`				

### PyPI

- Check [Python Packaging User Guide](https://packaging.python.org/installing/)     
- `pip install typio==1.5`

### Conda

- Check [Conda Managing Package](https://conda.io/)
- Update Conda using `conda update conda`
- Run `conda install sepandhaghighi::typio`


## Examples

See [examples](https://github.com/sepandhaghighi/typio/tree/main/examples) for runnable Typio examples.


## Usage

### Function

Use the `type_print` function to print text with human-like typing effects. You can configure the typing speed, randomness, typing mode, output stream, and flushing behavior.

#### Examples

```python
from typio import type_print
from typio import TypeMode

type_print("Hello, world!")

type_print(
    "Typing with style and personality.",
    delay=0.06,
    jitter=0.02,
	end="\n",
    mode=TypeMode.ADAPTIVE,
    flush=False,
)
```

You can also redirect the output to any file-like object:

```python
with open("output.txt", "w") as file:
    type_print("Saved with typing effects.", file=file)
```

#### Parameters

| Name | Type | Description | Default |
|------|------|-------------|---------|
| `text` | `str` | Text to be printed | -- |
| `delay` | `float` | Base delay (seconds) between emitted units | `0.04` |
| `jitter` | `float` | Random delay variation (seconds) | `0` |
| `end` | `str` | Ending character(s) | `\n` |
| `mode` | `TypeMode \| Callable` | Typing mode (built-in or custom) | `TypeMode.CHAR` |
| `seed` | `int` | Random seed for reproducible output | `None` |
| `file` | `TextIOBase` | Output stream | `sys.stdout` |
| `flush` | `bool` | Automatically flush output after each emitted unit | `True` |


#### Built-in Modes

Typio supports the following modes:

| Mode | Description |
|------|-------------|
| `TypeMode.RANDOM`<sup>1,2</sup> | Select one built-in mode randomly |
| `TypeMode.RANDOM_SAFE` | Select one environment-safe built-in mode randomly |
| `TypeMode.CHAR` | Emit text **character by character** |
| `TypeMode.WORD` | Emit text **word by word**, preserving whitespace |
| `TypeMode.LINE` | Emit text **line by line** |
| `TypeMode.SENTENCE` | Emit text character by character with **longer pauses after `.`, `!`, `?`** |
| `TypeMode.TYPEWRITER` | Emit text character by character with **longer pauses after newlines** |
| `TypeMode.ADAPTIVE` | Emit text with **adaptive delays** based on character type (spaces, punctuation, alphanumeric) |
| `TypeMode.ACCELERATE` | Emit text character by character with **progressively decreasing delay** (gradually speeds up over time) |
| `TypeMode.DECELERATE` | Emit text character by character with **progressively increasing delay** (gradually slows down over time) |
| `TypeMode.BURST` | Emit text in bursts of characters followed by short pauses |
| `TypeMode.FAT_FINGER`<sup>1,2</sup> | Emit text mimicking human typos and corrections |
| `TypeMode.THOUGHTFUL` | Emit text while pause slightly before long words to simulate thinking |
| `TypeMode.HEARTBEAT` | Emit text with alternating short and long pauses to simulate a heartbeat-like rhythm |
| `TypeMode.REWIND`<sup>1</sup> | Emit text while occasionally deleting and retyping words to simulate reconsideration |
| `TypeMode.GLITCH`<sup>1</sup> | Emit text with occasional random glitches that are quickly corrected |
| `TypeMode.RANDOM_CASE` | Emit text with randomly varying character casing |
| `TypeMode.WAVE` | Emit text with sinusoidal delay variation |
| `TypeMode.STUTTER` | Emit text with stuttering effect on some words |
| `TypeMode.NERVOUS` | Emit text erratically typing with inconsistent pauses |
| `TypeMode.HESITATION` | Emit text with occasional pauses within words to simulate human hesitation |
| `TypeMode.OVERTHINK`<sup>1</sup> | Emit text while occasionally deleting and retyping a chunk of text to simulate overthinking |
| `TypeMode.CONFIDENT` | Emit text quickly with brief pauses, adding longer delays after punctuation to simulate confident typing |
| `TypeMode.ECHO` | Emit text with occasional repetition of characters faintly, like a glitchy terminal echo |
| `TypeMode.DRUNK` | Emit text with erratic timing and occasional character duplication or skipping |
| `TypeMode.GLIDE` | Emit text with smooth deceleration then acceleration |
| `TypeMode.FOCUS_DRIFT` | Emit text with occasional attention drift, causing slowdowns and pauses mid-word |
| `TypeMode.RUBBER_DUCK`<sup>2</sup> | Emit text while occasionally repeating fragments as if explaining thoughts aloud to a rubber duck |
| `TypeMode.PANIC`<sup>1,2</sup> | Emit text with an increasing rate of typos and progressively slower typing to simulate panic |


> [!NOTE]
> <sup>1</sup> May have terminal/environment limitations    
> <sup>2</sup> May have issues with non-English text


### Decorator/Context Manager

Use the `@typestyle` decorator to apply typing effects to all `print` calls within a function without modifying the function's implementation.

```python
from typio import typestyle
from typio import TypeMode

@typestyle(delay=0.05, mode=TypeMode.TYPEWRITER, flush=True)
def intro():
    print("Welcome to Typio.")
    print("Every print is typed.")

intro()
```

Use `typestyle` with a `with` statement to apply typing effects to every `print()` call inside a specific block.

```python
from typio import typestyle, TypeMode

with typestyle(delay=0.05, mode=TypeMode.TYPEWRITER, flush=True):
    print("This line is typed.")
    print("So is this one.")

print("This line uses the normal output stream.")
```

#### Parameters

| Name | Type | Description | Default |
|------|------|-------------|---------|
| `delay` | `float` | Base delay (seconds) between emitted units | `0.04` |
| `jitter` | `float` | Random delay variation (seconds) | `0` |
| `seed` | `int` | Random seed for reproducible output | `None` |
| `mode` | `TypeMode \| Callable` | Typing mode (built-in or custom) | `TypeMode.CHAR` |
| `flush` | `bool` | Automatically flush output after each emitted unit | `True` |

### Custom Mode

Typio also allows defining custom typing modes.

A custom mode is a callable that receives a `TypioContext` instance and the text to be printed.

#### Examples

The following custom mode, `dramatic`, adds longer pauses after punctuation to create a dramatic typing effect.

```python
from typio import TypioContext

def dramatic(ctx: TypioContext, text: str):
    for ch in text:
        ctx.emit(ch)
        if ch in ".!?":
            ctx.sleep(delay=ctx.delay * ctx.random.uniform(3, 7))
```

Usage with `type_print` function:

```python
type_print(
    "Wait... what?!",
    mode=dramatic,
    delay=0.05,
    jitter=0.02,
    flush=True
)
```

Usage with `@typestyle` decorator:

```python
@typestyle(delay=0.06, mode=dramatic, flush=True)
def demo():
    print("This is serious.")
    print("Very serious!")

demo()
```

#### Parameters

This table describes the `TypioContext` API, which is the interface exposed to custom typing modes for emitting text, controlling timing, and accessing delay settings.

| Name | Type | Description |
|------|------|-------------|
| `emit(text)` | `method` | Emit a text fragment using typing effects |
| `sleep(delay=None, jitter=None)` | `method` | Pause execution with optional delay and jitter override |
| `flush()` | `method` | Flush the underlying output stream |
| `delay` | `property` | Base delay in seconds |
| `jitter` | `property` | Jitter value in seconds |
| `random` | `property` | Random generator controlled by Typio's `seed` parameter |


### CLI

Typio provides a simple command line interface for printing text with typing effects.

#### Examples

```console
> typio "Hello world!" --mode=typewriter --delay=0.03
```

Pass `--seed` to make randomized modes reproducible:

```console
> typio "Hello world!" --mode=glitch --seed=42
```

Use `random` to select one built-in mode:

```console
> typio "Hello world!" --mode=random --seed=42
```

List all available typing modes:

```console
> typio --list-modes
```

#### Options

| Option         | Type    | Description                                | Default |
| -------------- | ------- | ------------------------------------------ | ------- |
| `text`         | `str`   | Text to be printed (positional argument)   | `None`  |
| `--text`       | `str`   | Text to be printed (optional argument)     | `None`  |
| `--version`    | `bool`  | Display Typio version                      | `False` |
| `--list-modes` | `bool`  | List all available typing modes            | `False` |
| `--delay`      | `float` | Base delay (seconds) between emitted units | `0.04`  |
| `--jitter`     | `float` | Random delay variation (seconds)           | `0.0`   |
| `--end`        | `str`   | Ending character(s)                        | `\n`    |
| `--mode`       | `str`   | Typing mode                                | `char`  |
| `--seed`       | `int`   | Random seed for reproducible output        | `None`  |

> [!NOTE]
> If no text is provided, Typio prints its default overview. `--text` replaces `text` if both are provided.
 

## Screen Record

<div align="center">

<img src="https://github.com/sepandhaghighi/typio/raw/main/otherfiles/help.gif">

</div>

## Issues & Bug Reports			

Just fill an issue and describe it. We'll check it ASAP!

- Please complete the issue template

## Show Your Support
								
<h3>Star This Repo</h3>					

Give a ⭐️ if this project helped you!

<h3>Donate to Our Project</h3>	

<h4>Bitcoin</h4>
1KtNLEEeUbTEK9PdN6Ya3ZAKXaqoKUuxCy
<h4>Ethereum</h4>
0xcD4Db18B6664A9662123D4307B074aE968535388
<h4>Litecoin</h4>
Ldnz5gMcEeV8BAdsyf8FstWDC6uyYR6pgZ
<h4>Doge</h4>
DDUnKpFQbBqLpFVZ9DfuVysBdr249HxVDh
<h4>Tron</h4>
TCZxzPZLcJHr2qR3uPUB1tXB6L3FDSSAx7
<h4>Ripple</h4>
rN7ZuRG7HDGHR5nof8nu5LrsbmSB61V1qq
<h4>Binance Coin</h4>
bnb1zglwcf0ac3d0s2f6ck5kgwvcru4tlctt4p5qef
<h4>Tether</h4>
0xcD4Db18B6664A9662123D4307B074aE968535388
<h4>Dash</h4>
Xd3Yn2qZJ7VE8nbKw2fS98aLxR5M6WUU3s
<h4>Stellar</h4>		
GALPOLPISRHIYHLQER2TLJRGUSZH52RYDK6C3HIU4PSMNAV65Q36EGNL
<h4>Zilliqa</h4>
zil1knmz8zj88cf0exr2ry7nav9elehxfcgqu3c5e5
<h4>Coffeete</h4>
<a href="http://www.coffeete.ir/opensource">
<img src="http://www.coffeete.ir/images/buttons/lemonchiffon.png" style="width:260px;" />
</a>

