#!/bin/zsh
set -eu
cd "${0:A:h}"
if ! command -v node >/dev/null; then
  runtimes=("$HOME"/.local/share/fnm/node-versions/v*/installation/bin/node(NnOn))
  if (( ! ${#runtimes} )); then echo "Install Node 22 or later first."; exit 1; fi
  export PATH="${runtimes[1]:h}:$PATH"
fi
url="http://127.0.0.1:${WORKSPACE_PORT:-4203}/"
available() {
  curl -fsS --max-time 1 "$url" 2>/dev/null | grep -q 'Decision Library · Local workspace'
}
if available; then open "$url"; exit; fi
node desk.mjs &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
for attempt in {1..50}; do
  if available; then open "$url"; wait "$pid"; exit; fi
  sleep .2
done
echo "Could not start the library. Run node desk.mjs verify in this folder."
exit 1
