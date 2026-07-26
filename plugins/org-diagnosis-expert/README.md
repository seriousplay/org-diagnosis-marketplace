# Org Diagnosis Expert / 组织诊断官

整合 6 大组织诊断框架，通过对话式意图识别自动匹配诊断工具，生成可解释的深度组织诊断报告。

## 类型

Agent 型（单个 AI 专家）

## 功能

- 对话式意图识别：通过自然对话理解组织背景和痛点，基于决策矩阵自动推荐最适合的诊断框架
- 6 大框架支持：麦肯锡 7S、Burke-Litwin 因果模型、Nadler-Tushman 一致性模型、ONA 组织网络分析、Bridgespan 组织有效性、变革管理模型整合
- 多模态数据采集：交互问答 + 文档导入 + 结构化数据
- 深度报告生成：HTML 交互式报告（雷达图、评分卡、可折叠证据链）+ PDF 归档报告
- 跨框架综合分析：多框架诊断时自动生成跨框架共性问题识别和优先行动方案

## 架构

渐进式批露三层架构：
1. **路由器层**（org-diagnosis-router）：始终加载，负责意图识别和框架匹配
2. **框架诊断层**（6 个框架技能）：按需加载，执行具体诊断
3. **报告生成层**（report-generator + cross-synthesis）：需要时加载，生成报告

## 使用示例

- 帮我做一个组织诊断
- 我们组织效率低下，问题出在哪里？
- 评估我们团队的变革准备度

## 技能清单

| 技能 | 说明 |
|------|------|
| org-diagnosis-router | 主入口路由器，意图识别与框架匹配 |
| diagnosis-mckinsey-7s | 麦肯锡 7S 模型诊断 |
| diagnosis-burke-litwin | Burke-Litwin 因果模型诊断 |
| diagnosis-nadler-tushman | Nadler-Tushman 一致性模型诊断 |
| diagnosis-ona | 组织网络分析诊断 |
| diagnosis-org-effectiveness | Bridgespan 组织有效性诊断 |
| diagnosis-change-mgmt | 变革管理模型诊断 |
| diagnosis-report-generator | HTML + PDF 报告生成器 |
| diagnosis-cross-synthesis | 跨框架综合分析 |

## 依赖

- Python 3.13+（报告生成）
- fpdf2（PDF 报告生成）
- Chart.js 4.x（HTML 报告雷达图，CDN 加载）

## 头像

头像在 `avatars/` 目录下。如需替换为自定义头像，要求：
- 格式：PNG（推荐）或 JPG
- 尺寸：512×512 px
- 大小：单张不超过 500KB
