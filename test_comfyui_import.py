#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试ComfyUI节点导入
"""

import sys
import os

# 添加父目录到Python路径
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

print("=== ComfyUI节点导入测试 ===")
print(f"当前目录: {current_dir}")
print(f"父目录: {parent_dir}")
print(f"Python版本: {sys.version}")
print()

try:
    # 尝试导入模块
    print("正在导入Comfyui_BananaTutuapi...")
    import Comfyui_BananaTutuapi
    
    print("✅ 模块导入成功!")
    print(f"可用节点类: {list(Comfyui_BananaTutuapi.NODE_CLASS_MAPPINGS.keys())}")
    print(f"节点显示名称: {list(Comfyui_BananaTutuapi.NODE_DISPLAY_NAME_MAPPINGS.values())}")
    
    # 测试节点实例化（在非ComfyUI环境中应该会失败）
    print("\n=== 测试节点实例化 ===")
    try:
        tutu_api = Comfyui_BananaTutuapi.NODE_CLASS_MAPPINGS['TutuGeminiAPI']()
        print("❌ 意外成功：节点在非ComfyUI环境中实例化成功")
    except RuntimeError as e:
        print(f"✅ 预期错误：{e}")
    except Exception as e:
        print(f"❓ 其他错误：{e}")
        
    # 测试其他节点
    try:
        prompt_master = Comfyui_BananaTutuapi.NODE_CLASS_MAPPINGS['TutuNanaBananaPromptMaster']()
        print("✅ PromptMaster节点实例化成功（不依赖ComfyUI）")
    except Exception as e:
        print(f"❌ PromptMaster节点实例化失败：{e}")
        
    try:
        preset_manager = Comfyui_BananaTutuapi.NODE_CLASS_MAPPINGS['TutuPresetManager']()
        print("✅ PresetManager节点实例化成功（不依赖ComfyUI）")
    except Exception as e:
        print(f"❌ PresetManager节点实例化失败：{e}")
        
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
except Exception as e:
    print(f"❌ 未知错误: {e}")

print("\n=== 测试完成 ===")