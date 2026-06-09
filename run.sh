#!/usr/bin/env bash
# 一键启动脚本（Mac/Linux/Git Bash）
cd "$(dirname "$0")"
if [ ! -f .env ]; then
  echo "[提示] 未找到 .env，请复制 .env.example 为 .env 并填入 ANTHROPIC_API_KEY"
fi
echo "正在安装依赖..."
pip install -r requirements.txt
set -a; [ -f .env ] && . ./.env; set +a
echo "启动服务： http://127.0.0.1:8000"
python -m uvicorn main:app --host 127.0.0.1 --port 8000
