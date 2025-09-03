"""
🎨 Tutu Nano Banana Prompt Master v2.0
Unified Template System with Advanced Management

Author: Tutu API Team  
Version: 2.0.0 - Unified Architecture
"""

import re
import json
import os
from datetime import datetime

# ======================== Template Management Functions ========================

def get_presets_file():
    """Get the path to presets file"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(current_dir, "presets.json")

def load_templates():
    """Load all templates from file"""
    try:
        with open(get_presets_file(), 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("[Prompt Master] Template file not found, using empty config")
        return {"gemini": []}
    except json.JSONDecodeError:
        print("[Prompt Master] 模板文件格式错误，使用默认配置")
        return {"gemini": []}

# Template saving functionality removed for simplicity

# Template name translation mapping
TEMPLATE_NAME_MAPPING = {
    # English to Chinese
    "Professional Portrait": "专业人像摄影",
    "Cinematic Landscape": "电影级风景摄影", 
    "Product Photography": "商品摄影",
    "Digital Concept Art": "数字概念艺术",
    "Anime Style Art": "日式动漫插画",
    "Photorealistic Render": "超写实渲染",
    "Classical Oil Painting": "古典油画",
    "Watercolor Painting": "水彩画",
    "Cyberpunk Future": "赛博朋克未来",
    "Vintage Film Photography": "复古胶片摄影",
    "Architectural Photography": "建筑摄影",
    "Gourmet Food Photography": "美食摄影",
    # Chinese to English (reverse mapping)
    "专业人像摄影": "Professional Portrait",
    "电影级风景摄影": "Cinematic Landscape",
    "商品摄影": "Product Photography", 
    "数字概念艺术": "Digital Concept Art",
    "日式动漫插画": "Anime Style Art",
    "超写实渲染": "Photorealistic Render",
    "古典油画": "Classical Oil Painting",
    "水彩画": "Watercolor Painting",
    "赛博朋克未来": "Cyberpunk Future",
    "复古胶片摄影": "Vintage Film Photography",
    "建筑摄影": "Architectural Photography",
    "美食摄影": "Gourmet Food Photography"
}

def translate_template_name(name, to_chinese=True):
    """Translate template name between Chinese and English"""
    if to_chinese:
        return TEMPLATE_NAME_MAPPING.get(name, name)
    else:
        # Find English name by Chinese name
        for eng, chn in TEMPLATE_NAME_MAPPING.items():
            if chn == name:
                return eng
        return name

def get_template_options():
    """Get template options for dropdown with Chinese names"""
    try:
        templates = load_templates()
        gemini_templates = templates.get("gemini", [])
        
        # Start with built-in options (Chinese display)
        options = ["自定义输入", "自动检测场景"]
        
        # Add saved templates with Chinese names (name field is already in Chinese)
        for template in gemini_templates:
            chinese_name = template["name"]  # name field is already in Chinese
            options.append(chinese_name)
            
        return options
    except:
        return ["自定义输入", "自动检测场景"]

def get_template_by_name(name):
    """Get template by name (supports both Chinese and English names)"""
    if name in ["Custom Input", "Auto Detect Scene", "自定义输入", "自动检测场景"]:
        return None
        
    try:
        templates = load_templates()
        
        for template in templates.get("gemini", []):
            # Match by Chinese name (stored in JSON)
            if template["name"] == name:
                return template
                
        # If not found by Chinese name, try English name mapping
        english_name = translate_template_name(name, to_chinese=False)
        for template in templates.get("gemini", []):
            chinese_name = translate_template_name(english_name, to_chinese=True)
            if template["name"] == chinese_name:
                return template
                
        return None
    except:
        return None

# Template management functions removed - keeping system simple and focused

# ======================== Auto Detection System ========================

def detect_scene_type(prompt_text):
    """Intelligently detect scene type from prompt"""
    prompt_lower = prompt_text.lower()
    
    detection_map = {
        "Professional Portrait": [
            "person", "man", "woman", "face", "portrait", "headshot", "profile", 
            "character", "people", "human", "model", "actor", "celebrity"
        ],
        "Cinematic Landscape": [
            "landscape", "mountain", "forest", "ocean", "beach", "sky", "sunset", 
            "sunrise", "nature", "outdoor", "scenery", "vista", "horizon"
        ],
        "Product Photography": [
            "product", "bottle", "phone", "car", "watch", "jewelry", "gadget", 
            "device", "object", "item", "commercial", "brand"
        ],
        "Digital Concept Art": [
            "fantasy", "dragon", "magic", "wizard", "castle", "sci-fi", "alien", 
            "spaceship", "futuristic", "concept", "creature", "mythical"
        ],
        "Anime Style Art": [
            "anime", "manga", "kawaii", "chibi", "japanese", "otaku", "waifu", 
            "cartoon", "animated", "character design"
        ],
        "Architectural Photography": [
            "building", "architecture", "house", "tower", "bridge", "city", 
            "urban", "structure", "construction", "skyscraper"
        ],
        "Gourmet Food Photography": [
            "food", "dish", "meal", "restaurant", "cooking", "recipe", "cuisine", 
            "delicious", "tasty", "gourmet", "chef"
        ]
    }
    
    # Score each category
    scores = {}
    for category, keywords in detection_map.items():
        score = sum(1 for keyword in keywords if keyword in prompt_lower)
        if score > 0:
            scores[category] = score
    
    # Return highest scoring category or None
    if scores:
        best_match = max(scores, key=scores.get)
        return best_match
    
    return None

# ======================== Optimization Functions ========================

class PromptOptimizer:
    """Advanced prompt optimization system"""
    
    def __init__(self, language="英文优化"):
        self.language = language
        self.setup_optimization_data()
    
    def setup_optimization_data(self):
        """Setup optimization data based on official guidelines"""
        
        # Quality enhancement terms - categorized by art style
        self.quality_terms = {
            "English": {
                "basic": ["high quality", "detailed"],
                "professional": ["highly detailed", "professional quality", "exceptional detail"],
                "premium": ["studio-quality", "award-winning", "masterpiece"],
                "masterpiece": ["masterpiece", "legendary quality", "museum-worthy", "artistic perfection"],
                # Photography-specific terms
                "photography": ["commercial photography", "professional photography", "studio photography"],
                # Art-specific terms
                "painting": ["artistic mastery", "fine art quality", "gallery-worthy"],
                "illustration": ["professional illustration", "high-end artwork", "publication quality"],
                "digital_art": ["digital mastery", "professional rendering", "high-resolution artwork"]
            },
            "Chinese": {
                "basic": ["高质量", "详细"],
                "professional": ["高度详细", "专业品质", "卓越细节"],
                "premium": ["工作室品质", "获奖作品", "杰作"],
                "masterpiece": ["大师级杰作", "传奇品质", "博物馆级收藏", "艺术完美"],
                # Photography-specific terms
                "photography": ["商业摄影级别", "专业摄影", "工作室摄影"],
                # Art-specific terms
                "painting": ["艺术大师级", "美术馆品质", "收藏级作品"],
                "illustration": ["专业插画", "高端艺术品", "出版级质量"],
                "digital_art": ["数字艺术大师级", "专业渲染", "高分辨率艺术品"]
            }
        }
        
        # Camera control terms
        self.camera_terms = {
            "wide_angle": {"English": "wide-angle shot", "Chinese": "广角镜头拍摄"},
            "macro": {"English": "macro photography", "Chinese": "微距摄影"},
            "low_angle": {"English": "low-angle perspective", "Chinese": "低角度视角"},
            "high_angle": {"English": "high-angle shot", "Chinese": "高角度俯拍"},
            "close_up": {"English": "close-up composition", "Chinese": "特写构图"},
            "medium_shot": {"English": "medium shot framing", "Chinese": "中景构图"}
        }
        
        # Lighting control terms  
        self.lighting_terms = {
            "studio": {"English": "professional studio lighting", "Chinese": "专业工作室灯光"},
            "natural": {"English": "natural lighting", "Chinese": "自然光照明"},
            "golden": {"English": "golden hour lighting", "Chinese": "黄金时刻光线"},
            "dramatic": {"English": "dramatic lighting", "Chinese": "戏剧性照明"},
            "soft": {"English": "soft lighting", "Chinese": "柔和照明"}
        }
    
    def detect_art_style(self, prompt, template_name="自定义输入"):
        """Detect art style from prompt and template to choose appropriate quality terms"""
        prompt_lower = prompt.lower()
        template_lower = template_name.lower()
        
        # Photography styles
        photography_keywords = ["photography", "photo", "portrait", "product", "commercial", "studio", "camera", "lens"]
        if any(keyword in template_lower or keyword in prompt_lower for keyword in photography_keywords):
            return "photography"
        
        # Painting styles
        painting_keywords = ["painting", "oil", "watercolor", "acrylic", "canvas", "brush", "paint", "classical"]
        if any(keyword in template_lower or keyword in prompt_lower for keyword in painting_keywords):
            return "painting"
            
        # Illustration styles
        illustration_keywords = ["illustration", "anime", "cartoon", "comic", "manga", "character design", "concept art"]
        if any(keyword in template_lower or keyword in prompt_lower for keyword in illustration_keywords):
            return "illustration"
            
        # Digital art styles
        digital_keywords = ["digital", "render", "3d", "cgi", "computer", "photorealistic", "artstation"]
        if any(keyword in template_lower or keyword in prompt_lower for keyword in digital_keywords):
            return "digital_art"
            
        # Default to general terms if no specific style detected
        return "premium"
    
    def add_quality_enhancement(self, prompt, level="专业", template_name="自定义输入"):
        """Add style-appropriate quality enhancement terms"""
        lang_key = "English" if self.language == "英文优化" else "Chinese"
        
        # Map Chinese level names to English keys
        level_map = {
            "基础": "basic",
            "专业": "professional", 
            "高级": "premium",
            "大师级": "masterpiece",
            "Basic Detail": "basic",
            "Professional Detail": "professional",
            "Premium Quality": "premium",
            "Masterpiece Level": "masterpiece"
        }
        
        # Normalize level to English key
        level_key = level_map.get(level, level)
        
        # Detect art style to choose appropriate quality terms
        art_style = self.detect_art_style(prompt, template_name)
        
        # Choose quality terms based on level and art style
        if level_key == "masterpiece":
            # For masterpiece level, use style-specific terms when available
            if art_style in self.quality_terms[lang_key]:
                # Use style-specific premium terms
                style_terms = self.quality_terms[lang_key][art_style][:1]  # Take 1 style-specific term
                general_terms = self.quality_terms[lang_key]["premium"][:1]  # Take 1 general premium term
                quality_list = style_terms + general_terms
            else:
                # Fallback to premium general terms
                quality_list = self.quality_terms[lang_key]["premium"]
        else:
            # Use general quality terms for other levels
            quality_list = self.quality_terms[lang_key].get(level_key, self.quality_terms[lang_key]["professional"])
        
        enhancements = []
        for term in quality_list[:2]:  # Add first 2 terms
            if term.lower() not in prompt.lower():
                prompt += f", {term}"
                enhancements.append(f"Added quality term: {term} (style: {art_style})")
        
        return prompt, enhancements
    
    def add_camera_control(self, prompt, camera_type):
        """Add camera control terms"""
        if camera_type in ["Auto Select", "自动选择"]:
            return prompt, []
            
        lang_key = "English" if self.language == "English Optimization" else "Chinese"
        
        camera_map = {
            # English mappings
            "Wide-angle Lens": "wide_angle",
            "Macro Shot": "macro", 
            "Low-angle Perspective": "low_angle",
            "High-angle Shot": "high_angle",
            "Close-up Shot": "close_up",
            "Medium Shot": "medium_shot",
            # Chinese mappings
            "广角镜头": "wide_angle",
            "微距拍摄": "macro",
            "低角度": "low_angle",
            "高角度": "high_angle",
            "特写": "close_up",
            "中景": "medium_shot"
        }
        
        camera_key = camera_map.get(camera_type)
        if camera_key and camera_key in self.camera_terms:
            term = self.camera_terms[camera_key][lang_key]
            if term.lower() not in prompt.lower():
                prompt += f", {term}"
                return prompt, [f"Added camera control: {term}"]
        
        return prompt, []
    
    def add_lighting_control(self, prompt, lighting_type):
        """Add lighting control terms"""
        if lighting_type in ["Auto Select", "自动选择"]:
            return prompt, []
            
        lang_key = "English" if self.language == "English Optimization" else "Chinese"
        
        lighting_map = {
            # English mappings
            "Studio Lighting": "studio",
            "Natural Lighting": "natural",
            "Golden Hour": "golden",
            "Dramatic Lighting": "dramatic", 
            "Soft Lighting": "soft",
            # Chinese mappings
            "工作室灯光": "studio",
            "自然光": "natural",
            "黄金时刻": "golden",
            "戏剧性": "dramatic",
            "柔和": "soft"
        }
        
        lighting_key = lighting_map.get(lighting_type)
        if lighting_key and lighting_key in self.lighting_terms:
            term = self.lighting_terms[lighting_key][lang_key]
            if term.lower() not in prompt.lower():
                prompt += f", {term}"
                return prompt, [f"Added lighting control: {term}"]
                
        return prompt, []
    
    def clean_prompt(self, prompt):
        """Clean and format prompt"""
        # Remove extra commas and spaces
        cleaned = re.sub(r'\s*,\s*,\s*', ', ', prompt)
        cleaned = re.sub(r'\s+', ' ', cleaned)
        cleaned = cleaned.strip()
        
        return cleaned

# ======================== Main Node Class ========================

class TutuNanaBananaPromptMaster:
    """
    🎨 Unified Template System v2.0
    Advanced prompt optimization with integrated template management
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "模板选择": (get_template_options(), {
                    "default": "自定义输入",
                    "tooltip": "选择模板：自定义输入（不使用模板）、自动检测（智能检测）、或已保存的模板"
                }),
                "创意想法": ("STRING", {
                    "multiline": True, 
                    "default": "",
                    "placeholder": "在此输入你的创意想法..."
                }),
                "语言优化": ([
                    "英文优化",
                    "中文优化"
                ], {"default": "英文优化"}),
                "细节级别": ([
                    "基础",
                    "专业", 
                    "高级",
                    "大师级"
                ], {"default": "专业"}),
            },
            "optional": {
                "镜头控制": ([
                    "自动选择",
                    "广角镜头",
                    "微距拍摄",
                    "低角度", 
                    "高角度",
                    "特写",
                    "中景"
                ], {"default": "自动选择"}),
                "灯光控制": ([
                    "自动选择",
                    "工作室灯光",
                    "自然光",
                    "黄金时刻",
                    "戏剧性",
                    "柔和"
                ], {"default": "自动选择"}),
                "质量增强": ("BOOLEAN", {
                    "default": True,
                    "label_on": "启用质量增强", 
                    "label_off": "仅基础质量"
                }),
                "自定义添加": ("STRING", {
                    "default": "",
                    "placeholder": "额外自定义条款（可选）..."
                }),
            }
        }

    RETURN_TYPES = ("STRING", "STRING", "STRING")
    RETURN_NAMES = ("优化后的提示词", "使用的模板", "优化报告") 
    FUNCTION = "process_prompt"
    CATEGORY = "Tutu"

    def process_prompt(self, 模板选择, 创意想法, 语言优化, 细节级别,
                      镜头控制="自动选择", 灯光控制="自动选择", 
                      质量增强=True, 自定义添加=""):
        """
        Main processing function - New unified logic:
        1. Select Template → 2. Optimize Prompt → 3. Combine → 4. Output
        """
        
        print(f"\n[Prompt Master] 🎨 ========== Processing Started ==========")
        print(f"[Prompt Master] 📝 User Input: {创意想法}")
        print(f"[Prompt Master] 🎯 Template: {模板选择}")
        print(f"[Prompt Master] 🌐 Language: {语言优化}")
        print(f"[Prompt Master] 📊 Detail Level: {细节级别}")
        
        # Normalize UI values (support Chinese labels)
        ts = normalize_option(模板选择, "template_selection")
        lang_norm = normalize_option(语言优化, "language")
        dl_norm = normalize_option(细节级别, "detail_level")
        cam_norm = normalize_option(镜头控制, "camera_control")
        light_norm = normalize_option(灯光控制, "lighting_control")
        
        # Validate input
        if not 创意想法.strip():
            return "请输入您的创意想法", "无模板", "错误：输入为空"
        
        original_input = 创意想法.strip()
        optimization_log = []
        
        # ======================== Step 1: Template Selection ========================
        selected_template = None
        template_name = "自定义输入"
        
        if ts == "Custom Input":
            # No template, use raw input
            optimized_prompt = original_input
            template_name = "自定义输入"
            print(f"[Prompt Master] 📝 Using custom input (no template)")
            
        elif ts == "Auto Detect Scene":
            # Auto detect and apply template
            detected_type = detect_scene_type(original_input)
            if detected_type:
                template = get_template_by_name(detected_type)
                if template:
                    selected_template = template
                    template_name = f"自动：{detected_type}"
                    print(f"[Prompt Master] 🔍 Auto-detected: {detected_type}")
                else:
                    optimized_prompt = original_input
                    template_name = "自动：无匹配"
                    print(f"[Prompt Master] 🔍 Auto-detected {detected_type}, but template not found")
            else:
                optimized_prompt = original_input
                template_name = "自动：未检测到"
                print(f"[Prompt Master] 🔍 No scene type detected, using raw input")
        else:
            # Use selected template (ts is the original selection, could be Chinese)
            template = get_template_by_name(模板选择)
            if template:
                selected_template = template
                template_name = 模板选择  # Use original name for display
                print(f"[Prompt Master] 📋 Using template: {模板选择}")
            else:
                optimized_prompt = original_input
                template_name = "Template Not Found"
                print(f"[Prompt Master] ❌ Template '{模板选择}' not found")
        
        # ======================== Step 2: Prompt Optimization ========================
        
        # Initialize optimizer
        optimizer = PromptOptimizer(lang_norm)

        # Apply optimizations to user input
        working_prompt = original_input
        
        # Add quality enhancement
        if 质量增强:
            quality_level = {
                "Basic Detail": "basic",
                "Professional Detail": "professional", 
                "Premium Quality": "premium",
                "Masterpiece Level": "masterpiece"
            }.get(dl_norm, "professional")
            
            working_prompt, quality_log = optimizer.add_quality_enhancement(working_prompt, quality_level, template_name)
            optimization_log.extend(quality_log)
        
        # Add camera control
        working_prompt, camera_log = optimizer.add_camera_control(working_prompt, cam_norm)
        optimization_log.extend(camera_log)
        
        # Add lighting control
        working_prompt, lighting_log = optimizer.add_lighting_control(working_prompt, light_norm)
        optimization_log.extend(lighting_log)
        
        # Add custom additions
        if 自定义添加.strip():
            working_prompt += f", {自定义添加.strip()}"
            optimization_log.append(f"添加自定义术语: {自定义添加.strip()}")
        
        # Clean the optimized prompt
        working_prompt = optimizer.clean_prompt(working_prompt)
        
        # ======================== Step 3: Template Combination ========================
        
        if selected_template:
            # Apply template with optimized prompt
            template_text = selected_template["config"]["prompt_template"]
            if "{prompt}" in template_text:
                final_prompt = template_text.replace("{prompt}", working_prompt)
            else:
                final_prompt = f"{template_text}, {working_prompt}"
            optimization_log.append(f"应用模板: {template_name}")
        else:
            # No template, use optimized prompt directly
            final_prompt = working_prompt
        
        # Final cleanup
        final_prompt = optimizer.clean_prompt(final_prompt)
        
        # ======================== Generate Report ========================
        
        report = self.generate_report(
            original_input, final_prompt, template_name, optimization_log, lang_norm
        )
        
        print(f"[Prompt Master] ✅ Processing completed")
        print(f"[Prompt Master] 📏 Output length: {len(final_prompt)} characters")
        print(f"[Prompt Master] 🎨 ========== Processing Finished ==========\n")
        
        return final_prompt, template_name, report

    def generate_report(self, original, final, template_name, log, language):
        """Generate detailed processing report"""
        report = f"""🎨 Prompt Master Processing Report
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 Original input length: {len(original)} characters
🎯 Template used: {template_name}
📏 Final output length: {len(final)} characters
📈 Growth: {len(final) - len(original)} characters

🛠️ Applied optimizations:
{chr(10).join([f"• {item}" for item in log]) if log else "• No specific optimizations applied"}

⭐ Unified template system - seamless integration
🕒 Processing time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        return report

# ======================== Node Registration ========================

NODE_CLASS_MAPPINGS = {
    "TutuNanaBananaPromptMaster": TutuNanaBananaPromptMaster
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TutuNanaBananaPromptMaster": "🎨 Tutu Nano Banana Prompt Master (优化节点)"
}


# Normalization helper to support Chinese UI labels while keeping internal logic stable

def normalize_option(value, category):
    # 双向映射：中文->英文 和 英文->中文
    mappings = {}
    if category == "template_selection":
        mappings = {
            # Built-in options
            "自定义输入": "Custom Input",
            "自动检测场景": "Auto Detect Scene",
            "Custom Input": "自定义输入",
            "Auto Detect Scene": "自动检测场景",
            # Template mappings (Chinese to English)
            "专业人像摄影": "Professional Portrait",
            "电影级风景摄影": "Cinematic Landscape",
            "商品摄影": "Product Photography",
            "数字概念艺术": "Digital Concept Art",
            "日式动漫插画": "Anime Style Art",
            "超写实渲染": "Photorealistic Render",
            "古典油画": "Classical Oil Painting",
            "水彩画": "Watercolor Painting",
            "赛博朋克未来": "Cyberpunk Future",
            "复古胶片摄影": "Vintage Film Photography",
            "建筑摄影": "Architectural Photography",
            "美食摄影": "Gourmet Food Photography",
            # Template mappings (English to Chinese)
            "Professional Portrait": "专业人像摄影",
            "Cinematic Landscape": "电影级风景摄影",
            "Product Photography": "商品摄影",
            "Digital Concept Art": "数字概念艺术",
            "Anime Style Art": "日式动漫插画",
            "Photorealistic Render": "超写实渲染",
            "Classical Oil Painting": "古典油画",
            "Watercolor Painting": "水彩画",
            "Cyberpunk Future": "赛博朋克未来",
            "Vintage Film Photography": "复古胶片摄影",
            "Architectural Photography": "建筑摄影",
            "Gourmet Food Photography": "美食摄影",
        }
    elif category == "language":
        mappings = {
            "英文优化": "English Optimization",
            "中文优化": "Chinese Optimization",
            "English Optimization": "英文优化",
            "Chinese Optimization": "中文优化",
        }
    elif category == "detail_level":
        mappings = {
            "基础": "Basic Detail",
            "专业": "Professional Detail",
            "高级": "Premium Quality",
            "大师级": "Masterpiece Level",
            "Basic Detail": "基础",
            "Professional Detail": "专业",
            "Premium Quality": "高级",
            "Masterpiece Level": "大师级",
        }
    elif category == "camera_control":
        mappings = {
            "自动选择": "Auto Select",
            "广角镜头": "Wide-angle Lens",
            "微距拍摄": "Macro Shot",
            "低角度": "Low-angle Perspective",
            "高角度": "High-angle Shot",
            "特写": "Close-up Shot",
            "中景": "Medium Shot",
            "Auto Select": "自动选择",
            "Wide-angle Lens": "广角镜头",
            "Macro Shot": "微距拍摄",
            "Low-angle Perspective": "低角度",
            "High-angle Shot": "高角度",
            "Close-up Shot": "特写",
            "Medium Shot": "中景",
        }
    elif category == "lighting_control":
        mappings = {
            "自动选择": "Auto Select",
            "工作室灯光": "Studio Lighting",
            "自然光": "Natural Lighting",
            "黄金时刻": "Golden Hour",
            "戏剧性": "Dramatic Lighting",
            "柔和": "Soft Lighting",
            "Auto Select": "自动选择",
            "Studio Lighting": "工作室灯光",
            "Natural Lighting": "自然光",
            "Golden Hour": "黄金时刻",
            "Dramatic Lighting": "戏剧性",
            "Soft Lighting": "柔和",
        }
    # Return mapped value or original if not found
    return mappings.get(value, value)
