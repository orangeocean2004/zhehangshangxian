@echo off
REM 一键启动脚本（Windows）
cd /d %~dp0
if not exist .env (
  echo [提示] 未找到 .env，请复制 .env.example 为 .env 并填入你的 ANTHROPIC_API_KEY
)
echo 正在安装依赖...
pip install -r requirements.txt
echo 正在加载 .env 并启动服务...
for /f "usebackq tokens=1,* delims==" %%a in (".env") do set %%a=%%b
python -m uvicorn main:app --host 127.0.0.1 --port 8000
