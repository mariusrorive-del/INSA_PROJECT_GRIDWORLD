#!/usr/bin/env sh
# Run the whole test suite:  ./test.sh
# Extra arguments go to pytest, for example:  ./test.sh tests/test_s4_enemies.py
cd "$(dirname "$0")" || exit 1
exec uv run python -m pytest -q "$@"
