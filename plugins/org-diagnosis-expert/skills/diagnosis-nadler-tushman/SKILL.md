---
name: diagnosis-nadler-tushman
description: Nadler-Tushman 一致性模型诊断技能。通过分析输入、转化过程和输出之间的一致性，识别组织四要素（工作/人/结构/文化）的错位问题。触发词: 一致性诊断, Nadler-Tushman, congruence model, 组织一致性, 要素错位。
agent_created: true
---

# Nadler-Tushman 一致性诊断

通过分析组织四要素的一致性，诊断绩效差距的根源。

## 框架概述

Nadler-Tushman 一致性模型（1977/1980）基于开放系统理论，将组织视为输入-转化-输出的系统：

**输入**：环境、资源、历史 → 决定了组织的起点和约束

**转化过程**（四个核心要素）：
- **Work（工作）**：任务设计、工作流程、技术要求
- **People（人）**：员工的知识、技能、需求、偏好
- **Structure（结构）**：组织架构、角色定义、决策机制
- **Culture（文化）**：价值观、规范、行为模式

**输出**：个人绩效、团队绩效、组织绩效

**核心诊断逻辑**：绩效差距来源于四个要素之间的**不一致**（incongruence）。一致性越高，绩效越好。

详细框架知识见 `references/nadler-tushman-framework.md`。

## 诊断工作流

### 第一步：输入分析

1. **环境**：组织面临的关键环境因素（市场/技术/监管/竞争）
2. **资源**：组织拥有或可获取的资源（资金/人才/技术/品牌）
3. **历史**：影响当前状态的关键历史事件和路径依赖

### 第二步：四要素分析

对每个要素，通过交互问答或数据导入收集信息：

**Work（工作）**
- 核心任务是什么？任务设计是否合理？
- 工作流程是否高效？技术要求是否匹配？
- 任务是否具有内在激励性？

**People（人）**
- 员工的知识、技能和能力如何？
- 员工的需求、期望和偏好是什么？
- 人才的多样性和互补性如何？

**Structure（结构）**
- 组织架构是否匹配任务需求？
- 角色定义和职责边界是否清晰？
- 决策机制和协调机制是否有效？

**Culture（文化）**
- 主导价值观和规范是什么？
- 文化是支持还是阻碍工作完成？
- 文化与战略方向是否一致？

### 第三步：一致性分析（核心）

检查四个要素两两之间的一致性（共 6 对）：

1. **Work ↔ People**：工作任务是否匹配员工的能力和需求？
2. **Work ↔ Structure**：组织架构是否支持工作流程？
3. **Work ↔ Culture**：文化是否促进高效完成工作？
4. **People ↔ Structure**：结构是否赋能员工发挥才能？
5. **People ↔ Culture**：文化是否吸引和留住合适的人才？
6. **Structure ↔ Culture**：正式结构与非正式文化是否协调？

对每对要素：
- 一致性评分（1-5）
- 识别不一致的具体表现
- 分析不一致对绩效的影响

### 第四步：输出分析

评估三个层级的输出：
- **个人绩效**：任务完成度、工作满意度、工作质量
- **团队绩效**：协作效率、团队产出、冲突水平
- **组织绩效**：战略目标达成、财务表现、市场地位

### 第五步：生成报告

```json
{
  "framework": "Nadler-Tushman Congruence",
  "title": "组织一致性诊断报告",
  "date": "YYYY-MM-DD",
  "organization": "组织名称",
  "inputs": { "environment": "...", "resources": "...", "history": "..." },
  "component_scores": { "work": 3, "people": 4, "structure": 2, "culture": 3 },
  "congruence_matrix": [
    { "pair": "Work ↔ People", "score": 4, "analysis": "..." },
    { "pair": "Work ↔ Structure", "score": 2, "analysis": "..." },
    { "pair": "Work ↔ Culture", "score": 3, "analysis": "..." },
    { "pair": "People ↔ Structure", "score": 2, "analysis": "..." },
    { "pair": "People ↔ Culture", "score": 4, "analysis": "..." },
    { "pair": "Structure ↔ Culture", "score": 3, "analysis": "..." }
  ],
  "outputs": { "individual": "...", "group": "...", "organizational": "..." },
  "key_incongruences": ["最严重的不一致1", "最严重的不一致2"],
  "dimensions": [/* 各要素详细分析 */],
  "summary": "总结与优先行动建议"
}
```

### 第六步：调用报告生成器

将 JSON 报告传递给 `diagnosis-report-generator` 技能。
