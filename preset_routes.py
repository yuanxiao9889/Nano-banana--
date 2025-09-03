import json
import os
from aiohttp import web
from aiohttp.web import RouteTableDef

# 预设文件路径
PRESET_FILE = os.path.join(os.path.dirname(__file__), "tutu_text_presets.json")

def ensure_preset_file():
    """确保预设文件存在"""
    if not os.path.exists(PRESET_FILE):
        with open(PRESET_FILE, 'w', encoding='utf-8') as f:
            json.dump({"presets": []}, f, ensure_ascii=False, indent=2)

def load_presets_from_file():
    """从文件加载预设"""
    ensure_preset_file()
    try:
        with open(PRESET_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get("presets", [])
    except Exception as e:
        print(f"[Tutu] 加载预设文件失败: {e}")
        return []

def save_presets_to_file(presets):
    """保存预设到文件"""
    try:
        with open(PRESET_FILE, 'w', encoding='utf-8') as f:
            json.dump({"presets": presets}, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"[Tutu] 保存预设文件失败: {e}")
        return False

# 创建路由表
routes = RouteTableDef()

@routes.get('/tutu/presets/list')
async def get_presets(request):
    """获取预设列表"""
    try:
        presets = load_presets_from_file()
        return web.json_response({"presets": presets})
    except Exception as e:
        return web.json_response({"error": str(e)}, status=500)

@routes.post('/tutu/presets/save')
async def save_presets(request):
    """保存预设列表"""
    try:
        data = await request.json()
        presets = data.get("presets", [])
        
        if save_presets_to_file(presets):
            return web.json_response({"success": True})
        else:
            return web.json_response({"error": "保存失败"}, status=500)
    except Exception as e:
        return web.json_response({"error": str(e)}, status=500)

@routes.get('/tutu/presets/export')
async def export_presets(request):
    """导出预设为JSON文件"""
    try:
        presets = load_presets_from_file()
        import json
        from datetime import datetime
        
        export_data = {
            "export_time": datetime.now().isoformat(),
            "version": "1.0",
            "presets": presets
        }
        
        json_content = json.dumps(export_data, ensure_ascii=False, indent=2)
        
        response = web.Response(
            text=json_content,
            content_type='application/json',
            charset='utf-8'
        )
        response.headers['Content-Disposition'] = 'attachment; filename="tutu_presets_export.json"'
        return response
    except Exception as e:
        return web.json_response({"error": str(e)}, status=500)

@routes.post('/tutu/presets/import')
async def import_presets(request):
    """导入预设从JSON文件"""
    try:
        data = await request.json()
        import_data = data.get("import_data", {})
        merge_mode = data.get("merge", False)  # 是否合并模式
        
        # 验证导入数据格式
        if not isinstance(import_data, dict) or "presets" not in import_data:
            return web.json_response({"error": "无效的导入数据格式"}, status=400)
        
        imported_presets = import_data.get("presets", [])
        
        if merge_mode:
            # 合并模式：与现有预设合并
            existing_presets = load_presets_from_file()
            existing_titles = {preset.get("title", "") for preset in existing_presets}
            
            # 只添加不重复的预设
            new_presets = []
            for preset in imported_presets:
                title = preset.get("title", "")
                if title and title not in existing_titles:
                    new_presets.append(preset)
            
            final_presets = existing_presets + new_presets
        else:
            # 替换模式：完全替换现有预设
            final_presets = imported_presets
        
        if save_presets_to_file(final_presets):
            return web.json_response({
                "success": True,
                "imported_count": len(imported_presets),
                "total_count": len(final_presets)
            })
        else:
            return web.json_response({"error": "保存导入的预设失败"}, status=500)
    except Exception as e:
        return web.json_response({"error": str(e)}, status=500)

def get_routes():
    """获取路由表"""
    return routes