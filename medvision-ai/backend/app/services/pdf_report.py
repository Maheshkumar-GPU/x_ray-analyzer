"""
PDF Report Generation
-----------------------
Generates a single-page PDF report for a processed X-ray image containing:
  - Original image
  - Enhanced image
  - Quality metrics (SSIM, PSNR, processing time)
  - AI classification result + confidence
  - Timestamp
  - Mandatory disclaimer

Uses ReportLab for PDF layout.
"""

from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer,
    Image as RLImage,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

from app.config import REPORTS_DIR, DISCLAIMER_TEXT


def generate_report(record: dict, original_image_path: Path, enhanced_image_path: Path) -> Path:
    """
    Build a PDF report for the given processed-image record.

    Args:
        record: the stored record dict (see services/storage.py)
        original_image_path: full path to the saved original image
        enhanced_image_path: full path to the saved enhanced image

    Returns:
        Path to the generated PDF file.
    """
    output_path = REPORTS_DIR / f"report_{record['id']}.pdf"

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        topMargin=20 * mm,
        bottomMargin=20 * mm,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleStyle", parent=styles["Title"], fontSize=18, spaceAfter=10
    )
    section_style = ParagraphStyle(
        "SectionStyle", parent=styles["Heading2"], spaceBefore=10, spaceAfter=6
    )
    normal_style = styles["BodyText"]
    disclaimer_style = ParagraphStyle(
        "DisclaimerStyle",
        parent=styles["BodyText"],
        fontSize=9,
        textColor=colors.HexColor("#B91C1C"),
        spaceBefore=14,
    )

    elements = []

    # ----- Header -----
    elements.append(Paragraph("MedVision AI - X-ray Screening Report", title_style))
    elements.append(Paragraph(f"Image ID: <b>{record['id']}</b>", normal_style))
    elements.append(Paragraph(f"Original filename: {record['original_filename']}", normal_style))
    elements.append(Paragraph(f"Generated: {record['timestamp']}", normal_style))

    # ----- Images side by side -----
    elements.append(Paragraph("Image Comparison", section_style))

    img_width = 80 * mm
    img_height = 80 * mm

    original_img = RLImage(str(original_image_path), width=img_width, height=img_height)
    enhanced_img = RLImage(str(enhanced_image_path), width=img_width, height=img_height)

    image_table = Table(
        [[original_img, enhanced_img], ["Original", "Enhanced"]],
        colWidths=[img_width + 10, img_width + 10],
    )
    image_table.setStyle(
        TableStyle(
            [
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("FONTSIZE", (0, 1), (-1, 1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
            ]
        )
    )
    elements.append(image_table)

    # ----- Quality Metrics -----
    elements.append(Paragraph("Quality Metrics", section_style))
    metrics = record["metrics"]
    metrics_table = Table(
        [
            ["Metric", "Value"],
            ["SSIM (Structural Similarity Index)", f"{metrics['ssim']}"],
            ["PSNR (Peak Signal-to-Noise Ratio)", f"{metrics['psnr']} dB"],
            ["Processing Time", f"{metrics['processing_time_ms']} ms"],
        ],
        colWidths=[100 * mm, 60 * mm],
    )
    metrics_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E40AF")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("FONTSIZE", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    elements.append(metrics_table)

    # ----- Classification -----
    elements.append(Paragraph("AI Screening Result", section_style))
    classification = record["classification"]
    classification_table = Table(
        [
            ["Predicted Class", classification["label"]],
            ["Confidence Score", f"{classification['confidence'] * 100:.2f}%"],
        ],
        colWidths=[100 * mm, 60 * mm],
    )
    classification_table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("FONTSIZE", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
            ]
        )
    )
    elements.append(classification_table)

    # ----- Disclaimer -----
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(f"<b>Disclaimer:</b> {DISCLAIMER_TEXT}", disclaimer_style))

    doc.build(elements)
    return output_path
