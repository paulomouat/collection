#!/bin/sh
# Imports the latest generated contempworks pages and publishes the site.
set -eu
cd "$(dirname "$0")"

src=../contempworks/generated
if [ ! -d "$src" ]; then
    echo "Missing $src" >&2
    exit 1
fi

git checkout master
git pull
cp "$src"/*.html contempworks
git add -A
if git diff --cached --quiet; then
    echo "Nothing to commit."
else
    git commit -m "${1:-Updated contempworks.}"
    git push
fi
git checkout gh-pages
git pull
git merge -m "Merged latest from master" master
git push
git checkout master
