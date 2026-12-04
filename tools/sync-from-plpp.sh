#!/usr/bin/env bash
# 同步 PLPP 项目最新文档到课程仓 project-references/<date>/
# 用法: ./tools/sync-from-plpp.sh [PLPP本地路径] (默认 ../personalized-learning-platform-plus)
set -euo pipefail
COURSE_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PLPP="${1:-$COURSE_ROOT/../personalized-learning-platform-plus}"
[ -d "$PLPP" ] || { echo "PLPP repo not found: $PLPP"; exit 1; }
DATE=$(date +%Y-%m-%d)
# PROGRESS.md 缺失或格式变化时降级为 unknown,不中断同步
STAGE=$(grep -oE "^## 阶段[0-9]+" "$PLPP/PROGRESS.md" 2>/dev/null | tail -1 | grep -oE "[0-9]+" || echo "unknown")
DEST="$COURSE_ROOT/project-references/$DATE-stage$STAGE"
mkdir -p "$DEST"
cp "$PLPP/PROGRESS.md" "$DEST/" 2>/dev/null || echo "[sync] warn: PROGRESS.md not found, skipped"
for f in AUDIT_DOC_VS_CODE_2026-10-24.md PERFORMANCE_LOAD_TEST_REPORT.md \
         DEPLOYMENT_2NODE_RANCHER.md MANUAL_TEST_GUIDE_LAN.md \
         100K_ZERO_FAILURE_TEST_REPORT.md; do
  if [ -f "$PLPP/docs/$f" ]; then
    cp "$PLPP/docs/$f" "$DEST/"
  else
    echo "[sync] warn: docs/$f not found, skipped"
  fi
done
echo "[sync] copied -> $DEST"
echo "[sync] PLPP stage: $STAGE (course docs base: check 07-项目对接与同步/项目对接与同步机制.md §6)"
# diff 摘要:与最近一次快照对比,列出有变化的文件,提示需要复核的课次
PREV=$(ls -d "$COURSE_ROOT/project-references/"*stage* 2>/dev/null | grep -v "^$DEST$" | sort | tail -1 || true)
if [ -n "${PREV:-}" ]; then
  echo "[sync] diff vs $(basename "$PREV"):"
  diff -rq "$PREV" "$DEST" 2>/dev/null || true
fi
echo "[sync] TODO: 人工复核情境/任务单是否需要重渲染: python tools/generate.py"
