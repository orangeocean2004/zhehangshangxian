"""教师作业批改助手 —— FastAPI 后端
API key 放在环境变量 ANTHROPIC_API_KEY，绝不暴露给前端。
"""
import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from anthropic import Anthropic

from prompts import SUBJECTS, MODELS
from parsers import parse_upload

app = FastAPI(title="教师作业批改助手")

API_KEY = os.environ.get("ANTHROPIC_API_KEY")
# 可选：第三方中转服务的接口地址；不设则走 Anthropic 官方
BASE_URL = os.environ.get("ANTHROPIC_BASE_URL") or None
client = Anthropic(api_key=API_KEY, base_url=BASE_URL) if API_KEY else None


@app.get("/api/config")
def get_config():
    """前端拉取可选学科与模型列表"""
    return {
        "subjects": [{"key": k, "label": v["label"]} for k, v in SUBJECTS.items()],
        "models": [{"key": k, "label": v} for k, v in MODELS.items()],
        "ready": client is not None,
    }


@app.post("/api/grade")
async def grade(
    subject: str = Form(...),
    model: str = Form(...),
    text: str = Form(""),
    file: UploadFile | None = File(None),
):
    if client is None:
        raise HTTPException(500, "服务未配置 ANTHROPIC_API_KEY")
    if subject not in SUBJECTS:
        raise HTTPException(400, "未知学科")
    if model not in MODELS:
        raise HTTPException(400, "未知模型")

    content_blocks = []
    homework_text = text.strip()

    if file is not None:
        data = await file.read()
        parsed_text, image_block = parse_upload(file.filename or "", data)
        if image_block:
            content_blocks.append(image_block)
        if parsed_text.strip():
            homework_text = (homework_text + "\n" + parsed_text).strip()

    if not homework_text and not content_blocks:
        raise HTTPException(400, "请输入或上传作业内容")

    if homework_text:
        content_blocks.append({"type": "text", "text": f"【作业内容】\n{homework_text}"})

    try:
        resp = client.messages.create(
            model=model,
            max_tokens=4096,
            system=SUBJECTS[subject]["prompt"],
            messages=[{"role": "user", "content": content_blocks}],
        )
        result = "".join(b.text for b in resp.content if b.type == "text")
    except Exception as e:
        raise HTTPException(502, f"模型调用失败：{e}")

    return JSONResponse({
        "subject": SUBJECTS[subject]["label"],
        "model": MODELS[model],
        "result": result,
    })


app.mount("/", StaticFiles(directory="static", html=True), name="static")
