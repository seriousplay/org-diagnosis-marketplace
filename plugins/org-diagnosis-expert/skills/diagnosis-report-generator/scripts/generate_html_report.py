#!/usr/bin/env python3
"""
组织诊断报告 HTML 生成器（通用版，支持所有框架）

从 JSON 格式的诊断数据生成交互式 HTML 报告。
包含雷达图、评分卡、可折叠证据链。

用法:
    python3 generate_html_report.py <input.json> <output.html>
"""

import json
import sys
import os
from datetime import datetime


def get_score_color(score):
    if score <= 2:
        return ("#E24B4A", "#FCEBEB", "#791F1F")
    elif score <= 3:
        return ("#BA7517", "#FAEEDA", "#412402")
    else:
        return ("#3B6D11", "#EAF3DE", "#173404")


def get_score_label(score):
    labels = {1: "危险", 2: "较弱", 3: "一般", 4: "良好", 5: "优秀"}
    return labels.get(score, "一般")


def generate_html(data):
    framework = data.get("framework", "组织诊断")
    title = data.get("title", "组织诊断报告")
    subtitle = data.get("subtitle", "")
    date = data.get("date", datetime.now().strftime("%Y-%m-%d"))
    org = data.get("organization", "")
    overview = data.get("overview", "")
    scores = data.get("scores", {})
    dimensions = data.get("dimensions", [])
    summary = data.get("summary", "")

    # Framework-specific fields
    alignment = data.get("alignment_analysis", "")
    causal_chain = data.get("causal_chain", "")
    congruence_matrix = data.get("congruence_matrix", [])
    force_field = data.get("force_field", {})
    adkar_scores = data.get("adkar_scores", {})
    loop_analysis = data.get("loop_analysis", {})
    cross_analysis = data.get("cross_analysis", data.get("cross_analysis", ""))

    # Radar chart data
    radar_labels = list(scores.keys()) if scores else []
    radar_values = list(scores.values()) if scores else []

    # Build dimensions HTML
    dims_html = ""
    for i, dim in enumerate(dimensions):
        name = dim.get("name", "")
        score = dim.get("score", 3)
        findings = dim.get("findings", "")
        evidence = dim.get("evidence", [])
        recs = dim.get("recommendations", [])
        level = dim.get("level", get_score_label(score))
        color, bg, text_color = get_score_color(score)

        evidence_html = ""
        if evidence:
            evidence_items = "".join(
                f'<li>{ev}</li>' for ev in evidence
            )
            evidence_html = f'''
            <div class="evidence-section">
                <button class="evidence-toggle" onclick="toggleEvidence({i})">
                    <span class="toggle-icon">+</span> 证据链 ({len(evidence)} 条)
                </button>
                <ul class="evidence-list" id="evidence-{i}" style="display:none;">
                    {evidence_items}
                </ul>
            </div>'''

        recs_html = ""
        if recs:
            rec_items = ""
            for rec in recs:
                priority = rec.get("priority", "")
                action = rec.get("action", "")
                priority_color = {"紧急干预": "#E24B4A", "短期改善": "#BA7517",
                                  "中期建设": "#378ADD", "长期优化": "#3B6D11"}.get(priority, "#5F5E5A")
                rec_items += f'''
                <div class="rec-item">
                    <span class="rec-priority" style="background:{priority_color}20;color:{priority_color};">{priority}</span>
                    <span class="rec-action">{action}</span>
                </div>'''
            recs_html = f'<div class="recommendations">{rec_items}</div>'

        dims_html += f'''
        <div class="dim-card" style="border-left:4px solid {color};">
            <div class="dim-header">
                <h3 class="dim-name">{name}</h3>
                <div class="dim-score" style="background:{bg};color:{text_color};">
                    <span class="score-value">{score}</span><span class="score-max">/5</span>
                    <span class="score-label">{level}</span>
                </div>
            </div>
            <div class="dim-findings">{findings}</div>
            {evidence_html}
            {recs_html}
        </div>'''

    # Build framework-specific analysis
    framework_analysis_html = ""
    if alignment:
        framework_analysis_html += f'<h2 class="section-title">对齐分析</h2><p class="analysis-text">{alignment}</p>'
    if causal_chain:
        framework_analysis_html += f'<h2 class="section-title">因果链分析</h2><p class="analysis-text">{causal_chain}</p>'
    if cross_analysis:
        framework_analysis_html += f'<h2 class="section-title">跨维度关联分析</h2><p class="analysis-text">{cross_analysis}</p>'
    if congruence_matrix:
        matrix_rows = ""
        for item in congruence_matrix:
            pair = item.get("pair", "")
            score = item.get("score", 3)
            analysis = item.get("analysis", "")
            color, bg, tc = get_score_color(score)
            matrix_rows += f'''
            <div class="matrix-row" style="border-left:3px solid {color};">
                <div class="matrix-pair">{pair}</div>
                <div class="matrix-score" style="color:{tc};">{score}/5</div>
                <div class="matrix-analysis">{analysis}</div>
            </div>'''
        framework_analysis_html += f'<h2 class="section-title">一致性矩阵</h2><div class="matrix-container">{matrix_rows}</div>'
    if force_field and isinstance(force_field, dict):
        driving = force_field.get("driving_forces", [])
        restraining = force_field.get("restraining_forces", [])
        balance = force_field.get("balance", "")
        strategy = force_field.get("strategy", "")
        driving_html = "".join(
            f'<div class="force-item driving"><span class="force-strength" style="width:{f.get("strength",3)*20}%"></span><span class="force-label">{f.get("factor","")}</span></div>'
            for f in driving if isinstance(f, dict)
        )
        restraining_html = "".join(
            f'<div class="force-item restraining"><span class="force-strength" style="width:{f.get("strength",3)*20}%"></span><span class="force-label">{f.get("factor","")}</span></div>'
            for f in restraining if isinstance(f, dict)
        )
        framework_analysis_html += f'''
        <h2 class="section-title">力场分析</h2>
        <div class="force-field-container">
            <div class="force-column driving-column">
                <h4>驱动力</h4>
                {driving_html}
            </div>
            <div class="force-column restraining-column">
                <h4>阻力</h4>
                {restraining_html}
            </div>
        </div>
        <p class="analysis-text"><strong>平衡状态:</strong> {balance}</p>
        <p class="analysis-text"><strong>策略建议:</strong> {strategy}</p>'''
    if adkar_scores:
        adkar_items = ""
        for key, val in adkar_scores.items():
            label_map = {"awareness": "认知(A)", "desire": "渴望(D)", "knowledge": "知识(K)",
                         "ability": "能力(A)", "reinforcement": "巩固(R)"}
            label = label_map.get(key, key)
            color, bg, tc = get_score_color(val)
            adkar_items += f'<div class="adkar-item" style="background:{bg};color:{tc};border-bottom:3px solid {color};"><span class="adkar-label">{label}</span><span class="adkar-score">{val}/5</span></div>'
        framework_analysis_html += f'<h2 class="section-title">ADKAR 准备度</h2><div class="adkar-container">{adkar_items}</div>'
    if loop_analysis and isinstance(loop_analysis, dict):
        la_desc = loop_analysis.get("description", "")
        breakpoints = loop_analysis.get("breakpoints", [])
        evolution_path = loop_analysis.get("evolution_path", "")
        la_html = ""
        if la_desc:
            la_html += f'<p class="analysis-text">{la_desc}</p>'
        if breakpoints:
            severity_colors = {"致命": "#E24B4A", "严重": "#BA7517", "中等": "#B8951E", "轻微": "#3B6D11"}
            bp_items = ""
            for bp in breakpoints:
                sev = bp.get("severity", "中等")
                sev_color = severity_colors.get(sev, "#5F5E5A")
                from_r = bp.get("from", "")
                to_r = bp.get("to", "")
                symptom = bp.get("symptom", "")
                root_cause = bp.get("root_cause", "")
                bp_items += f'''
                <div class="breakpoint-card" style="border-left:4px solid {sev_color};">
                    <div class="bp-header">
                        <span class="bp-flow">{from_r} &rarr; {to_r}</span>
                        <span class="bp-severity" style="background:{sev_color}20;color:{sev_color};">{sev}</span>
                    </div>
                    <div class="bp-symptom"><strong>症状:</strong> {symptom}</div>
                    <div class="bp-rootcause"><strong>根因:</strong> {root_cause}</div>
                </div>'''
            la_html += f'<div class="breakpoints-container">{bp_items}</div>'
        if evolution_path:
            la_html += f'<div class="evolution-path"><strong>最小进化路径:</strong> {evolution_path}</div>'
        framework_analysis_html += f'<h2 class="section-title">闭环对齐分析</h2>{la_html}'

    # Build score overview cards
    score_cards_html = ""
    for dim_name, score_val in scores.items():
        color, bg, tc = get_score_color(score_val)
        score_cards_html += f'''
        <div class="score-card" style="background:{bg};border-top:3px solid {color};">
            <div class="score-card-label">{dim_name}</div>
            <div class="score-card-value" style="color:{tc};">{score_val}<span class="score-card-max">/5</span></div>
            <div class="score-card-level" style="color:{tc};">{get_score_label(score_val)}</div>
        </div>'''

    avg_score = sum(scores.values()) / len(scores) if scores else 0
    avg_color, _, avg_tc = get_score_color(avg_score)

    # Radar chart canvas
    radar_html = ""
    if radar_labels:
        radar_html = f'''
        <div class="radar-container">
            <canvas id="radarChart" width="400" height="400"></canvas>
        </div>'''

    # Radar data script
    radar_script = ""
    if radar_labels:
        labels_js = json.dumps(radar_labels, ensure_ascii=False)
        values_js = json.dumps(radar_values)
        radar_script = f'''
        <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
        <script>
        const ctx = document.getElementById('radarChart');
        if (ctx) {{
            new Chart(ctx, {{
                type: 'radar',
                data: {{
                    labels: {labels_js},
                    datasets: [{{
                        label: '评分',
                        data: {values_js},
                        backgroundColor: 'rgba(63, 138, 221, 0.15)',
                        borderColor: 'rgba(24, 95, 165, 0.8)',
                        borderWidth: 2,
                        pointBackgroundColor: 'rgba(24, 95, 165, 1)',
                        pointRadius: 4,
                    }}]
                }},
                options: {{
                    responsive: true,
                    scales: {{
                        r: {{
                            beginAtZero: true,
                            max: 5,
                            min: 0,
                            ticks: {{ stepSize: 1, font: {{ size: 10 }} }},
                            pointLabels: {{ font: {{ size: 12 }} }},
                        }}
                    }},
                    plugins: {{
                        legend: {{ display: false }},
                    }}
                }}
            }});
        }}
        </script>'''

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} - {org}</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif; background: #f5f5f3; color: #2c2c2a; line-height: 1.6; }}
.container {{ max-width: 900px; margin: 0 auto; padding: 20px; }}

.cover {{ text-align: center; padding: 50px 30px; background: linear-gradient(135deg, #185FA5 0%, #378ADD 100%); color: white; border-radius: 16px; margin-bottom: 30px; }}
.cover h1 {{ font-size: 28px; font-weight: 600; margin-bottom: 12px; }}
.cover .subtitle {{ font-size: 16px; opacity: 0.85; margin-bottom: 24px; }}
.cover .meta {{ font-size: 14px; opacity: 0.8; }}
.cover .meta span {{ margin: 0 12px; }}
.cover .divider {{ width: 60px; height: 2px; background: rgba(255,255,255,0.4); margin: 20px auto; }}

.section {{ background: white; border-radius: 12px; padding: 30px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }}
.section-title {{ font-size: 18px; font-weight: 600; color: #2c2c2a; margin-bottom: 16px; padding-bottom: 10px; border-bottom: 2px solid #f0f0ee; }}
.analysis-text {{ font-size: 14px; color: #444441; line-height: 1.8; margin-bottom: 12px; }}

.score-overview {{ display: flex; flex-wrap: wrap; gap: 12px; margin-bottom: 20px; }}
.score-card {{ flex: 1; min-width: 120px; padding: 16px; border-radius: 8px; text-align: center; }}
.score-card-label {{ font-size: 13px; color: #5f5e5a; margin-bottom: 6px; }}
.score-card-value {{ font-size: 28px; font-weight: 600; }}
.score-card-max {{ font-size: 14px; opacity: 0.5; }}
.score-card-level {{ font-size: 12px; margin-top: 4px; }}

.avg-score {{ text-align: center; margin: 16px 0; font-size: 16px; color: {avg_tc}; font-weight: 600; }}

.radar-container {{ display: flex; justify-content: center; margin: 20px 0; }}
.radar-container canvas {{ max-width: 400px; }}

.dim-card {{ background: #fafaf8; border-radius: 8px; padding: 20px; margin-bottom: 16px; }}
.dim-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }}
.dim-name {{ font-size: 16px; font-weight: 600; color: #2c2c2a; }}
.dim-score {{ padding: 6px 16px; border-radius: 6px; font-weight: 600; display: flex; align-items: center; gap: 4px; }}
.score-value {{ font-size: 20px; }}
.score-max {{ font-size: 12px; opacity: 0.6; }}
.score-label {{ font-size: 12px; margin-left: 8px; }}
.dim-findings {{ font-size: 14px; color: #444441; line-height: 1.8; margin-bottom: 12px; }}

.evidence-section {{ margin: 12px 0; }}
.evidence-toggle {{ background: none; border: 1px solid #d3d1c7; border-radius: 6px; padding: 6px 14px; font-size: 13px; color: #5f5e5a; cursor: pointer; transition: background 0.2s; }}
.evidence-toggle:hover {{ background: #f1efe8; }}
.toggle-icon {{ font-weight: 600; margin-right: 4px; }}
.evidence-list {{ margin-top: 10px; padding-left: 24px; font-size: 13px; color: #5f5e5a; line-height: 1.8; list-style-type: none; }}
.evidence-list li {{ padding: 4px 0; border-left: 3px solid #d3d1c7; padding-left: 12px; margin-bottom: 6px; }}

.recommendations {{ margin-top: 12px; }}
.rec-item {{ display: flex; align-items: flex-start; gap: 10px; margin-bottom: 8px; font-size: 13px; }}
.rec-priority {{ padding: 2px 8px; border-radius: 4px; font-size: 11px; font-weight: 600; white-space: nowrap; flex-shrink: 0; }}
.rec-action {{ color: #444441; }}

.matrix-container {{ display: flex; flex-direction: column; gap: 10px; }}
.matrix-row {{ display: flex; align-items: center; gap: 12px; padding: 12px; background: #fafaf8; border-radius: 6px; }}
.matrix-pair {{ font-weight: 600; min-width: 180px; font-size: 14px; }}
.matrix-score {{ font-weight: 600; min-width: 50px; font-size: 14px; }}
.matrix-analysis {{ font-size: 13px; color: #5f5e5a; flex: 1; }}

.force-field-container {{ display: flex; gap: 20px; margin: 16px 0; }}
.force-column {{ flex: 1; }}
.force-column h4 {{ font-size: 14px; margin-bottom: 10px; color: #444441; }}
.driving-column h4 {{ color: #3B6D11; }}
.restraining-column h4 {{ color: #E24B4A; }}
.force-item {{ display: flex; align-items: center; gap: 8px; margin-bottom: 8px; font-size: 13px; }}
.force-strength {{ height: 4px; background: currentColor; border-radius: 2px; opacity: 0.5; min-width: 20px; }}
.driving .force-strength {{ background: #3B6D11; opacity: 0.7; }}
.restraining .force-strength {{ background: #E24B4A; opacity: 0.7; }}
.force-label {{ color: #444441; }}

.adkar-container {{ display: flex; gap: 10px; margin: 16px 0; }}
.adkar-item {{ flex: 1; padding: 16px; border-radius: 8px; text-align: center; }}
.adkar-label {{ display: block; font-size: 13px; font-weight: 600; }}
.adkar-score {{ display: block; font-size: 22px; font-weight: 600; margin-top: 6px; }}

.breakpoints-container {{ display: flex; flex-direction: column; gap: 12px; margin: 16px 0; }}
.breakpoint-card {{ background: #fafaf8; border-radius: 8px; padding: 14px 16px; }}
.bp-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }}
.bp-flow {{ font-size: 15px; font-weight: 600; color: #2D2C2A; }}
.bp-severity {{ font-size: 12px; font-weight: 600; padding: 3px 10px; border-radius: 12px; }}
.bp-symptom {{ font-size: 13px; color: #5F5E5A; margin-bottom: 4px; }}
.bp-rootcause {{ font-size: 13px; color: #5F5E5A; }}
.evolution-path {{ background: #fafaf8; border-radius: 8px; padding: 14px 16px; margin-top: 12px; font-size: 14px; color: #2D2C2A; }}

.disclaimer {{ text-align: center; font-size: 12px; color: #888780; padding: 20px; border-top: 1px solid #e0e0de; margin-top: 20px; }}

@media (max-width: 600px) {{
    .score-overview {{ flex-direction: column; }}
    .force-field-container {{ flex-direction: column; }}
    .adkar-container {{ flex-direction: column; }}
}}
</style>
</head>
<body>
<div class="container">
    <div class="cover">
        <h1>{title}</h1>
        <div class="subtitle">{subtitle}</div>
        <div class="divider"></div>
        <div class="meta">
            <span>{org}</span>
            <span>{date}</span>
            <span>{framework}</span>
        </div>
    </div>

    <div class="section">
        <h2 class="section-title">诊断概述</h2>
        <p class="analysis-text">{overview}</p>
    </div>

    <div class="section">
        <h2 class="section-title">评分总览</h2>
        <div class="score-overview">{score_cards_html}</div>
        <div class="avg-score">整体健康度均分: {avg_score:.1f}/5</div>
        {radar_html}
    </div>

    {f'<div class="section">{framework_analysis_html}</div>' if framework_analysis_html else ''}

    <div class="section">
        <h2 class="section-title">各维度详细分析</h2>
        {dims_html}
    </div>

    <div class="section">
        <h2 class="section-title">总结与优先行动建议</h2>
        <p class="analysis-text">{summary}</p>
    </div>

    <div class="disclaimer">
        本报告基于 {framework} 框架由 AI 辅助生成，诊断结果仅供参考，不构成专业管理咨询意见。<br>
        生成日期: {date} | 机密文件，请妥善保管
    </div>
</div>

<script>
function toggleEvidence(index) {{
    const list = document.getElementById('evidence-' + index);
    const toggle = list.previousElementSibling;
    const icon = toggle.querySelector('.toggle-icon');
    if (list.style.display === 'none') {{
        list.style.display = 'block';
        icon.textContent = '-';
    }} else {{
        list.style.display = 'none';
        icon.textContent = '+';
    }}
}}
</script>
{radar_script}
</body>
</html>'''

    return html


def main():
    if len(sys.argv) < 3:
        print("用法: python3 generate_html_report.py <input.json> <output.html>")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    html = generate_html(data)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"HTML 报告已生成: {output_path}")


if __name__ == "__main__":
    main()
