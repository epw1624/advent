#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 2 ]; then
  echo "Usage: $0 <day> <part>" >&2
  echo "Example: $0 1 1   (or: $0 day1 part1)" >&2
  exit 1
fi

day_arg="${1#day}"
part_arg="${2#part}"

day="day${day_arg}"
part="part${part_arg}"

py_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

cd "$py_root"
exec python3 -m "${day}.${part}"