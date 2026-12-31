![GitHub](https://img.shields.io/github/license/geozeke/parser201)
![PyPI](https://img.shields.io/pypi/v/parser201)
![PyPI - Status](https://img.shields.io/pypi/status/parser201)
![GitHub last commit](https://img.shields.io/github/last-commit/geozeke/parser201)
![GitHub issues](https://img.shields.io/github/issues/geozeke/parser201)
![PyPI - Downloads](https://img.shields.io/pypi/dm/parser201)
![GitHub repo size](https://img.shields.io/github/repo-size/geozeke/parser201)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/parser201)

<br>

<img
src="https://raw.githubusercontent.com/geozeke/parser201/main/assets/parser201-logo.png"
alt="Dinobox Logo" width="120"/>

## Features

The `parser201` module provides the `LogParser` class, which parses a
single line from an Apache access log and exposes its fields as object
attributes.

## Installation

```text
pip3 install parser201
```

## Usage

Read lines from an Apache access log and create a `LogParser` object for
each line:

```python
from parser201 import LogParser

with open('access.log', 'r') as f:
    for line in f:
        lp = LogParser(line)
        # Use lp as needed, for example by adding it to a list.
```

## Documentation

See the [parser201 documentation][def].

<!--------------------------------------------------------------------->

[def]: https://geozeke.github.io/parser201
