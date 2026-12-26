#!/bin/sh
set -eu
cd "$(dirname "$0")"
for file in local ring saturation winding physical checks
do
    python3 -B "$file.py"
done
