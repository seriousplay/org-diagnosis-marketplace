#!/usr/bin/env python3
"""
组织诊断报告 PDF 生成器（通用版，支持所有框架）

从 JSON 格式的诊断数据生成格式化的 PDF 文件。
使用 fpdf2 库，支持中文排版。

用法:
    python3 generate_pdf_report.py <input.json> <output.pdf>
"""

import json
import sys
import os


def get_chinese_font_path():
    candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def get_score_color(score):
    if score <= 2:
        return (220, 60, 60)
    elif score <= 3:
        return (200, 150, 30)
    else:
        return (60, 180, 75)


def get_score_label(score):
    labels = {1: "危险", 2: "较弱", 3: "一般", 4: "良好", 5: "优秀"}
    return labels.get(score, "一般")


def generate_pdf(input_path, output_path):
    try:
        from fpdf import FPDF
    except ImportError:
        print("请先安装 fpdf2: pip install fpdf2")
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    framework = data.get("framework", "组织诊断")
    title = data.get("title", "组织诊断报告")
    subtitle = data.get("subtitle", "")
    date = data.get("date", "")
    org = data.get("organization", "")
    overview = data.get("overview", "")
    scores = data.get("scores", {})
    dimensions = data.get("dimensions", [])
    summary = data.get("summary", "")

    font_path = get_chinese_font_path()

    class PDF(FPDF):
        def __init__(self):
            super().__init__("P", "mm", "A4")
            if font_path:
                self.add_font("CJK", "", font_path)
                self.add_font("CJK", "B", font_path)
                self.font_name = "CJK"
            else:
                self.font_name = "Helvetica"
            self.set_auto_page_break(True, 20)

        def header(self):
            if self.page_no() == 1:
                return
            self.set_font(self.font_name, "", 8)
            self.set_text_color(150, 150, 150)
            self.cell(0, 8, org, align="L")
            self.cell(0, 8, title, align="R")
            self.ln(12)
            self.set_draw_color(200, 200, 200)
            self.line(10, self.get_y(), 200, self.get_y())
            self.ln(6)

        def footer(self):
            self.set_y(-15)
            self.set_font(self.font_name, "", 8)
            self.set_text_color(150, 150, 150)
            self.cell(0, 10, str(self.page_no()), align="C")

        def section_title(self, title, level=1):
            self.ln(4)
            if level == 1:
                self.set_font(self.font_name, "B", 16)
                self.set_text_color(25, 60, 120)
            elif level == 2:
                self.set_font(self.font_name, "B", 13)
                self.set_text_color(50, 90, 150)
            else:
                self.set_font(self.font_name, "B", 11)
                self.set_text_color(80, 120, 170)
            self.cell(0, 10, title)
            self.ln(12)
            self.set_text_color(0, 0, 0)

        def body_text(self, text):
            self.set_font(self.font_name, "", 10)
            self.set_text_color(50, 50, 50)
            self.multi_cell(0, 6, text)
            self.ln(2)

        def score_bar(self, label, score):
            self.set_font(self.font_name, "", 10)
            self.set_text_color(50, 50, 50)
            label_w = 50
            self.cell(label_w, 8, label)
            x = self.get_x()
            y = self.get_y()
            bar_w = 100
            bar_h = 5
            self.set_fill_color(230, 230, 230)
            self.rect(x, y + 2, bar_w, bar_h, "F")
            r, g, b = get_score_color(score)
            self.set_fill_color(r, g, b)
            fill_w = bar_w * score / 5
            self.rect(x, y + 2, fill_w, bar_h, "F")
            self.set_xy(x + bar_w + 3, y)
            self.set_font(self.font_name, "B", 9)
            self.set_text_color(r, g, b)
            self.cell(25, 8, f"{score}/5 {get_score_label(score)}")
            self.set_text_color(50, 50, 50)
            self.ln(10)

    pdf = PDF()

    # === Cover ===
    pdf.add_page()
    pdf.ln(60)
    pdf.set_font(pdf.font_name, "B", 28)
    pdf.set_text_color(25, 60, 120)
    pdf.cell(0, 15, title, align="C")
    pdf.ln(20)
    pdf.set_font(pdf.font_name, "", 14)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 10, subtitle, align="C")
    pdf.ln(30)
    pdf.set_draw_color(25, 60, 120)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(15)
    pdf.set_font(pdf.font_name, "", 12)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 8, f"诊断对象: {org}", align="C")
    pdf.ln(8)
    pdf.cell(0, 8, f"诊断日期: {date}", align="C")
    pdf.ln(8)
    pdf.cell(0, 8, f"诊断框架: {framework}", align="C")

    # === Overview ===
    pdf.add_page()
    pdf.section_title("一、诊断概述")
    pdf.body_text(overview)

    # === Score Overview ===
    pdf.section_title("二、评分总览")
    for dim_name, score_val in scores.items():
        pdf.score_bar(dim_name, score_val)
    avg = sum(scores.values()) / len(scores) if scores else 0
    pdf.ln(4)
    pdf.set_font(pdf.font_name, "B", 10)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(0, 8, f"整体健康度均分: {avg:.1f}/5")
    pdf.ln(8)

    # === Framework-specific analysis ===
    page_num = 3
    framework_fields = [
        ("alignment_analysis", "三、对齐分析"),
        ("causal_chain", "三、因果链分析"),
        ("cross_analysis", "三、跨维度关联分析"),
    ]
    for field, section_title in framework_fields:
        content = data.get(field, "")
        if content:
            pdf.add_page()
            pdf.section_title(section_title)
            pdf.body_text(content)
            page_num += 1

    # Congruence matrix
    congruence = data.get("congruence_matrix", [])
    if congruence:
        pdf.add_page()
        pdf.section_title("三、一致性矩阵分析")
        for item in congruence:
            pair = item.get("pair", "")
            score = item.get("score", 3)
            analysis = item.get("analysis", "")
            pdf.section_title(pair, level=2)
            pdf.score_bar("一致性评分", score)
            pdf.body_text(analysis)
        page_num += 1

    # Force field
    force_field = data.get("force_field", {})
    if force_field and isinstance(force_field, dict) and (force_field.get("driving_forces") or force_field.get("restraining_forces")):
        pdf.add_page()
        pdf.section_title("三、力场分析")
        driving = force_field.get("driving_forces", [])
        if driving:
            pdf.set_font(pdf.font_name, "B", 11)
            pdf.set_text_color(60, 130, 30)
            pdf.cell(0, 8, "驱动力:")
            pdf.ln(8)
            for f in driving:
                if isinstance(f, dict):
                    pdf.set_font(pdf.font_name, "", 10)
                    pdf.set_text_color(50, 50, 50)
                    strength = f.get('strength', 3)
                    factor = f.get("factor", "")
                    pdf.multi_cell(0, 6, f"  [{strength}/5] {factor}")
                    pdf.ln(2)
            pdf.ln(4)
        restraining = force_field.get("restraining_forces", [])
        if restraining:
            pdf.set_font(pdf.font_name, "B", 11)
            pdf.set_text_color(180, 50, 50)
            pdf.cell(0, 8, "阻力:")
            pdf.ln(8)
            for f in restraining:
                if isinstance(f, dict):
                    pdf.set_font(pdf.font_name, "", 10)
                    pdf.set_text_color(50, 50, 50)
                    strength = f.get('strength', 3)
                    factor = f.get("factor", "")
                    pdf.multi_cell(0, 6, f"  [{strength}/5] {factor}")
                    pdf.ln(2)
            pdf.ln(4)
        balance = force_field.get("balance", "")
        strategy = force_field.get("strategy", "")
        if balance:
            pdf.set_font(pdf.font_name, "B", 10)
            pdf.set_text_color(50, 50, 50)
            pdf.cell(0, 8, f"平衡状态: {balance}")
            pdf.ln(8)
        if strategy:
            pdf.cell(0, 8, f"策略建议: {strategy}")
            pdf.ln(8)
        page_num += 1

    # ADKAR
    adkar = data.get("adkar_scores", {})
    if adkar:
        pdf.add_page()
        pdf.section_title("三、ADKAR 变革准备度")
        label_map = {"awareness": "认知(Awareness)", "desire": "渴望(Desire)",
                     "knowledge": "知识(Knowledge)", "ability": "能力(Ability)",
                     "reinforcement": "巩固(Reinforcement)"}
        for key, val in adkar.items():
            label = label_map.get(key, key)
            pdf.score_bar(label, val)
        page_num += 1

    # Loop analysis (5R framework)
    loop_analysis = data.get("loop_analysis", {})
    if loop_analysis and isinstance(loop_analysis, dict):
        pdf.add_page()
        pdf.section_title("三、闭环对齐分析")
        la_desc = loop_analysis.get("description", "")
        if la_desc:
            pdf.body_text(la_desc)
        breakpoints = loop_analysis.get("breakpoints", [])
        if breakpoints:
            pdf.ln(4)
            pdf.set_font(pdf.font_name, "B", 11)
            pdf.set_text_color(50, 50, 50)
            pdf.cell(0, 8, "进化断点:")
            pdf.ln(8)
            severity_colors = {"致命": (180, 40, 40), "严重": (160, 90, 20), "中等": (150, 130, 20), "轻微": (50, 110, 20)}
            content_w = pdf.w - pdf.l_margin - pdf.r_margin
            for bp in breakpoints:
                sev = bp.get("severity", "中等")
                r, g, b = severity_colors.get(sev, (90, 90, 90))
                from_r = bp.get("from", "")
                to_r = bp.get("to", "")
                symptom = bp.get("symptom", "")
                root_cause = bp.get("root_cause", "")
                pdf.set_font(pdf.font_name, "B", 10)
                pdf.set_text_color(r, g, b)
                pdf.multi_cell(content_w, 6, f"[{sev}] {from_r} -> {to_r}")
                pdf.set_font(pdf.font_name, "", 10)
                pdf.set_text_color(80, 80, 80)
                pdf.multi_cell(content_w, 5, f"  症状: {symptom}")
                pdf.multi_cell(content_w, 5, f"  根因: {root_cause}")
                pdf.ln(3)
        evolution_path = loop_analysis.get("evolution_path", "")
        if evolution_path:
            pdf.ln(2)
            pdf.set_font(pdf.font_name, "B", 10)
            pdf.set_text_color(50, 50, 50)
            pdf.multi_cell(content_w, 6, f"最小进化路径: {evolution_path}")
        page_num += 1

    # === Dimensions Detail ===
    pdf.add_page()
    pdf.section_title(f"{'三' if page_num == 3 else '四' if page_num == 4 else '五' if page_num == 5 else '六'}、各维度详细分析")
    for dim in dimensions:
        if pdf.get_y() > 230:
            pdf.add_page()
        name = dim.get("name", "")
        score = dim.get("score", 3)
        pdf.section_title(name, level=2)
        pdf.score_bar("健康度评分", score)
        pdf.ln(2)

        findings = dim.get("findings", "")
        if findings:
            pdf.set_font(pdf.font_name, "B", 10)
            pdf.set_text_color(50, 50, 50)
            pdf.cell(0, 8, "诊断发现:")
            pdf.ln(8)
            pdf.body_text(findings)

        evidence = dim.get("evidence", [])
        if evidence:
            pdf.set_font(pdf.font_name, "B", 10)
            pdf.set_text_color(50, 50, 50)
            pdf.cell(0, 8, "证据链:")
            pdf.ln(8)
            pdf.set_font(pdf.font_name, "", 9)
            pdf.set_text_color(80, 80, 80)
            for i, ev in enumerate(evidence, 1):
                pdf.set_x(20)
                pdf.multi_cell(0, 5, f"  [{i}] {ev}")
                pdf.ln(2)

        recs = dim.get("recommendations", [])
        if recs:
            pdf.ln(2)
            pdf.set_font(pdf.font_name, "B", 10)
            pdf.set_text_color(50, 50, 50)
            pdf.cell(0, 8, "改进建议:")
            pdf.ln(8)
            for rec in recs:
                priority = rec.get("priority", "")
                action = rec.get("action", "")
                pdf.set_font(pdf.font_name, "B", 9)
                pdf.set_text_color(25, 60, 120)
                pdf.cell(35, 6, f"[{priority}]")
                pdf.set_font(pdf.font_name, "", 9)
                pdf.set_text_color(50, 50, 50)
                pdf.multi_cell(0, 6, action)
                pdf.ln(2)
        pdf.ln(4)

    # === Summary ===
    pdf.add_page()
    pdf.section_title("总结与优先行动建议")
    pdf.body_text(summary)

    # === Disclaimer ===
    pdf.ln(20)
    pdf.set_draw_color(200, 200, 200)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(8)
    pdf.set_font(pdf.font_name, "", 8)
    pdf.set_text_color(150, 150, 150)
    pdf.cell(0, 8, f"本报告基于 {framework} 框架由 AI 辅助生成，诊断结果仅供参考，不构成专业管理咨询意见。", align="C")
    pdf.ln(5)
    pdf.cell(0, 8, f"生成日期: {date}  |  机密文件，请妥善保管", align="C")

    pdf.output(output_path)
    print(f"PDF 报告已生成: {output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("用法: python3 generate_pdf_report.py <input.json> <output.pdf>")
        sys.exit(1)
    generate_pdf(sys.argv[1], sys.argv[2])
