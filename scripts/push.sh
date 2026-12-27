#!/bin/bash


TARGET="$1"
MESSAGE="$2"

if [ -z "$TARGET" ]; then
    echo "Usage: ./scripts/push.sh <path> \"<commit message>\""
    exit 1
fi

if [ ! -e "$TARGET" ]; then
    echo "Error: Target does not exist: $TARGET"
    exit 1
fi


if [ -z "$MESSAGE" ]; then
    MESSAGE="Update $TARGET - $(date '+%Y-%m-%d %H:%M')"
fi

if [[ -n "$(find "$TARGET" \( -name "*.pem" -o -name "*_key" -o -name "ssh_key*" \))" ]]; then
    echo "Error: Sensitive files detected. Aborting."
    exit 1
fi

if ! git diff --cached --quiet; then
    echo "Error: Other staged changes exist."
    exit 1
fi
git add -- "$TARGET"

if git diff --cached --quiet; then
    echo "No changes to commit."
else
    git commit -m "$MESSAGE"
fi

BRANCH=$(git branch --show-current)

    git pull --rebase
    git push -u origin "$BRANCH"
echo "Done: pushed $TARGET"
