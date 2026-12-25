#!/usr/bin/env bash
# Phase 6 full run: seeds -> notes -> link fix -> fact check -> diagrams. Every stage skips finished work, so re-run to resume.
export PYTHONUTF8=1
HERE="$(cd "$(dirname "$0")" && pwd)"
BATCH="${1:-2026-12-24-fishing}"
V="D:\\10_pur3v4d3r's-vault"
SEEDS="$V\\999-report-organizing\\_extractor-output\\_synthetic-seeds\\$BATCH"
OUT="$V\\9999-fishing-inventory\\permanent-notes"
P6="D:\\01-projects\\fishing-inventory\\pipeline\\phase6"
V6="$HERE/../report-extraction-to-permanent-notes-building-v6"
cd "$HERE"
# the 8 approved pilot terms already have notes
mkdir -p "$P6/briefs/$BATCH" && cp -n "$P6/briefs/$BATCH-pilot/"*.yaml "$P6/briefs/$BATCH/"
echo "=== seeds $(date)"; python 41_phase6_seeds.py --all --batch $BATCH
echo "=== notes $(date)"; (cd "$V6" && python pipeline_v6.py --input-dir "$SEEDS" --output-dir "$OUT" --model qwen3.8:27b --no-think \
  --timeout 900 --omit-empty-links --no-figures --no-gate --report-runs "$P6\\full-run.json")
echo "=== links $(date)"; python 42_phase6_links.py "$OUT"
echo "=== fact check $(date)"; python 43_phase6_judge.py "$OUT"
echo "=== diagrams $(date)"; (cd "$V6" && python add_diagrams.py --input-dir "$OUT" --model qwen3.8:27b --no-think --timeout 900)
echo "=== plain-text diagrams $(date)"; python 45_phase6_ascii.py "$OUT"
echo "=== finish $(date)"; python 46_phase6_finish.py
echo "=== DONE $(date)"
