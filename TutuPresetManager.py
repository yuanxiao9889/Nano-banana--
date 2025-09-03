import time
import uuid
from typing import List, Dict, Any

# 复用 Tutu.py 中已实现的预设读写工具，避免重复代码
from .Tutu import (
    load_presets as _load_presets,
    save_all_presets as _save_all_presets,
    save_preset as _save_preset,
    delete_preset as _delete_preset,
    update_preset as _update_preset,
)

CATEGORY_NAME = "Tutu"
PRESET_CATEGORY = "text_presets"


def _ensure_category(data: Dict[str, Any]) -> Dict[str, Any]:
    if PRESET_CATEGORY not in data:
        data[PRESET_CATEGORY] = []
    return data


def _normalize_item(item: Dict[str, Any]) -> Dict[str, Any]:
    # 兼容历史结构：如果使用旧的 name/config，则映射为 title/content
    title = item.get("title") or item.get("name", "")
    content = item.get("content")
    if content is None:
        cfg = item.get("config")
        # config 可能存字符串，也可能是对象
        if isinstance(cfg, str):
            content = cfg
        elif isinstance(cfg, dict):
            content = cfg.get("content", "")
        else:
            content = ""
    return {
        "id": item.get("id", ""),
        "title": title,
        "content": content,
        "created_date": item.get("created_date", item.get("created_time", "")),
        "updated_date": item.get("updated_date", item.get("updated_time", "")),
    }


class TutuPresetManager:
    @classmethod
    def INPUT_TYPES(cls):
        # 简化为单一文本框输入
        return {
            "required": {},
            "optional": {
                "content": (
                    "STRING",
                    {"default": "", "multiline": True, "placeholder": "在此输入内容，点击下方'新增'按钮可保存为预设"},
                ),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("content",)
    FUNCTION = "emit"
    CATEGORY = CATEGORY_NAME

    # --- 核心执行：输出当前 UI 传入的内容 ---
    def emit(self, content: str = ""):
        return (content or "",)

    # --- 以下方法供前端 this.invokeMethod(...) 调用，实现 CRUD ---

    def list_presets(self) -> Dict[str, Any]:
        data = _load_presets()
        data = _ensure_category(data)
        items = [_normalize_item(x) for x in data.get(PRESET_CATEGORY, [])]
        return {"success": True, "data": items}

    def create_preset(self, title: str, content: str) -> Dict[str, Any]:
        title = (title or "").strip()
        if not title:
            return {"success": False, "message": "标题不能为空"}
        # 复用已有保存逻辑：将内容存入 config 字段（字符串），分类使用 text_presets
        _id = _save_preset(PRESET_CATEGORY, title, content, description="")
        return {"success": True, "id": _id}

    def update_preset(self, preset_id: str, title: str, content: str) -> Dict[str, Any]:
        if not (preset_id or "").strip():
            return {"success": False, "message": "缺少预设ID"}
        ok = _update_preset(
            PRESET_CATEGORY,
            preset_id,
            new_config=content,
            new_name=(title or "").strip() or None,
            new_description=None,
        )
        return {"success": ok}

    def delete_preset(self, preset_id: str) -> Dict[str, Any]:
        if not (preset_id or "").strip():
            return {"success": False, "message": "缺少预设ID"}
        ok = _delete_preset(PRESET_CATEGORY, preset_id)
        return {"success": ok}


# 节点注册映射
NODE_CLASS_MAPPINGS = {
    "TutuPresetManager": TutuPresetManager,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TutuPresetManager": "📁 Tutu 预设管理",
}