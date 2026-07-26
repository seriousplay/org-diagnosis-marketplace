# 组织诊断专家市场 (Org Diagnosis Marketplace)

智能组织诊断专家 — 基于 6 大经典框架，自动匹配诊断工具，生成深度可解释报告。

## 专家能力

| 框架 | 适用场景 |
|------|----------|
| 麦肯锡 7S 模型 | 全面组织健康度诊断 |
| Burke-Litwin 因果模型 | 变革型 vs 交易型因素根因分析 |
| Nadler-Tushman 一致性模型 | 要素错位与对齐诊断 |
| 组织网络分析 (ONA) | 非正式协作网络与信息流瓶颈 |
| Bridgespan 组织有效性 | 决策权/结构/人员/流程/文化五维评估 |
| 变革管理（9 种模型整合）| 变革前/中/后准备度与阻力诊断 |

**架构特点**：渐进式批露 — 路由器自动匹配框架，按需加载诊断技能，支持交互问答 + 文档导入 + 结构化数据三种采集方式，输出 HTML 交互报告 + PDF 归档报告。

## 安装方式

### 方式一：交互式安装（推荐）

```bash
# 1. 添加市场
/plugin marketplace add <your-github-username>/org-diagnosis-marketplace

# 2. 安装专家
/plugin install org-diagnosis-expert@org-diagnosis-marketplace
```

### 方式二：项目配置自动安装

在项目的 `.codebuddy/settings.json` 中添加：

```json
{
  "extraKnownMarketplaces": {
    "org-diagnosis": {
      "source": {
        "source": "github",
        "repo": "<your-github-username>/org-diagnosis-marketplace"
      }
    }
  },
  "enabledPlugins": {
    "org-diagnosis-expert@org-diagnosis": true
  }
}
```

团队成员启动 WorkBuddy 时会自动安装。

### 方式三：命令行安装

```bash
# 添加市场
codebuddy plugin marketplace add https://github.com/<your-github-username>/org-diagnosis-marketplace

# 安装专家
codebuddy plugin install org-diagnosis-expert@org-diagnosis-marketplace
```

## 使用方式

安装后，在 WorkBuddy 左侧「专家」中找到「组织诊断官」，点击进入对话即可。试试说：

- "帮我做一个组织诊断"
- "我们公司效率低下，帮我诊断一下问题在哪"
- "评估一下我们团队对即将到来的组织变革的准备度"

## 技术依赖

- **PDF 报告生成**：需要 Python 3.10+ 和 fpdf2 库
- **HTML 报告**：纯 HTML + Chart.js CDN，无需额外依赖

## 许可证

MIT
