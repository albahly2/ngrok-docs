#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Create a professional image from the logo design brief markdown file.
Uses ReportLab to create a PDF first, then converts to PNG using Pillow.
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import os

# Register Arabic font (using a common system font that supports Arabic)
# We'll use DejaVu Sans which supports Arabic
try:
    pdfmetrics.registerFont(TTFont('DejaVu', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
    pdfmetrics.registerFont(TTFont('DejaVuBold', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
except:
    # Fallback - try to find any Arabic-supporting font
    font_paths = [
        '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
        '/usr/share/fonts/TTF/DejaVuSans.ttf',
        '/usr/share/fonts/dejavu/DejaVuSans.ttf',
    ]
    for path in font_paths:
        if os.path.exists(path):
            pdfmetrics.registerFont(TTFont('DejaVu', path))
            pdfmetrics.registerFont(TTFont('DejaVuBold', path.replace('.ttf', '-Bold.ttf')))
            break

def create_pdf_brief():
    """Create a PDF version of the design brief."""
    
    doc = SimpleDocTemplate(
        "/workspace/logo_design_brief.pdf",
        pagesize=landscape(A4),
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2C3E50'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='DejaVuBold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#E67E22'),
        spaceAfter=12,
        spaceBefore=20,
        fontName='DejaVuBold'
    )
    
    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=14,
        textColor=colors.HexColor('#34495E'),
        spaceAfter=10,
        spaceBefore=15,
        fontName='DejaVuBold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#2C3E50'),
        spaceAfter=6,
        fontName='DejaVu'
    )
    
    arabic_style = ParagraphStyle(
        'ArabicText',
        parent=styles['Normal'],
        fontSize=16,
        textColor=colors.HexColor('#1A1A1A'),
        spaceAfter=12,
        alignment=TA_RIGHT,
        fontName='DejaVu'
    )
    
    story = []
    
    # Title
    story.append(Paragraph("موجز تصميم شعار احترافي", title_style))
    story.append(Paragraph("Professional Logo Design Brief", 
                          ParagraphStyle('Subtitle', parent=normal_style, alignment=TA_CENTER, fontSize=14)))
    story.append(Spacer(1, 0.5*inch))
    
    # Project Information
    story.append(Paragraph("📋 معلومات المشروع | Project Information", heading_style))
    story.append(Paragraph("<b>اسم العلامة:</b> الشعبة الفنية لدائرة النقل العسكري", arabic_style))
    story.append(Paragraph("<b>العنوان الفرعي:</b> لا جاهزية قتالية بدون جهزية فنية", arabic_style))
    story.append(Paragraph("<b>الصناعة:</b> مطعم (Restaurant)", normal_style))
    story.append(Paragraph("<b>اللغة:</b> العربية", normal_style))
    story.append(Paragraph("<b>نوع التصميم:</b> شعار فيكتور مسطح (Flat Vector Logo)", normal_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Design Objectives
    story.append(Paragraph("🎯 الأهداف التصميمية | Design Objectives", heading_style))
    story.append(Paragraph("<b>المتطلبات الأساسية:</b>", subheading_style))
    objectives = [
        "✓ خطوط عربية مخصصة مع احترام قواعد الرسم الحروفي",
        "✓ أسلوب طباعي حديث واحترافي",
        "✓ تكوين نظيف ومتوازن",
        "✓ تسلسل بصري قوي",
        "✓ اتصالات حرفية متناغمة",
        "✓ منحنيات سلسة مع تحكم هندسي دقيق",
        "✓ تشكيل محدود جداً",
        "✓ قابلية قراءة عالية مع لمسة فنية",
        "✓ شعار فيكتور قابل للتوسع",
        "✓ جاهز لهوية العلامة التجارية"
    ]
    for obj in objectives:
        story.append(Paragraph(obj, normal_style))
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<b>التكيف مع الصناعة (مطعم):</b>", subheading_style))
    restaurant_obj = [
        "🍽️ جذاب للغاية وملفت للنظر ومتناغم",
        "🎨 ألوان وأسلوب مستوحى من طبيعة العلامة الغذائية",
        "🏷️ يعبر عن الهوية بشكل متماسك",
        "🌈 تدرج لوني جذاب ومناسب"
    ]
    for obj in restaurant_obj:
        story.append(Paragraph(obj, normal_style))
    
    story.append(PageBreak())
    
    # Text Content
    story.append(Paragraph("📝 المحتوى النصي | Text Content", heading_style))
    story.append(Paragraph("<b>النص الرئيسي:</b>", subheading_style))
    story.append(Paragraph("الشعبة الفنية لدائرة النقل العسكري", 
                          ParagraphStyle('MainText', parent=arabic_style, fontSize=20, textColor=colors.HexColor('#C0392B'))))
    story.append(Paragraph("<i>الحجم: كبير وواضح | الأسلوب: خط عربي حديث مخصص</i>", normal_style))
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<b>العنوان الفرعي:</b>", subheading_style))
    story.append(Paragraph("لا جاهزية قتالية بدون جهزية فنية", 
                          ParagraphStyle('SubText', parent=arabic_style, fontSize=14, textColor=colors.HexColor('#7F8C8D'))))
    story.append(Paragraph("<i>الحجم: أصغر من النص الرئيسي | الأسلوب: مختلف عن النص الرئيسي</i>", normal_style))
    
    story.append(PageBreak())
    
    # Color Palette
    story.append(Paragraph("🎨 لوحة الألوان | Color Palette", heading_style))
    story.append(Paragraph("<b>الخيار 1: الدفء والشهية</b>", subheading_style))
    story.append(Paragraph("اللون الأساسي: برتقالي دافئ #E67E22", normal_style))
    story.append(Paragraph("اللون الثانوي: أحمر غني #C0392B", normal_style))
    story.append(Paragraph("اللون الداعم: ذهبي #F39C12", normal_style))
    story.append(Paragraph("الخلفية: أبيض نقي #FFFFFF أو أسود داكن #1A1A1A", normal_style))
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<b>الخيار 2: الأناقة الحديثة</b>", subheading_style))
    story.append(Paragraph("اللون الأساسي: أخضر زمردي #27AE60", normal_style))
    story.append(Paragraph("اللون الثانوي: ذهبي معتق #D4AC0D", normal_style))
    story.append(Paragraph("اللون الداعم: رمادي داكن #34495E", normal_style))
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<b>الخيار 3: الفخامة العسكرية-غذائية</b>", subheading_style))
    story.append(Paragraph("اللون الأساسي: كحلي ملكي #2C3E50", normal_style))
    story.append(Paragraph("اللون الثانوي: نحاسي #B8860B", normal_style))
    story.append(Paragraph("اللون الداعم: بيج دافئ #D7CCC8", normal_style))
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<b>الخيار 4: الحيوية والطاقة</b>", subheading_style))
    story.append(Paragraph("اللون الأساسي: أحمر طماطم #E74C3C", normal_style))
    story.append(Paragraph("اللون الثانوي: أصفر مشمس #F1C40F", normal_style))
    story.append(Paragraph("اللون الداعم: أخضر نعناع #2ECC71", normal_style))
    
    story.append(PageBreak())
    
    # Icon Requirements
    story.append(Paragraph("🔷 الأيقونة والرمز | Icon & Symbol", heading_style))
    story.append(Paragraph("<b>المتطلبات:</b>", subheading_style))
    icon_reqs = [
        "🎯 مفهومDriven Concept: يعبر بوضوح عن الصناعة (مطعم + نقل عسكري)",
        "🎨 أسلوب فيكتور مسطح متطور",
        "💡 استخدام ذكي للمساحة السلبية",
        "🔗 علاقة بصرية موحدة بين الرمز والشعار النصي",
        "⚖️ توازن بصري متكامل"
    ]
    for req in icon_reqs:
        story.append(Paragraph(req, normal_style))
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<b>أفكار مفاهيمية للأيقونة:</b>", subheading_style))
    icon_ideas = [
        "1. دمج الشوكة/السكين مع عجلة أو ترس - يجمع بين الغذاء والنقل",
        "2. طبق مع عناصر حركة/سرعة - يرمز للجهوزية والتقديم السريع",
        "3. درع عسكري مع أدوات طعام - يجمع بين الهوية العسكرية والمطعم",
        "4. خطوط انسيابية تربط بين العناصر - ترمز للحركة والتدفق"
    ]
    for idea in icon_ideas:
        story.append(Paragraph(idea, normal_style))
    
    story.append(PageBreak())
    
    # Technical Specifications
    story.append(Paragraph("📐 المواصفات التقنية | Technical Specifications", heading_style))
    story.append(Paragraph("<b>التنسيق:</b>", subheading_style))
    story.append(Paragraph("النوع: Vector (SVG, AI, EPS)", normal_style))
    story.append(Paragraph("الدقة: عالية الدقة، حواف حادة", normal_style))
    story.append(Paragraph("الأبعاد: قابل للتوسع دون فقدان الجودة", normal_style))
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<b>نمط التصميم:</b>", subheading_style))
    design_style = [
        "✓ تصميم مسطح (Flat Design)",
        "✓ عمق خفيف جداً إن وجد",
        "✓ إضاءة: لا توجد",
        "✓ التركيز على الطباعة فقط",
        "✓ بدون Mockup، بدون 3D، بدون خامات"
    ]
    for style in design_style:
        story.append(Paragraph(style, normal_style))
    
    story.append(PageBreak())
    
    # Deliverables
    story.append(Paragraph("📊 متطلبات التسليم | Deliverables", heading_style))
    story.append(Paragraph("<b>عدد التصاميم:</b> 4 شعارات مختلفة للمقارنة", subheading_style))
    story.append(Paragraph("اختلاف في: الشكل، اللون، الأسلوب، ترتيب العناصر", normal_style))
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<b>الصيغ المطلوبة:</b>", subheading_style))
    formats = [
        "SVG - للاستخدام الرقمي والويب",
        "AI/EPS - للمحررين المحترفين",
        "PNG - بخلفيات شفافة وبأحجام مختلفة",
        "PDF - للعرض والطباعة"
    ]
    for fmt in formats:
        story.append(Paragraph(fmt, normal_style))
    
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("<b>أنماط التصميم المقترحة:</b>", subheading_style))
    styles_list = [
        "1. الكلاسيكي الحديث - خط عربي تقليدي بتحديث عصري",
        "2. المعاصر الجريء - خط عربي هندسي جريء",
        "3. الأنيق البسيط - خط عربي رفيع وأنيق",
        "4. الديناميكي المتكامل - خط عربي بحركة وانسيابية"
    ]
    for style in styles_list:
        story.append(Paragraph(style, normal_style))
    
    story.append(PageBreak())
    
    # What to Avoid
    story.append(Paragraph("⚠️ ما يجب تجنبه | What to Avoid", heading_style))
    avoid_list = [
        "❌ خطوط رديئة أو غير احترافية",
        "❌ ألوان صارخة أو غير متناسقة",
        "❌ تفاصيل معقدة جداً",
        "❌ استخدام مفرط للتشكيل",
        "❌ ازدحام بصري",
        "❌ ظلال وتأثيرات 3D",
        "❌ عدم احترام قواعد الاتصال الحروفي"
    ]
    for item in avoid_list:
        story.append(Paragraph(item, normal_style))
    
    story.append(Spacer(1, 0.5*inch))
    
    # Footer
    story.append(Paragraph("="*50, 
                          ParagraphStyle('Divider', parent=normal_style, alignment=TA_CENTER)))
    story.append(Paragraph("تاريخ إنشاء الموجز: 2024 | الإصدار: 1.0", 
                          ParagraphStyle('Footer', parent=normal_style, alignment=TA_CENTER, fontSize=10)))
    story.append(Paragraph("جاهز للتنفيذ", 
                          ParagraphStyle('Status', parent=normal_style, alignment=TA_CENTER, 
                                       textColor=colors.HexColor('#27AE60'), fontName='DejaVuBold')))
    
    # Build PDF
    doc.build(story)
    print("✓ PDF created successfully: /workspace/logo_design_brief.pdf")
    return True

if __name__ == "__main__":
    create_pdf_brief()
