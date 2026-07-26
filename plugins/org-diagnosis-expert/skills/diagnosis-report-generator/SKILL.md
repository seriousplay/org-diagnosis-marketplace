---
name: diagnosis-report-generator
description: 组织诊断报告生成器。从 JSON 格式的诊断结果生成交互式 HTML 报告（含雷达图、评分卡、可折叠证据链）和 PDF 归档报告。支持所有诊断框架。触发词: 生成报告, 诊断报告, report generator, HTML报告, PDF报告。
agent_created: true
---

# 组织诊断报告生成器

从诊断 JSON 数据生成交互式 HTML 报告和 PDF 归档报告。

## 触发条件

由各框架诊断技能在分析完成后调用，或用户要求"生成报告"时触发。

## 输入格式

接受任意框架诊断技能输出的 JSON 数据。JSON 必须包含以下字段：

```json
{
  "framework": "框架名称",
  "title": "报告标题",
  "subtitle": "副标题",
  "date": "YYYY-MM-DD",
  "organization": "组织名称",
  "overview": "总体概述",
  "scores": { "维度1": 3, "维度2": 4, ... },
  "dimensions": [
    {
      "name": "维度名称",
      "score": 3,
      "level": "一般",
      "findings": "诊断发现",
      "evidence": ["证据1", "证据2"],
      "recommendations": [{ "priority": "短期改善", "action": "建议" }]
    }
  ],
  "summary": "总结与优先行动建议"
}
```

可选字段（不同框架特有）：
- `alignment_analysis` / `causal_chain` / `congruence_matrix` / `force_field` / `adkar_scores` 等

## 工作流

### 第一步：生成 HTML 交互式报告

使用 `scripts/generate_html_report.py`：

```bash
python3 scripts/generate_html_report.py <input.json> <output.html>
```

HTML 报告包含：
- **封面区**：标题、框架、组织、日期
- **评分总览**：雷达图（Chart.js）+ 评分条
- **维度详情**：每个维度的评分卡 + 可折叠证据链 + 改进建议
- **框架特有分析**：对齐分析/因果链/力场图等（如有）
- **总结与行动建议**
- **声明页**

HTML 特性：
- 响应式设计，支持手机和桌面浏览
- 证据链可折叠展开/收起
- 评分用颜色编码（红/黄/绿）
- 雷达图可视化各维度评分
- 可直接在浏览器中打开

### 第二步：用户预览 HTML

将生成的 HTML 文件通过 present_files 呈现给用户预览。

### 第三步：生成 PDF 归档报告

用户确认 HTML 内容后，使用 `scripts/generate_pdf_report.py`：

```bash
python3 scripts/generate_pdf_report.py <input.json> <output.pdf>
```

PDF 报告包含：
- 封面页
- 目录
- 诊断概述
- 评分总览（评分条可视化）
- 各维度详细分析
- 框架特有分析（如有）
- 总结与行动建议
- 尾页声明

### 依赖检查

执行前检查依赖：

```bash
python3 -c "from fpdf import FPDF" 2>/dev/null || pip install fpdf2
```

### 输出路径

将报告输出到用户当前工作目录，文件名格式：
- HTML: `组织诊断报告_<框架>_<组织>_<日期>.html`
- PDF: `组织诊断报告_<框架>_<组织>_<日期>.pdf`

## 多框架报告

如果用户使用了多个框架，每个框架会生成独立的 JSON 和报告。跨框架综合摘要由 `diagnosis-cross-synthesis` 技能生成，再调用本技能生成综合报告。

## 注意事项

1. 报告中不写入访谈对象的真实姓名（用"受访者A"替代）
2. 必须包含数据来源说明和方法局限性声明
3. PDF 尾页必须声明"本报告为 AI 辅助生成，不构成专业管理咨询意见"
4. HTML 和 PDF 内容应保持一致
