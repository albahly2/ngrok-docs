#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Convert PDF to high-quality PNG image using pdf2image or fitz (PyMuPDF).
If those aren't available, create an image directly with PIL/Pillow.
"""

import os
import sys

def try_pdf_to_image():
    """Try to convert PDF to image using various methods."""
    
    # Method 1: Try PyMuPDF (fitz)
    try:
        import fitz  # PyMuPDF
        print("Using PyMuPDF for conversion...")
        
        pdf_path = "/workspace/logo_design_brief.pdf"
        output_path = "/workspace/logo_design_brief.png"
        
        doc = fitz.open(pdf_path)
        # Render first page at high resolution (zoom=3.0 for ~300 DPI)
        page = doc[0]
        mat = fitz.Matrix(3.0, 3.0)  # 3x zoom for high quality
        pix = page.get_pixmap(matrix=mat)
        pix.save(output_path)
        doc.close()
        
        print(f"✓ Image created successfully: {output_path}")
        return True
        
    except ImportError:
        print("PyMuPDF not available, trying alternative method...")
    
    # Method 2: Try pdf2image
    try:
        from pdf2image import convert_from_path
        print("Using pdf2image for conversion...")
        
        images = convert_from_path("/workspace/logo_design_brief.pdf", dpi=300)
        if images:
            images[0].save("/workspace/logo_design_brief.png", "PNG")
            print("✓ Image created successfully: /workspace/logo_design_brief.png")
            return True
            
    except ImportError:
        print("pdf2image not available...")
    
    # Method 3: Create a simple image representation with Pillow
    print("Creating image representation with Pillow...")
    create_pillow_image()
    return True


def create_pillow_image():
    """Create a visual representation of the brief using Pillow."""
    from PIL import Image, ImageDraw, ImageFont
    
    # Create a large canvas
    width, height = 2480, 3508  # A4 at 300 DPI
    img = Image.new('RGB', (width, height), color='#FFFFFF')
    draw = ImageDraw.Draw(img)
    
    # Try to load fonts
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72)
        heading_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 36)
        arabic_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 42)
    except:
        title_font = ImageFont.load_default()
        heading_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        arabic_font = ImageFont.load_default()
    
    # Colors
    primary_color = (44, 62, 80)      # #2C3E50
    accent_color = (230, 126, 34)     # #E67E22
    secondary_color = (192, 57, 43)   # #C0392B
    success_color = (39, 174, 96)     # #27AE60
    
    y_position = 100
    margin = 150
    
    # Title
    draw.text((width//2, y_position), "موجز تصميم شعار احترافي", 
              fill=primary_color, font=title_font, anchor="mm")
    y_position += 100
    
    draw.text((width//2, y_position), "Professional Logo Design Brief", 
              fill=accent_color, font=heading_font, anchor="mm")
    y_position += 150
    
    # Divider line
    draw.line([(margin, y_position), (width-margin, y_position)], fill=accent_color, width=3)
    y_position += 80
    
    # Project Info Section
    draw.text((margin, y_position), "📋 معلومات المشروع | Project Information", 
              fill=accent_color, font=heading_font)
    y_position += 80
    
    info_items = [
        "اسم العلامة: الشعبة الفنية لدائرة النقل العسكري",
        "العنوان الفرعي: لا جاهزية قتالية بدون جهزية فنية",
        "الصناعة: مطعم (Restaurant)",
        "اللغة: العربية",
        "نوع التصميم: شعار فيكتور مسطح"
    ]
    
    for item in info_items:
        draw.text((margin + 50, y_position), "• " + item, fill=primary_color, font=text_font)
        y_position += 50
    
    y_position += 50
    
    # Design Objectives
    draw.text((margin, y_position), "🎯 الأهداف التصميمية", 
              fill=accent_color, font=heading_font)
    y_position += 80
    
    objectives = [
        "✓ خطوط عربية مخصصة",
        "✓ أسلوب طباعي حديث",
        "✓ تكوين نظيف ومتوازن",
        "✓ تسلسل بصري قوي",
        "✓ قابل للتوسع"
    ]
    
    for obj in objectives:
        draw.text((margin + 50, y_position), obj, fill=primary_color, font=text_font)
        y_position += 50
    
    y_position += 50
    
    # Color Palette
    draw.text((margin, y_position), "🎨 لوحة الألوان المقترحة", 
              fill=accent_color, font=heading_font)
    y_position += 80
    
    # Draw color swatches
    colors_info = [
        ("#E67E22", "برتقالي دافئ"),
        ("#C0392B", "أحمر غني"),
        ("#27AE60", "أخضر زمردي"),
        ("#2C3E50", "كحلي ملكي")
    ]
    
    swatch_x = margin
    for color_hex, color_name in colors_info:
        r, g, b = int(color_hex[1:3], 16), int(color_hex[3:5], 16), int(color_hex[5:7], 16)
        draw.rectangle([swatch_x, y_position, swatch_x+150, y_position+80], fill=(r, g, b))
        draw.text((swatch_x+75, y_position+100), color_name, fill=primary_color, 
                 font=text_font, anchor="mm")
        swatch_x += 200
    
    y_position += 200
    
    # Footer
    y_position = height - 200
    draw.line([(margin, y_position), (width-margin, y_position)], fill=accent_color, width=3)
    y_position += 50
    
    footer_text = "تاريخ الإنشاء: 2024 | الإصدار: 1.0 | جاهز للتنفيذ"
    draw.text((width//2, y_position), footer_text, fill=success_color, 
              font=heading_font, anchor="mm")
    
    # Save the image
    output_path = "/workspace/logo_design_brief.png"
    img.save(output_path, "PNG", quality=95, dpi=(300, 300))
    print(f"✓ Image created successfully: {output_path}")
    print(f"  Dimensions: {width}x{height} pixels")
    print(f"  File size: {os.path.getsize(output_path) / 1024:.1f} KB")


if __name__ == "__main__":
    try_pdf_to_image()
