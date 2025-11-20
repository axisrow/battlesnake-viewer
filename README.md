# battlesnake-viewer

Python implementation of Battlesnake Game States viewer (originally written in Java).

## Overview

`battlesnake-viewer` is the command-line tool that renders Battlesnake Game State states.

#### Features

- view game frame from battlesnake.com engine
- view saved moveRequest
- CLI

#### Supported games' data sources:
* file in Battle Snake JSON move request format
* battlesnake.com engine
* locale cache

#### Supported output formats

* `ascii`
  * uses utf8 squares to render game state
* `snek` 
  * based on Snek-Spec by Echosec. Plain text game representation that could be used for snake unit tests.

> A snake always begins and ends with capital letter, with the middle segments represented by lower case letters . By
> default Snek-Spec assumes your snake is the snake starting with S (for snake) and ending in T (for tail).
>
Thus `SttT` represents a snake with a length of 4 that is moving to the left.
Details [https://github.com/mike-anderson/snek-spec](https://github.com/mike-anderson/snek-spec?tab=readme-ov-file#snek-spec).

## Installation

### From Source

```bash
pip install -e .
```

Or install dependencies manually:
```bash
pip install -r requirements.txt
```

## Run

After installation, you can run the viewer:

```bash
battlesnake-viewer <uri|file>
```

Or run directly with Python:
```bash
python -m battlesnake.console_viewer <uri|file>
```

## Usage

```
Usage: battlesnake-viewer [OPTIONS] URI_OR_FILE

  Display Battlesnake game state.

  URI_OR_FILE: Uri of the Battlesnake engine game or JSON file.
  The JSON file should be in move request format. Examples:

    https://play.battlesnake.com/game/d3537a9c-8f1d-41f3-9596-0f4a38e00e29

    battlesnake://d3537a9c-8f1d-41f3-9596-0f4a38e00e29

    path/to/local-file.json

Options:
  -f, --format [ascii|snek]  Format for displaying the state. Default: ascii
  -t, --turn INTEGER         Display specific turn. Defaults to the last turn
  --color / --no-color       Enable colors. Default: true
  --help                     Show this message and exit.
```

## Examples

## ASCII rendering

##### standard game

<pre>

  01234567890
0 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#A00">◼</span><span style="color:#A00">◼</span><span style="color:#AAA">·</span>
9 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#0A0">◼</span><span style="color:#0A0">◼</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#A00">◼</span><span style="color:#A00">◼</span><span style="color:#AAA">·</span>
8 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#0A0">◼</span><span style="color:#0A0">◼</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#A00">◼</span><span style="color:#A00">▪</span><span style="color:#AAA">·</span>
7 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#0A0">◼</span><span style="color:#0A0">◼</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#A00">◙</span><span style="color:#A00">◼</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span>
6 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#0A0">▪</span><span style="color:#0A0">◙</span><b><span style="color:#A0A">●</span></b><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span>
5 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span>
4 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span>
3 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#A50">◼</span><span style="color:#A50">◙</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#0AA">▪</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span>
2 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#A50">◼</span><span style="color:#A50">▪</span><span style="color:#0AA">◼</span><span style="color:#0AA">◼</span><span style="color:#0AA">◼</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span>
1 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#0AA">◙</span><span style="color:#0AA">◼</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span>
0 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span>

</pre>

##### maze
<pre>

  0123456789012345678
0 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
9 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
8 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
7 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><b><span style="color:#A0A">●</span></b><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
6 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
5 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
4 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
3 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
2 <span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#0AA">◙</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span>
1 <span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#0AA">◼</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#A00">▪</span><span style="color:#A00">◼</span><span style="color:#A00">◙</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span>
0 <span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#0AA">▪</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span>
9 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
8 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#0A0">◙</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
7 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#0A0">◼</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
6 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#0A0">◼</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
5 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#0A0">◼</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
4 <span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#0A0">◼</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span>
3 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#0A0">▪</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
2 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
1 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>
0 <span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">#</span><span style="color:#AAA">·</span><span style="color:#AAA">#</span>


</pre>

## Snek spec rendering

<pre>

  01234567890
0 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>
9 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#0AA">t</span><span style="color:#0AA">t</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>
8 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#0AA">S</span><span style="color:#0AA">T</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>
7 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#0A0">v</span><span style="color:#0A0">V</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>
6 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#0A0">v</span><span style="color:#0A0">v</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>
5 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#0A0">U</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>
4 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><b><span style="color:#A0A">0</span></b><span style="color:#AAA">-</span>
3 <b><span style="color:#A0A">0</span></b><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>
2 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>
1 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>
0 <span style="color:#AAA">-</span><span style="color:#AAA">-</span><b><span style="color:#A0A">0</span></b><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span><b><span style="color:#A0A">0</span></b><span style="color:#AAA">-</span><span style="color:#AAA">-</span><span style="color:#AAA">-</span>

</pre>
