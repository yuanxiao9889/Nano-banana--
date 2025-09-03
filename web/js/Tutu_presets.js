import { app } from "../../../scripts/app.js";
import { $el } from "../../../scripts/ui.js";

function createButton(text, onclick) {
  return $el("button.comfy-btn", {
    textContent: text,
    style: {
      fontSize: "14px",
      padding: "6px 12px",
      margin: "2px",
      cursor: "pointer",
    },
    onclick,
  });
}

function generateUniqueTitle(baseTitle, existingTitles) {
  const set = new Set(existingTitles);
  if (!set.has(baseTitle)) return baseTitle;
  let n = 2;
  let candidate = `${baseTitle} (${n})`;
  while (set.has(candidate)) {
    n++;
    candidate = `${baseTitle} (${n})`;
  }
  return candidate;
}

// 文件存储管理
class SimplePresetManager {
  constructor() {
    this.apiUrl = '/tutu/presets';
  }

  async getPresets() {
    try {
      const response = await fetch(`${this.apiUrl}/list`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json'
        }
      });
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      const data = await response.json();
      return data.presets || [];
    } catch (e) {
      console.error('读取预设失败:', e);
      return [];
    }
  }

  async savePresets(presets) {
    try {
      const response = await fetch(`${this.apiUrl}/save`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ presets })
      });
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return true;
    } catch (e) {
      console.error('保存预设失败:', e);
      return false;
    }
  }

  async addPreset(title, content) {
    const presets = await this.getPresets();
    const id = Date.now().toString();
    presets.push({ id, title, content, createdAt: new Date().toISOString() });
    return (await this.savePresets(presets)) ? id : null;
  }

  async updatePreset(id, title, content) {
    const presets = await this.getPresets();
    const index = presets.findIndex(p => p.id === id);
    if (index === -1) return false;
    presets[index] = { ...presets[index], title, content, updatedAt: new Date().toISOString() };
    return await this.savePresets(presets);
  }

  async deletePreset(id) {
    const presets = await this.getPresets();
    const filtered = presets.filter(p => p.id !== id);
    return await this.savePresets(filtered);
  }

  async exportPresets() {
    try {
      const response = await fetch(`${this.apiUrl}/export`, {
        method: 'GET'
      });
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      // 创建下载链接
      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'tutu_presets_export.json';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.URL.revokeObjectURL(url);
      
      return true;
    } catch (e) {
      console.error('导出预设失败:', e);
      return false;
    }
  }

  async importPresets(fileContent, mergeMode = false) {
    try {
      const importData = JSON.parse(fileContent);
      
      const response = await fetch(`${this.apiUrl}/import`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ 
          import_data: importData, 
          merge: mergeMode 
        })
      });
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      const result = await response.json();
      return result;
    } catch (e) {
      console.error('导入预设失败:', e);
      return { success: false, error: e.message };
    }
  }
}

app.registerExtension({
  name: "Tutu_presets",
  async beforeRegisterNodeDef(nodeType, nodeData, appRef) {
    if (nodeData.name !== "TutuPresetManager") return;

    const onNodeCreated = nodeType.prototype.onNodeCreated;
    nodeType.prototype.onNodeCreated = function () {
      const r = onNodeCreated?.apply(this, arguments);

      // 简单的状态管理
      this.presetManager = new SimplePresetManager();
      this.selectedPresetId = "";

      // 获取内容的函数
      const getContentWidget = () => this.widgets?.find?.(w => w.name === "content");
      const getContent = () => {
        const w = getContentWidget();
        return (w && (w.value ?? "")) || "";
      };
      const setContent = (v) => {
        const w = getContentWidget();
        if (w) {
          w.value = v;
          try { typeof w.callback === "function" && w.callback(v); } catch (_) {}
        }
      };

      // 预设下拉列表
      const presetSelect = $el("select", {
        style: {
          width: "100%",
          border: "1px solid var(--border-color)",
          borderRadius: "5px",
          padding: "6px 8px",
          backgroundColor: "var(--comfy-menu-bg)",
          color: "var(--fg-color)",
          marginBottom: "8px",
        },
        onchange: async () => {
          const id = presetSelect.value;
          this.selectedPresetId = id;

          if (id) {
            try {
              const presets = await this.presetManager.getPresets();
              const preset = presets.find(p => p.id === id);
              if (preset) {
                setContent(preset.content || "");
              } else {
                setContent("");
              }
            } catch (e) {
              console.error("加载预设失败:", e);
              setContent("");
            }
          } else {
            setContent("");
          }

          this.graph?.setDirtyCanvas(true, true);
        },
      });

      // 新增按钮
      const btnAdd = createButton("新增", async () => {
        const title = prompt("请输入预设标题:");
        if (!title) return;
        
        const content = getContent();
        const presets = await this.presetManager.getPresets();
        const titles = presets.map(p => p.title);
        
        // 处理重名
        const existingPreset = presets.find(p => p.title === title);
        if (existingPreset) {
          const overwrite = confirm(
            `标题 "${title}" 已存在。\n选择"确定"将覆盖原预设；选择"取消"将以 "${title} (2)" 的形式新建。`
          );
          if (overwrite) {
            if (await this.presetManager.updatePreset(existingPreset.id, title, content)) {
              alert(`预设 "${title}" 已覆盖保存`);
              this.selectedPresetId = existingPreset.id;
              await refreshPresetList();
            } else {
              alert("保存失败");
            }
            return;
          } else {
            const uniqueTitle = generateUniqueTitle(title, titles);
            const id = await this.presetManager.addPreset(uniqueTitle, content);
            if (id) {
              alert(`预设 "${uniqueTitle}" 已创建`);
              this.selectedPresetId = id;
              await refreshPresetList();
            } else {
              alert("创建失败");
            }
            return;
          }
        }
        
        // 正常创建
        const id = await this.presetManager.addPreset(title, content);
        if (id) {
          alert(`预设 "${title}" 已创建`);
          this.selectedPresetId = id;
          await refreshPresetList();
        } else {
          alert("创建失败");
        }
      });

      // 保存按钮
      const btnSave = createButton("保存", async () => {
        if (!this.selectedPresetId) {
          alert("请先选择一个预设");
          return;
        }
        
        const presets = await this.presetManager.getPresets();
        const preset = presets.find(p => p.id === this.selectedPresetId);
        if (!preset) {
          alert("预设不存在");
          return;
        }
        
        if (!confirm(`确认保存到预设 "${preset.title}" 吗？`)) return;
        
        const content = getContent();
        if (await this.presetManager.updatePreset(this.selectedPresetId, preset.title, content)) {
          alert(`预设 "${preset.title}" 已保存`);
        } else {
          alert("保存失败");
        }
      });

      // 删除按钮
      const btnDelete = createButton("删除", async () => {
        if (!this.selectedPresetId) {
          alert("请先选择一个预设");
          return;
        }
        
        const presets = await this.presetManager.getPresets();
        const preset = presets.find(p => p.id === this.selectedPresetId);
        if (!preset) {
          alert("预设不存在");
          return;
        }
        
        if (!confirm(`确认删除预设 "${preset.title}" 吗？\n此操作不可撤销。`)) return;
        
        if (await this.presetManager.deletePreset(this.selectedPresetId)) {
          alert(`预设 "${preset.title}" 已删除`);
          this.selectedPresetId = "";
          setContent("");
          await refreshPresetList();
        } else {
          alert("删除失败");
        }
      });

      // 导出按钮
      const btnExport = createButton("导出", async () => {
        if (await this.presetManager.exportPresets()) {
          alert("预设已导出到下载文件夹");
        } else {
          alert("导出失败");
        }
      });

      // 导入按钮
      const btnImport = createButton("导入", () => {
        const input = document.createElement('input');
        input.type = 'file';
        input.accept = '.json';
        input.onchange = async (e) => {
          const file = e.target.files[0];
          if (!file) return;
          
          try {
            const content = await file.text();
            const mergeMode = confirm("是否与现有预设合并？\n点击确定合并，点击取消替换所有预设");
            
            const result = await this.presetManager.importPresets(content, mergeMode);
            if (result.success) {
              alert(`导入成功！导入了 ${result.imported_count} 个预设`);
              await refreshPresetList();
            } else {
              alert(`导入失败：${result.error || '未知错误'}`);
            }
          } catch (e) {
            alert(`文件读取失败：${e.message}`);
          }
        };
        input.click();
      });

      // 刷新预设列表
      const refreshPresetList = async () => {
        const presets = await this.presetManager.getPresets();
        presetSelect.innerHTML = "";
        
        // 添加默认选项
        presetSelect.appendChild(
          $el("option", { 
            value: "", 
            textContent: presets.length > 0 ? "请选择预设..." : "暂无预设，请先新增",
            selected: !this.selectedPresetId 
          })
        );
        
        // 添加预设选项
        presets.forEach(preset => {
          presetSelect.appendChild(
            $el("option", {
              value: preset.id,
              textContent: preset.title,
              selected: preset.id === this.selectedPresetId
            })
          );
        });
      };

      // 容器
      const container = $el(
        "div",
        {
          style: {
            display: "flex",
            flexDirection: "column",
            gap: "8px",
            padding: "8px",
          },
        },
        [
          $el("div", { textContent: "预设列表", style: { fontWeight: "bold", marginBottom: "4px" } }),
          presetSelect,
          $el(
            "div",
            {
              style: {
                display: "flex",
                gap: "8px",
                justifyContent: "center",
                marginTop: "8px",
              },
            },
            [btnAdd, btnSave, btnDelete, btnExport, btnImport]
          ),
        ]
      );

      // 挂载 DOM 小部件
      const uiWidget = this.addDOMWidget("button", "preset-ui", container);
      uiWidget.getValue = () => {
        return this.selectedPresetId || "";
      };

      // 设置小部件尺寸
      uiWidget.computeSize = function(width) {
        return [width, 150];
      };
      
      // 确保容器样式正确
      if (container && container.style) {
        container.style.position = "relative";
        container.style.width = "100%";
        container.style.boxSizing = "border-box";
      }

      // 初始化加载预设列表
      (async () => {
        await refreshPresetList();
      })();

      // 节点尺寸
      this.setSize([400, 300]);

      return r;
    };
  },
});