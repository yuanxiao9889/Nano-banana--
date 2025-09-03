import os
import sys

# 添加ComfyUI路径到sys.path
comfyui_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
if comfyui_path not in sys.path:
    sys.path.append(comfyui_path)

try:
    import server
    from .preset_routes import get_routes
    
    # 获取服务器实例并注册路由
    def register_preset_routes():
        """注册预设管理路由"""
        try:
            if hasattr(server, 'PromptServer'):
                # 等待服务器实例创建
                if hasattr(server.PromptServer, 'instance') and server.PromptServer.instance:
                    app = server.PromptServer.instance.app
                    routes = get_routes()
                    app.add_routes(routes)
                    print("[Tutu] 预设管理API路由已成功注册")
                    return True
                else:
                    # 如果实例还没创建，尝试直接获取类并添加路由
                    print("[Tutu] 服务器实例尚未创建，稍后重试")
                    return False
            else:
                print("[Tutu] 未找到PromptServer类")
                return False
        except Exception as e:
            print(f"[Tutu] 注册预设路由时出错: {e}")
            return False
    
    # 立即尝试注册
    if not register_preset_routes():
        # 如果立即注册失败，设置延迟注册
        import threading
        import time
        
        def delayed_register():
            """延迟注册路由"""
            for i in range(10):  # 最多尝试10次
                time.sleep(1)  # 等待1秒
                if register_preset_routes():
                    break
                print(f"[Tutu] 路由注册重试 {i+1}/10")
        
        # 在后台线程中延迟注册
        thread = threading.Thread(target=delayed_register, daemon=True)
        thread.start()
        
except ImportError as e:
    print(f"[Tutu] 无法导入server模块: {e}")
except Exception as e:
    print(f"[Tutu] 服务器扩展初始化失败: {e}")