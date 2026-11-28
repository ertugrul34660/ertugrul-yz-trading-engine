#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ertuğrul YZ Holding • Kurumsal Yönetim Kurulu PPTX Sunum Üreteci
Grafikli, Görselli, Kurumsal Kimlikli Profesyonel PowerPoint Sunumu
"""

import os
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

OUTPUT_DIR = r"C:\Users\ertug\.gemini\antigravity\brain\9281493a-d491-4b15-95c6-5b06be34ccad"
LOGO_PATH = r"C:\Users\ertug\.gemini\antigravity\scratch\01-Kurumsal-Kimlik-Marka-ve-Varliklar\assets\Ertugrul_YZ_Logo.png"
PPTX_PATH = os.path.join(OUTPUT_DIR, "Ertugrul_YZ_Borsa_Stratejik_Sunumu.pptx")

# Renk Paleti (Ertuğrul YZ Kurumsal)
COLOR_DARK_BG = RGBColor(11, 15, 25)       # #0B0F19
COLOR_CYAN = RGBColor(0, 229, 255)         # #00E5FF
COLOR_BLUE = RGBColor(0, 119, 182)         # #0077B6
COLOR_WHITE = RGBColor(240, 245, 255)      # Beyazımsı metin
COLOR_CARD = RGBColor(18, 25, 42)          # Kart zemini
COLOR_GREEN = RGBColor(0, 230, 118)        # Kâr yeşili
COLOR_GOLD = RGBColor(255, 215, 0)          # Altın sarısı

def generate_charts():
    plt.style.use('dark_background')
    
    # 1. Portföy Gelişim Grafiği
    fig, ax = plt.subplots(figsize=(8, 4.5), facecolor='#0B0F19')
    ax.set_facecolor('#12192A')
    
    stages = ['1. Başlangıç\n(Sıfır Noktası)', '2. 12/12 Scalp\n(İlk Kârlar)', '3. Tarihi Zirve\n(24 Kasım)', '4. BIST Düzeltmesi\n(Dip Savunması)', '5. Güncel Durum\n(Dip Toplama)']
    values = [1000.0, 1027.90, 1377.38, 1136.83, 1164.70]
    
    # Çizgi ve Dolgu
    ax.plot(stages, values, color='#00E5FF', marker='o', linewidth=3, markersize=8, label='Toplam Portföy (TL)')
    ax.fill_between(range(len(stages)), values, 1000, color='#00E5FF', alpha=0.15)
    
    # 1000 TL Başlangıç Çizgisi
    ax.axhline(1000, color='#FF5252', linestyle='--', linewidth=1.5, label='1.000 TL Ana Sermaye Tabanı')
    
    # Değer Etiketleri
    for i, txt in enumerate(values):
        ax.annotate(f"₺{txt:,.2f}", (i, txt + 18), color='#FFFFFF', fontweight='bold', ha='center', fontsize=10,
                    bbox=dict(boxstyle='round,pad=0.2', facecolor='#0077B6', edgecolor='#00E5FF', alpha=0.8))
        
    ax.set_title('Ertuğrul YZ • Portföy Değer Gelişim Eğrisi (TL)', fontsize=14, color='#00E5FF', fontweight='bold', pad=15)
    ax.set_ylim(950, 1450)
    ax.grid(True, linestyle=':', alpha=0.3, color='#00E5FF')
    ax.legend(loc='upper left', facecolor='#0B0F19', edgecolor='#00E5FF', fontsize=9)
    plt.tight_layout()
    chart1_path = os.path.join(OUTPUT_DIR, "chart_portfolio_growth.png")
    plt.savefig(chart1_path, dpi=200, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    
    # 2. Varlık Dağılımı Pasta Grafiği
    fig, ax = plt.subplots(figsize=(7, 4.5), facecolor='#0B0F19')
    labels = ['Serbest Nakit\n(₺244 TL)', 'THYAO Alım\n(1.000 Lot)', 'GARAN Alım\n(900 Lot)', 'ASTOR Alım\n(229 Lot)', 'BIST 30 Alım\n(1.200 Lot)']
    sizes = [244.10, 350.0, 207.0, 91.6, 216.0]
    colors = ['#00E5FF', '#0077B6', '#00E676', '#FFD700', '#7C4DFF']
    explode = (0.08, 0.04, 0.04, 0.04, 0.04)
    
    wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=labels, autopct='%1.1f%%',
                                      startangle=140, colors=colors, textprops=dict(color="white", fontsize=9))
    for at in autotexts:
        at.set_color('#0B0F19')
        at.set_fontweight('bold')
        
    ax.set_title('Konsolide Varlık & Nakit Kalkanı Dağılımı', fontsize=13, color='#00E5FF', fontweight='bold', pad=12)
    plt.tight_layout()
    chart2_path = os.path.join(OUTPUT_DIR, "chart_asset_allocation.png")
    plt.savefig(chart2_path, dpi=200, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    
    # 3. Pozisyon Maliyet vs Hedef Çıkış Karşılaştırması
    fig, ax = plt.subplots(figsize=(8, 4.5), facecolor='#0B0F19')
    ax.set_facecolor('#12192A')
    
    assets = ['TYACX.V (THYAO)', 'GAADQ.V (GARAN)', 'ATAIG.V (ASTOR)', 'IVIJI.V (BIST 30)']
    costs = [0.46, 0.26, 0.52, 0.21]
    currents = [0.35, 0.23, 0.40, 0.17]
    targets = [0.55, 0.35, 0.55, 0.26]
    
    x = np.arange(len(assets))
    width = 0.25
    
    ax.bar(x - width, costs, width, label='Düşürülen Maliyet (TL)', color='#FF9100')
    ax.bar(x, currents, width, label='Anlık Fiyat (TL)', color='#00E5FF')
    ax.bar(x + width, targets, width, label='Kâr Al Hedefi (TL)', color='#00E676')
    
    ax.set_title('Varant Kademeleri: Maliyet vs Anlık vs Hedef Kâr Satışı', fontsize=13, color='#00E5FF', fontweight='bold', pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(assets, color='white', fontsize=9, fontweight='bold')
    ax.grid(True, linestyle=':', alpha=0.3, color='#00E5FF')
    ax.legend(facecolor='#0B0F19', edgecolor='#00E5FF', fontsize=9)
    plt.tight_layout()
    chart3_path = os.path.join(OUTPUT_DIR, "chart_warrants_targets.png")
    plt.savefig(chart3_path, dpi=200, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    
    return chart1_path, chart2_path, chart3_path

def create_presentation(chart1, chart2, chart3):
    prs = Presentation()
    # 16:9 Geniş Ekran Standardı
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]
    
    def set_bg(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = COLOR_DARK_BG
        bg.line.fill.background()
        
        # Üst Vurgu Çizgisi (Siber Turkuaz)
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.08))
        line.fill.solid()
        line.fill.fore_color.rgb = COLOR_CYAN
        line.line.fill.background()
        
        # Logo Varsa Sağ Üste Ekle
        if os.path.exists(LOGO_PATH):
            slide.shapes.add_picture(LOGO_PATH, Inches(11.2), Inches(0.3), width=Inches(1.8))

    # SLIDE 1: KAPAK
    s1 = prs.slides.add_slide(blank_layout)
    set_bg(s1)
    
    # Başlık Kutusu
    tb = s1.shapes.add_textbox(Inches(1.5), Inches(2.2), Inches(10.3), Inches(3.0))
    p = tb.text_frame.paragraphs[0]
    p.text = "ERTUĞRUL YZ HOLDİNG"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    
    p2 = tb.text_frame.add_paragraph()
    p2.text = "STRATEJİK BORSA & PORTFÖY YÖNETİMİ SUNUMU"
    p2.font.size = Pt(36)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_WHITE
    p2.space_before = Pt(10)
    
    p3 = tb.text_frame.add_paragraph()
    p3.text = "Nereden Başladık? Ne Yaptık? Ne Durumdayız? Gelecek Yol Haritası"
    p3.font.size = Pt(18)
    p3.font.color.rgb = COLOR_GOLD
    p3.space_before = Pt(15)
    
    # Alt Künye
    tb_foot = s1.shapes.add_textbox(Inches(1.5), Inches(5.8), Inches(10.0), Inches(1.0))
    pf = tb_foot.text_frame.paragraphs[0]
    pf.text = "Makam: Yönetim Kurulu Başkanı (Ertuğrul YZ)  |  Tarih: 26 Kasım 2026  |  Motor: Ertuğrul YZ Algoritmik Sermaye Direktörü"
    pf.font.size = Pt(12)
    pf.font.color.rgb = RGBColor(160, 180, 200)

    # SLIDE 2: NEREDEN BAŞLADIK?
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2)
    
    t_box = s2.shapes.add_textbox(Inches(1.0), Inches(0.5), Inches(10.0), Inches(1.0))
    t_p = t_box.text_frame.paragraphs[0]
    t_p.text = "1. BÖLÜM: NEREDEN BAŞLADIK? (SIFIR NOKTASI)"
    t_p.font.size = Pt(24)
    t_p.font.bold = True
    t_p.font.color.rgb = COLOR_CYAN
    
    # 3 Kartlı Panel
    cards = [
        ("₺1.000 TL Başlangıç Sermayesi", "Operasyona Midas Atlas üzerinde tek bir kuruş dış sermaye almadan, net 1.000,00 TL taban sermaye ile disiplinli bir mikro-bileşik yolculuk olarak başladık.", COLOR_BLUE),
        ("Sıfır Zarar ve Asla Zararına Satmama Kuralı", "Yönetim Kurulu Anayasamız: 'Maliyetin altında tek bir lot dahi satılamaz.' Panik, telaş ve duygulardan tamamen arındırılmış matematiksel icra.", COLOR_CYAN),
        ("Manuelden Otonom Canlı DOM'a Geçiş", "Statik ve gecikmeli ekranlar yerine, <2ms doğrudan HTML DOM bellek haritası kurularak Midas Atlas altyapısına doğrudan kilitlendik.", COLOR_GOLD)
    ]
    
    for i, (head, desc, clr) in enumerate(cards):
        c_left = Inches(1.0 + i * 3.8)
        shape = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, c_left, Inches(1.8), Inches(3.6), Inches(4.8))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_CARD
        shape.line.color.rgb = clr
        shape.line.width = Pt(1.5)
        
        tf = shape.text_frame
        tf.word_wrap = True
        p_h = tf.paragraphs[0]
        p_h.text = f"📌 {head}"
        p_h.font.size = Pt(16)
        p_h.font.bold = True
        p_h.font.color.rgb = clr
        
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(13)
        p_d.font.color.rgb = COLOR_WHITE
        p_d.space_before = Pt(15)

    # SLIDE 3: NE YAPTIK? (KİLOMETRE TAŞLARI)
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3)
    
    t_box = s3.shapes.add_textbox(Inches(1.0), Inches(0.5), Inches(10.0), Inches(1.0))
    t_p = t_box.text_frame.paragraphs[0]
    t_p.text = "2. BÖLÜM: NE YAPTIK? (OPERASYONEL KİLOMETRE TAŞLARI)"
    t_p.font.size = Pt(24)
    t_p.font.bold = True
    t_p.font.color.rgb = COLOR_CYAN
    
    milestones = [
        ("⚡ 12'de 12 Kusursuz Scalp Zaferi", "Peş peşe yapılan 12 işlemde %100 kazanma oranı ile sıfır kayıp verildi ve +₺27,90 TL net realize kâr doğrudan kasaya kilitlendi."),
        ("🏆 ₺1.377,38 Tarihi Zirvesi (+%37,7)", "24 Kasım seansında THYAO ve Endeks yükselişiyle toplam portföy 1.377 TL ile günün ve sistemin en yüksek zirvesine ulaştı."),
        ("🛡️ BIST Çöküş Savunması & Vade Avantajı", "Endeks 11.150 direnç bölgesinden sert kâr satışı yediğinde panikle satmayıp, 31/12/2026 vadeli (35+ gün) uzun vade zırhımızı kullandık."),
        ("🎯 İki Kademeli Dip Maliyet Düşürme", "Düşüşte kasadaki nakit devreye sokuldu: TYACX.V (0,46'ya) ve GAADQ.V (0,26'ya) çekilerek mükemmel dip maliyeti oluşturuldu."),
        ("🧠 Jane Street & Day-Trader Entegrasyonu", "Wall Street seviyesinde ORB (Açılış Kırılımı) ve 2R Kâr Alma motoru orb_institutional_engine.py yazılarak canlıya alındı.")
    ]
    
    for i, (m_head, m_desc) in enumerate(milestones):
        top_pos = Inches(1.6 + i * 1.05)
        bar = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), top_pos, Inches(11.3), Inches(0.9))
        bar.fill.solid()
        bar.fill.fore_color.rgb = COLOR_CARD
        bar.line.color.rgb = COLOR_BLUE if i % 2 == 0 else COLOR_CYAN
        bar.line.width = Pt(1)
        
        btf = bar.text_frame
        btf.word_wrap = True
        bp1 = btf.paragraphs[0]
        bp1.text = m_head
        bp1.font.size = Pt(14)
        bp1.font.bold = True
        bp1.font.color.rgb = COLOR_CYAN
        
        bp2 = btf.add_paragraph()
        bp2.text = m_desc
        bp2.font.size = Pt(11)
        bp2.font.color.rgb = COLOR_WHITE

    # SLIDE 4: PORTFÖY GELİŞİM GRAFİĞİ
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4)
    
    t_box = s4.shapes.add_textbox(Inches(1.0), Inches(0.5), Inches(10.0), Inches(1.0))
    t_p = t_box.text_frame.paragraphs[0]
    t_p.text = "3. BÖLÜM: PORTFÖY DEĞER GELİŞİMİ VE DİP TOPARLANMASI"
    t_p.font.size = Pt(24)
    t_p.font.bold = True
    t_p.font.color.rgb = COLOR_CYAN
    
    # Grafiği Ekle
    s4.shapes.add_picture(chart1, Inches(1.0), Inches(1.6), width=Inches(7.2))
    
    # Sağ Yan Açıklama Paneli
    right_card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.5), Inches(1.6), Inches(3.8), Inches(4.5))
    right_card.fill.solid()
    right_card.fill.fore_color.rgb = COLOR_CARD
    right_card.line.color.rgb = COLOR_CYAN
    
    rtf = right_card.text_frame
    rtf.word_wrap = True
    rp1 = rtf.paragraphs[0]
    rp1.text = "📊 Temel Kazanımlar"
    rp1.font.size = Pt(16)
    rp1.font.bold = True
    rp1.font.color.rgb = COLOR_GOLD
    
    bullets = [
        "1.000 TL Ana Sermaye asla delinmedi.",
        "Zirve Seviyesi: ₺1.377,38 TL (+%37,7).",
        "Genel BIST çöküşünde sıfır zarar kuralı sayesinde tek kuruşluk kayıp realize edilmedi.",
        "Dipten eklemelerle maliyetler aşağı çekildi; anlık portföy ₺1.164 TL ile başlangıcın net +%16,4 üzerindedir.",
        "Tüm açık varantlar Aralık 2026 vadeli olup toparlanma dalgası lehimizedir."
    ]
    for b in bullets:
        bp = rtf.add_paragraph()
        bp.text = f"• {b}"
        bp.font.size = Pt(12)
        bp.font.color.rgb = COLOR_WHITE
        bp.space_before = Pt(8)

    # SLIDE 5: VARLIK DAĞILIMI VE HEDEFLER
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5)
    
    t_box = s5.shapes.add_textbox(Inches(1.0), Inches(0.5), Inches(10.0), Inches(1.0))
    t_p = t_box.text_frame.paragraphs[0]
    t_p.text = "4. BÖLÜM: ANLIK VARLIK DAĞILIMI VE KÂR ÇIKIŞ HEDEFLERİ"
    t_p.font.size = Pt(24)
    t_p.font.bold = True
    t_p.font.color.rgb = COLOR_CYAN
    
    # İki Grafik Yan Yana
    s5.shapes.add_picture(chart2, Inches(0.8), Inches(1.8), width=Inches(5.6))
    s5.shapes.add_picture(chart3, Inches(6.8), Inches(1.8), width=Inches(5.8))

    # SLIDE 6: GELECEK YOL HARİTASI
    s6 = prs.slides.add_slide(blank_layout)
    set_bg(s6)
    
    t_box = s6.shapes.add_textbox(Inches(1.0), Inches(0.5), Inches(10.0), Inches(1.0))
    t_p = t_box.text_frame.paragraphs[0]
    t_p.text = "5. BÖLÜM: GELECEK YOL HARİTASI VE STRATEJİK HEDEFLER"
    t_p.font.size = Pt(24)
    t_p.font.bold = True
    t_p.font.color.rgb = COLOR_CYAN
    
    roadmap = [
        ("1. Aşama: Kâr Hedeflerinden Nakde Dönüş", "GAADQ.V (0,30+ TL), TYACX.V (0,50+ TL) ve IVIJI.V (0,21+ TL) hedeflerine ulaştıkça kademeli kâr satışı yapılacak; kasa nakit seviyesi ₺1.300 TL üzerine taşınacak.", COLOR_GREEN),
        ("2. Aşama: Altın & Emtia Güvenli Liman Kalkanı", "Açığa çıkan taze nakdin bir kısmı ile borsa düşerken yükselen Altın (ALTIN.S1 veya Altın Varantı) portföye eklenerek sarsılmaz çift yönlü koruma zırhı kurulacak.", COLOR_GOLD),
        ("3. Aşama: 10:00 - 10:15 ORB Şimşek Scalp", "Yeni entegre edilen kurumsal day-trader motoruyla her sabah ilk 15 dakikada tavan momentumu yakalayan tek bir BIST 30 lokomotifine 1:2 R:R oranıyla hızlı kâr girişi yapılacak.", COLOR_CYAN),
        ("4. Aşama: Kasanın Katlanması (Alpha-Compound v7.0)", "Sıfır zarar disiplini, sermaye kalkanı ve 31/12/2026 vade avantajı ile kasayı 1.000 TL'den 2.000 TL ve üzerine katlayacak matematiksel algoritma 7/24 nöbettedir.", COLOR_BLUE)
    ]
    
    for i, (r_head, r_desc, r_clr) in enumerate(roadmap):
        c_top = Inches(1.6 + i * 1.35)
        box = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), c_top, Inches(11.3), Inches(1.15))
        box.fill.solid()
        box.fill.fore_color.rgb = COLOR_CARD
        box.line.color.rgb = r_clr
        box.line.width = Pt(1.5)
        
        rtf = box.text_frame
        rtf.word_wrap = True
        rp1 = rtf.paragraphs[0]
        rp1.text = r_head
        rp1.font.size = Pt(15)
        rp1.font.bold = True
        rp1.font.color.rgb = r_clr
        
        rp2 = rtf.add_paragraph()
        rp2.text = r_desc
        rp2.font.size = Pt(12)
        rp2.font.color.rgb = COLOR_WHITE
        rp2.space_before = Pt(4)

    prs.save(PPTX_PATH)
    print(f"✅ PowerPoint Sunumu Başarıyla Üretildi: {PPTX_PATH}")
    return PPTX_PATH

if __name__ == '__main__':
    c1, c2, c3 = generate_charts()
    pptx_file = create_presentation(c1, c2, c3)
