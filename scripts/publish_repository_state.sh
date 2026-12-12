#!/usr/bin/env bash
# For the disposable main-branch Actions checkout. Never publish a stale generation.
set -euo pipefail

if [[ "${GITHUB_ACTIONS:-}" != true || "${GITHUB_REF:-}" != refs/heads/main ]]; then
  echo "State publication requires a main-branch Actions run." >&2
  exit 1
fi

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
export PYTHONDONTWRITEBYTECODE=1

for attempt in 1 2 3; do
  base=$(git rev-parse HEAD)
  if [[ -n "$(git status --porcelain)" ]]; then
    echo "Expected a clean checkout before generating state." >&2
    exit 1
  fi
  echo "Generating and testing repository state at $base (attempt $attempt)"
  python3 scripts/sync_repository_state.py
  git add -A
  python3 -m pytest tests
  # Tests must not change the files being published.
  git diff --exit-code --stat
  if git diff --cached --quiet; then
    echo "Repository state is already synchronized."
    exit 0
  fi

  git diff --cached --stat
  git commit -m "Sync generated repository state"
  if git push origin HEAD:refs/heads/main; then
    exit 0
  fi
  # Retry only a real branch advance. A rebase could replay derived files
  # over changed inputs. Rebuild them on the newer revision instead.
  git fetch --no-tags origin refs/heads/main
  next=$(git rev-parse FETCH_HEAD)
  if [[ "$base" == "$next" ]] || ! git merge-base --is-ancestor "$base" "$next"; then
    echo "Push failed without a fast-forward on main." >&2
    exit 1
  fi
  if [[ "$attempt" == 3 ]]; then
    echo "Main kept advancing during state generation." >&2
    exit 1
  fi
  git switch --detach "$next"
done
