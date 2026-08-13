import os
import sys
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from copy import deepcopy

HSBC_RED = RGBColor(228, 0, 43)
HSBC_DARK = RGBColor(179, 0, 27)
BLACK = RGBColor(0, 0, 0)


def set_run_style(run, size=12, bold=False, color=BLACK):
    font = run.font
    font.size = Pt(size)
    font.bold = bold
    font.color.rgb = color


def add_heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    # style the first run of the heading
    if h.runs:
        run = h.runs[0]
        set_run_style(run, size=14 + (2 * (3 - level)), bold=True, color=HSBC_DARK)
    h.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    return h


def main(src_path, tgt_path):
    doc = Document()

    # Title
    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run = p.add_run("Identify Opportunities and Propose Dynamic Model Governance Approach Leveraging Medical Model")
    set_run_style(run, size=20, bold=True, color=HSBC_RED)

    # Subtitle / meta
    meta = doc.add_paragraph()
    meta.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    mrun = meta.add_run("Professional, HSBC-styled framework — Draft")
    set_run_style(mrun, size=10, bold=False, color=BLACK)

    doc.add_paragraph()

    # Executive summary
    add_heading(doc, "Executive Summary", level=2)
    p = doc.add_paragraph()
    r = p.add_run("This document identifies opportunities to improve model governance for medical models and proposes a dynamic, risk-based governance approach aligned to HSBC standards. It outlines roles, lifecycle, and faster time-to-market approaches.")
    set_run_style(r, size=11, color=BLACK)

    # Objectives
    add_heading(doc, "Objectives", level=2)
    p = doc.add_paragraph()
    r = p.add_run("- Establish a pragmatic governance model for medical models.\n- Ensure appropriate three-lines-of-defence oversight and risk acceptance.\n- Provide clear decision routes for different change types to accelerate deployment.")
    set_run_style(r, size=11, color=BLACK)

    # Scope
    add_heading(doc, "Scope", level=2)
    p = doc.add_paragraph()
    r = p.add_run("Applies to model changes, overlays, and amendments to medical models used for clinical decision support, risk scoring, or other medical analytics within the organisation.")
    set_run_style(r, size=11, color=BLACK)

    # Proposed Framework
    add_heading(doc, "Proposed Dynamic Model Governance Framework", level=2)
    p = doc.add_paragraph()
    r = p.add_run("A risk-based, lifecycle approach that classifies changes and routes reviews accordingly. The framework integrates front-line ownership, second-line model risk management (MRM) oversight, and third-line independent validation when required.")
    set_run_style(r, size=11, color=BLACK)

    add_heading(doc, "Change Classification", level=3)
    p = doc.add_paragraph()
    r = p.add_run("Classify model changes into: Amendment/Overlay (minor), Material change (significant but fast-trackable), and Fundamental redevelopment (major). The classification drives the review route and required approvals.")
    set_run_style(r, size=11, color=BLACK)

    # Roles
    add_heading(doc, "Roles & Responsibilities", level=2)
    p = doc.add_paragraph()
    r = p.add_run("- Front Line Owners (FLO): Propose changes, document risk impact, and obtain local acceptance.\n- First Line Controls (FC) Risk Stewards: Review and accept FC risk where relevant.\n- Model Risk Management (MRM): Provide oversight, review material changes, and coordinate IMR where required.\n- Independent Validation (IV)/Third Line: Perform independent model review for fundamental or high-risk changes.")
    set_run_style(r, size=11, color=BLACK)

    # Lifecycle
    add_heading(doc, "Governance Lifecycle", level=2)
    p = doc.add_paragraph()
    r = p.add_run("1. Classification and initial impact assessment\n2. FLO / FC review and risk acceptance\n3. MRM review (material/fundamental cases)\n4. Independent model review as required\n5. Deployment, monitoring and post-implementation review")
    set_run_style(r, size=11, color=BLACK)

    # Controls and monitoring
    add_heading(doc, "Controls & Monitoring", level=2)
    p = doc.add_paragraph()
    r = p.add_run("Define KPI metrics, monitoring cadence, and escalation triggers. Ensure logging of decisions and risk acceptance records. Establish rapid rollback mechanisms for live model anomalies.")
    set_run_style(r, size=11, color=BLACK)

    # Implementation Plan
    add_heading(doc, "Implementation Plan", level=2)
    p = doc.add_paragraph()
    r = p.add_run("A phased implementation approach with clear gates for classification, FLO/FC sign-off, and MRM review where required. Provide templates for documentation, risk papers, and exception approvals.")
    set_run_style(r, size=11, color=BLACK)

    # If source exists, copy entire content (preserves tables and images)
    if src_path and os.path.exists(src_path):
        try:
            src_doc = Document(src_path)
            add_heading(doc, "Source Document (original content preserved)", level=2)
            # copy each element from source body to target body to preserve tables/images
            for element in src_doc.element.body:
                doc.element.body.append(deepcopy(element))
        except Exception as e:
            np = doc.add_paragraph()
            nr = np.add_run(f"(Failed to include source content: {e})")
            set_run_style(nr, size=10, color=HSBC_DARK)

    # Final section: Faster time to market approaches (user-specified)
    add_heading(doc, "Potential Approaches for Faster Time-to-Market", level=2)
    p = doc.add_paragraph()
    r = p.add_run("1. If it is an amendment/ rule/ model sitting on top of existing strategic Control - position the change as PMA (Pot Model Adjustment) or MO (Management Overlay). Critical success factor for this is to ensure FC risk stewards are aligned to accept the FC risk involved in the decision.")
    set_run_style(r, size=11, color=BLACK)

    p = doc.add_paragraph()
    r = p.add_run("2. If it is a material change to the existing model/ control, but FLOD does not want to have pre-imp IMR - Take exception approval route. Ensure the risk is clearly called out along with a paper to articulate why FLOD is comfortable to accept the risk of not doing pre-imp IMR.")
    set_run_style(r, size=11, color=BLACK)

    p = doc.add_paragraph()
    r = p.add_run("3. If the change is fundamental in nature and expected to take a longer development time - propose a sequential review by MRM.")
    set_run_style(r, size=11, color=BLACK)

    # Save
    try:
        os.makedirs(os.path.dirname(tgt_path), exist_ok=True)
        doc.save(tgt_path)
        print(f"Saved generated document to: {tgt_path}")
    except Exception as e:
        print(f"Failed to save document: {e}")


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: create_mg_doc.py <source_docx_or_empty> <target_docx>")
        sys.exit(1)
    src = sys.argv[1]
    tgt = sys.argv[2]
    main(src, tgt)
