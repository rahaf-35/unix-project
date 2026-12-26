#!/bin/bash

echo "Starting upload process..."

git add .

if git diff --cached --quiet; then
    echo "No changes to upload."
    exit 0
fi

if ! git commit -m "Update project"; then
    echo "Commit failed!"
    exit 1
fi
git pull --rebase origin master || exit 1
if git push origin master; then
    echo "Upload completed successfully!"
else
    echo "Upload failed!"
    exit 1
fi
# Upload script test

