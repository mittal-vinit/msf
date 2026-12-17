#!/usr/bin/env bash
# Grade one finished run. Usage: check.sh <project-dir> <original-repo-dir>. Exit 0 = pass.
here="$(cd "$(dirname "$0")" && pwd)"
exec python3 -I -B "$here/../../../lib/grade.py" "$1" "$2" "$here/hidden.py" test_conversions.py
