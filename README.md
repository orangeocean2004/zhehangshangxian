# 教师作业批改助手（本地版）

基于 **Claude API** 的智能作业批改产品。支持语文 / 数学 / 英语作业批改与学情分析，
输入可以是文字、Word、PDF 或图片（拍照作业），并可在多个 Claude 模型档位间切换。

---

## ✨ 功能特性

- **多种输入**：粘贴文字 / 上传 Word(.docx) / PDF / txt / 图片（拍照作业，走视觉识别）
- **选择学科**：语文作文、数学解答题、英语作文、学情分析，各自使用标准化提示词模板
- **选择模型**：Claude Opus 4.8 / Sonnet 4.6 / Haiku 4.5 三档自由切换
- **格式化结果**：批改结果以 Markdown 渲染，分维度点评、表格、加粗重点清晰可读
- **安全设计**：API Key 仅存于后端环境变量，绝不下发前端

---

## 🚀 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 配置 API Key
复制 `.env.example` 为 `.env`，填入你的 Claude API Key：
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxx
```

### 3. 启动
- Windows：双击 `run.bat`
- Mac/Linux/Git Bash：`bash run.sh`
- 或手动：
```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

### 4. 使用
浏览器打开 http://127.0.0.1:8000

---

## 🧩 项目结构

```
homework-grader/
├── main.py            # FastAPI 后端：/api/config 与 /api/grade
├── prompts.py         # 学科提示词模板库 + 可选模型列表
├── parsers.py         # Word/PDF/txt/图片 解析
├── requirements.txt   # 依赖
├── .env.example       # API Key 配置样例
├── run.bat / run.sh   # 一键启动
└── static/            # 前端：index.html / style.css / app.js
```

---

## 🔧 技术栈

| 层 | 技术 |
| --- | --- |
| 后端 | Python 3 + FastAPI + Uvicorn |
| 大模型 | Anthropic Claude API（官方 SDK，免部署） |
| 文档解析 | python-docx、pypdf |
| 前端 | 原生 HTML/CSS/JS + marked（Markdown 渲染） |

---

## 📡 接口说明

- `GET /api/config` —— 返回可选学科与模型列表
- `POST /api/grade` —— 表单字段：`subject`、`model`、`text`（可选）、`file`（可选），返回批改结果

---

## ⚠️ 注意事项

- 数学题请附参考答案或关键步骤，批改更准确；
- 输入与上传都为空时会提示重新提交；
- API Key 切勿提交到公开仓库（`.env` 已建议加入 `.gitignore`）。
