#!/usr/bin/env bash
# Tải ảnh BananaImageBD (phần phân loại giống) từ Mendeley Data, kiểm tra SHA-256 và
# sắp xếp vào thư mục theo lớp với tên snake_case.
#   bash scripts/download_data.sh             # ảnh gốc -> data/raw/<lớp>/
set -euo pipefail

URL="https://data.mendeley.com/public-files/datasets/ptfscwtnyz/files/2073f7f0-0531-466d-939a-21da4c0b1d3b/file_downloaded"
SHA256="df5c7ceac7be073fff761b7f8fbc9a7c65d34ee9fb7b4ac64905964b2aabbf1f"
FOLDER="Banana Classification Dataset"; DEST="data/raw"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

curl -fsSL -o "$TMP/banana.zip" "$URL"
echo "$SHA256  $TMP/banana.zip" | sha256sum -c -
unzip -q "$TMP/banana.zip" -d "$TMP/x"

for cls in "Bangla Kola" "Champa Kola" "Sabri Kola" "Sagor Kola"; do
  dst="$ROOT/$DEST/$(echo "$cls" | tr 'A-Z ' 'a-z_')"
  mkdir -p "$dst"
  cp "$TMP/x/$FOLDER/$cls"/* "$dst"/
  echo "$dst: $(ls "$dst" | wc -l) ảnh"
done
