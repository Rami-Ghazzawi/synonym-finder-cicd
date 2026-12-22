#!/usr/bin/env bash
# push.sh - upload one member's part of the project to GitHub
# Usage: ./scripts/push.sh <path> "<commit message>"

# -e: Exit immediately if a command fails.
# -u: Treat unset variables as errors.
# -o pipefail: Make a pipeline fail if any command in it fails.
set -euo pipefail

TARGET="${1:-}"
MESSAGE="${2:-}"

# parse the arguments
if [ -z "$TARGET" ]; then
    echo "Usage: ./scripts/push.sh <path> \"<commit message>\"" >&2
    exit 1
fi

if [ ! -e "$TARGET" ]; then
    echo "Error: Target does not exist: $TARGET" >&2
    exit 1
fi

# provide a default commit message
if [ -z "$MESSAGE" ]; then
    MESSAGE="Update $TARGET - $(date '+%Y-%m-%d %H:%M')"
fi

if find "$TARGET" \( -name "*.pem" -o -name "*_key" -o -name "ssh_key*" \) -print -quit | grep -q .; then
    echo "Error: Sensitive files detected. Aborting." >&2
    exit 1
fi

git add -- "$TARGET"

git commit -m "$MESSAGE"

if ! git pull --rebase; then
    echo "Error: Pull failed. Possible conflict. Resolve manually." >&2
    exit 1
fi
if ! git push; then
    echo "Error: Push failed." >&2
    exit 1
fi
echo "Done: pushed $TARGET"