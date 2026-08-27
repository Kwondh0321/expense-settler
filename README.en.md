# expense-settler

[한국어](README.md)

Minimize payments needed to settle shared expenses.

A small, dependency-free Python command-line tool that does one job well:
**settle shared expenses**.

## Highlights

- Focused CLI with predictable text output
- Python standard library only at runtime
- Importable core functions for reuse in scripts
- Unit tests and GitHub Actions CI

## Requirements

Python 3.11 or newer.

## Install

~~~bash
git clone https://github.com/Kwondh0321/expense-settler.git
cd expense-settler
python -m pip install .
~~~

For an isolated command-line installation, pipx install . also works.

## Quick start

~~~bash
expense-settler balances.csv
~~~

Run expense-settler --help for every option.

## Development

~~~bash
python -m unittest discover -s tests -v
python expense_settler.py --help
~~~

## Scope

This repository intentionally stays small. It favors transparent behavior,
standard formats, and composability with shell pipelines over a large
dependency tree or an interactive interface.

## License

MIT
