#!/usr/bin/env bash
# Builds the uiCA submodule. Needs network access (downloads uops.info data).
set -euo pipefail

cd "$(dirname "$0")/src/machine_code_analyzer/deps/uiCA"

# apply our patch only once, so this script can be rerun
if git apply --check ../uica.patch 2>/dev/null; then
    git apply ../uica.patch
fi
./setup.sh
