#!/bin/zsh
# Double-click in Finder or run in Terminal. Only use existing tools and weights.
set -eu
cd "${0:A:h}/../.."
if ! command -v node >/dev/null; then
  runtimes=("$HOME"/.local/share/fnm/node-versions/v*/installation/bin/node(NnOn))
  if (( ! ${#runtimes} )); then echo "Install Node 24 or later first."; exit 1; fi
  export PATH="${runtimes[1]:h}:$PATH"
fi
backends=("$HOME"/.lmstudio/extensions/backends/llama.cpp-*/llama-server(NnOn))
binary="${DESK_SERVER:-${backends[1]:-}}"
model="${DESK_MODEL:-$HOME/.lmstudio/models/lmstudio-community/Qwen3.5-9B-GGUF/Qwen3.5-9B-Q4_K_M.gguf}"
if [[ ! -x "$binary" || ! -r "$model" ]]; then
  echo 'Set DESK_SERVER and DESK_MODEL to your local llama-server executable and GGUF file.'
  exit 1
fi
if [[ ! -s _site/assets/decision-evidence.json && ! -s ai/decision-evidence.json ]]; then
  echo 'Build the site and run python3 scripts/build_decision_evidence.py first.'
  exit 1
fi
exec node scripts/decision-desk/server.mjs "$binary" "$model"
