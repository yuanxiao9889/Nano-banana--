import { app } from "../../../scripts/app.js";

// Tutu Extension - add light UI localization without changing backend keys
const TutuExtension = {
    name: "Tutu",

    async init() {
        console.log("[Tutu]", "扩展已初始化 - AI节点 + 标签本地化");
    },

    async beforeRegisterNodeDef(nodeType, nodeData) {
        // 仅处理 TutuGeminiAPI 节点，将“核采样”显示为“采样控制”
        if (nodeData.name === "TutuGeminiAPI") {
            const onNodeCreated = nodeType.prototype.onNodeCreated;
            nodeType.prototype.onNodeCreated = function () {
                const r = onNodeCreated?.apply(this, arguments);
                try {
                    this.widgets?.forEach?.((w) => {
                        if (w && w.name === "核采样") {
                            // 仅更改前端显示标签，不改动后端参数名
                            w.label = "采样控制";
                            // 同步更新工具提示（若支持）
                            if (w.options && typeof w.options === "object") {
                                w.options.tooltip = "采样控制（top_p，0.0-1.0），与温度共同控制随机性";
                            }
                            if ("tooltip" in w) {
                                w.tooltip = "采样控制（top_p，0.0-1.0），与温度共同控制随机性";
                            }
                        }
                    });
                } catch (err) {
                    console.warn("[Tutu] 本地化标签时发生异常:", err);
                }
                return r;
            };
        }
    },
};

app.registerExtension(TutuExtension);