#!/usr/bin/env bash
set -euo pipefail
SRC="${1:?source dir}"; DEST="${2:?dest dir}"; mkdir -p "$DEST"
STAMP=$(date +%F-%H%M); tar -czf "$DEST/backup-$STAMP.tar.gz" -C "$SRC" .
sha256sum "$DEST/backup-$STAMP.tar.gz" > "$DEST/backup-$STAMP.sha256"
sha256sum -c "$DEST/backup-$STAMP.sha256" && echo "backup verified: $DEST/backup-$STAMP.tar.gz"
