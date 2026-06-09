"""文件解析：从 Word / PDF / txt / 图片 中提取内容供批改"""
import io
import base64
from docx import Document
from pypdf import PdfReader


def extract_text_from_docx(data: bytes) -> str:
    doc = Document(io.BytesIO(data))
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())


def extract_text_from_pdf(data: bytes) -> str:
    reader = PdfReader(io.BytesIO(data))
    return "\n".join((page.extract_text() or "") for page in reader.pages).strip()


def extract_text_from_txt(data: bytes) -> str:
    for enc in ("utf-8", "gbk", "latin-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="ignore")


IMAGE_MEDIA = {
    "png": "image/png",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "gif": "image/gif",
    "webp": "image/webp",
}


def parse_upload(filename: str, data: bytes):
    """返回 (text, image_block)。图片返回 Anthropic 视觉 block，文本返回字符串。"""
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext == "docx":
        return extract_text_from_docx(data), None
    if ext == "pdf":
        return extract_text_from_pdf(data), None
    if ext in ("txt", "md"):
        return extract_text_from_txt(data), None
    if ext in IMAGE_MEDIA:
        block = {
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": IMAGE_MEDIA[ext],
                "data": base64.standard_b64encode(data).decode(),
            },
        }
        return "", block
    # 兜底当作文本
    return extract_text_from_txt(data), None
