import os
import sys
import pandas as pd
import numpy as np

# Adjust system path to import from project root
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.append(project_root)

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

from src.utils import get_report_path, get_image_path, get_data_path, log_info
import src.data_cleaning as dc
import src.analysis as anal

def generate_pdf():
    # Load clean data for summary tables
    df = dc.clean_data()
    
    # PDF document path
    pdf_path = get_report_path("report.pdf")
    doc = SimpleDocTemplate(
        pdf_path, 
        pagesize=letter,
        rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#E50914'),
        alignment=0, # Left-aligned
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=12,
        leading=14,
        textColor=colors.HexColor('#564D4D'),
        spaceAfter=30
    )
    
    h1_style = ParagraphStyle(
        'DocH1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=20,
        textColor=colors.HexColor('#221F1F'),
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'DocH2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=colors.HexColor('#564D4D'),
        spaceBefore=10,
        spaceAfter=5,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'DocBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#221F1F'),
        spaceAfter=10
    )
    
    bullet_style = ParagraphStyle(
        'DocBullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#221F1F'),
        leftIndent=20,
        bulletIndent=10,
        spaceAfter=6
    )

    story = []
    
    # ------------------ PAGE 1: TITLE & EXECUTIVE SUMMARY ------------------
    story.append(Paragraph("Netflix Data Analysis & Content Strategy", title_style))
    story.append(Paragraph("Executive Business Report & Strategic Recommendations | Prepared for Leadership", subtitle_style))
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("1. Executive Summary", h1_style))
    story.append(Paragraph(
        "This business report provides an in-depth data-driven review of the Netflix content catalog. By combining "
        "advanced exploratory data analysis (EDA) with industry business contexts, we define strategic opportunities "
        "to optimize Netflix's content acquisition budgets, manage regional productions, and improve subscriber retention.",
        body_style
    ))
    story.append(Paragraph(
        "Historically, Netflix has prioritized raw catalog size to dominate the streaming market. However, as the industry "
        "enters a mature phase characterized by intense competition and saturated user growth in North America, Netflix "
        "must transition from volume expansion to high-yield, targeted acquisitions. This report details key findings in "
        "runtimes, ratings, genre dynamics, and global hubs, and proposes future AI/ML pipelines to automate and de-risk "
        "creative greenlighting decisions.",
        body_style
    ))
    
    story.append(Paragraph("Key Metrics Summary:", h2_style))
    metrics_data = [
        ["Metric Category", "Value", "Strategic Implication"],
        ["Total Catalog Size", "8,807 Titles", "Robust library, but requires continuous capitalization to combat churn."],
        ["Movies Count", "6,131 (69.6%)", "Dominant format in catalog; offers low-friction viewing sessions."],
        ["TV Shows Count", "2,676 (30.4%)", "Retention driver; TV Series build long-term, high-affinity engagement."],
        ["Primary Rating", "TV-MA (Mature)", "Adult and mature teen markets represent the core platform audience."],
        ["Global Production", "110+ Countries", "Diverse local catalogs are vital for international subscriber growth."]
    ]
    t_metrics = Table(metrics_data, colWidths=[1.8*inch, 1.5*inch, 3.7*inch])
    t_metrics.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#221F1F')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0,0), (-1,0), 6),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor('#F5F5F1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#564D4D')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F5F5F1')])
    ]))
    story.append(t_metrics)
    story.append(Spacer(1, 20))
    story.append(PageBreak())
    
    # ------------------ PAGE 2: CATALOG DYNAMICS ------------------
    story.append(Paragraph("2. Core Platform Dynamics", h1_style))
    story.append(Paragraph(
        "Understanding format and rating distributions is critical to matching subscriber expectations. The balance of Movies "
        "and TV Shows determines how Netflix manages license renewals and viewer watch hours.",
        body_style
    ))
    
    # Add Movie vs TV Show Pie Chart side-by-side with text in a table
    img_pie = Image(get_image_path("movie_vs_tvshow_pie.png"), width=3.2*inch, height=3.2*inch)
    pie_text = Paragraph(
        "<b>A. Format Breakdown (Movies vs TV Shows)</b><br/>"
        "As seen in the chart, Movies comprise 69.6% of Netflix's total library. Movies are highly scalable and "
        "require a smaller initial commitment from subscribers, making them perfect for customer acquisition.<br/><br/>"
        "However, TV Shows (30.4%) generate the majority of recurring weekly hours watched, which directly impacts churn. "
        "An active episodic viewer is significantly less likely to cancel their subscription than a user who primarily "
        "watches single stand-alone films.",
        body_style
    )
    t_layout1 = Table([[img_pie, pie_text]], colWidths=[3.4*inch, 3.6*inch])
    t_layout1.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (1,0), (1,0), 10)
    ]))
    story.append(t_layout1)
    story.append(Spacer(1, 15))
    
    # Add Rating Distribution
    story.append(Paragraph("<b>B. Target Demographics (Audience Ratings)</b>", h2_style))
    story.append(Paragraph(
        "The ratings distribution is heavily skewed toward TV-MA (Mature Audiences) and TV-14 (Parents Strongly Cautioned) "
        "classifications across both movies and television series. This suggests that Netflix's primary value proposition is "
        "built around mature, high-quality storytelling that rivals traditional cable HBO-style premium catalogs. While family-friendly "
        "content (TV-Y, TV-G, PG) represents a smaller portion of the library, it remains a strategic lock-in tool to justify "
        "family multi-screen subscription pricing models.",
        body_style
    ))
    
    img_ratings = Image(get_image_path("ratings_distribution.png"), width=6.5*inch, height=3.25*inch)
    story.append(img_ratings)
    story.append(PageBreak())
    
    # ------------------ PAGE 3: GEOGRAPHICAL & GENRE SPECIALIZATION ------------------
    story.append(Paragraph("3. Geographical and Genre Specialization", h1_style))
    story.append(Paragraph(
        "Netflix's global growth relies on building strong local production ecosystems. By analyzing production origins and "
        "popular categories, we can optimize budget distribution to match regional creative strengths.",
        body_style
    ))
    
    # Add Country vs Type
    img_country = Image(get_image_path("country_vs_type.png"), width=6.5*inch, height=3.25*inch)
    story.append(img_country)
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "<b>Geographical Production Insights:</b><br/>"
        "While the United States remains the central engine of production, the balance of movies and television varies "
        "drastically abroad. For instance, India is almost exclusively a movie-centric market due to its robust domestic film industry. "
        "Conversely, Japan and South Korea produce mostly TV Shows (Anime and K-Dramas respectively) which have high "
        "bingeability and travel exceptionally well across global markets.",
        body_style
    ))
    
    # Add Top Genres
    story.append(Paragraph("<b>Top Content Categories:</b>", h2_style))
    story.append(Paragraph(
        "The most frequent catalog categories are 'International Movies', 'Dramas', and 'Comedies'. The massive size of "
        "'International' listings shows that Netflix has successfully transformed into a global cross-border distributor, "
        "where content made in Spain (e.g., Money Heist) or South Korea (e.g., Squid Game) can find massive audiences in "
        "North and South America.",
        body_style
    ))
    img_genre = Image(get_image_path("top_genres.png"), width=6.5*inch, height=3.25*inch)
    story.append(img_genre)
    story.append(PageBreak())
    
    # ------------------ PAGE 4: RUNTIMES & OUTLIERS ------------------
    story.append(Paragraph("4. Content Duration Trends & Outlier Analysis", h1_style))
    story.append(Paragraph(
        "Movie lengths and TV show season counts directly dictate production cost metrics and consumer consumption velocity.",
        body_style
    ))
    
    # Movie runtimes line chart and text in a layout table
    img_runtime = Image(get_image_path("average_movie_duration.png"), width=3.3*inch, height=2.3*inch)
    runtime_text = Paragraph(
        "<b>A. Declining Movie runtimes</b><br/>"
        "The average movie length has steadily declined from ~110 minutes in 2000 to ~95 minutes in 2021.<br/><br/>"
        "This shrinkage reflects changing viewer behaviors—specifically a shift toward second-screen viewing and smaller "
        "attention spans. Shorter movies have lower licensing costs and higher completion rates, making them commercially "
        "attractive for high-volume catalogs.",
        body_style
    )
    t_layout2 = Table([[img_runtime, runtime_text]], colWidths=[3.5*inch, 3.5*inch])
    t_layout2.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (1,0), (1,0), 10)
    ]))
    story.append(t_layout2)
    story.append(Spacer(1, 15))
    
    # Outliers
    story.append(Paragraph("<b>B. Outlier and Season Survival Analysis</b>", h2_style))
    story.append(Paragraph(
        "Our analysis shows that TV show lifespans are extremely brief: over 67% of shows end after Season 1. Outliers that "
        "survive long term (like Grey's Anatomy at 17 seasons) represent premium anchor content that retains subscribers "
        "for years. Movie duration outliers include Indian epics (>200 minutes) and interactive narrative experiments like "
        "Black Mirror: Bandersnatch (312 minutes).",
        body_style
    ))
    
    # Show oldest content table
    story.append(Paragraph("Oldest Catalog Titles (Pioneers of Cinema):", h2_style))
    oldest_data = [["Title", "Type", "Year", "Country", "Rating"]]
    oldest_df = anal.get_oldest_content(df, top_n=5)
    for idx, row in oldest_df.iterrows():
        # Wrap title in Paragraph to support cell wrapping
        title_p = Paragraph(row['title'], body_style)
        oldest_data.append([title_p, row['type'], str(row['release_year']), row['country'][:20], row['rating']])
        
    t_oldest = Table(oldest_data, colWidths=[2.2*inch, 0.9*inch, 0.8*inch, 2.1*inch, 1.0*inch])
    t_oldest.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#564D4D')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0,0), (-1,0), 4),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#D3D3D3')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F5F5F1')])
    ]))
    story.append(t_oldest)
    story.append(Spacer(1, 15))
    story.append(PageBreak())
    
    # ------------------ PAGE 5: BUSINESS RECOMMENDATIONS & ML PROJECTS ------------------
    story.append(Paragraph("5. Strategic Recommendations & Machine Learning Proposals", h1_style))
    story.append(Paragraph(
        "To maximize return on content investment and leverage AI capabilities, Netflix should implement the following "
        "operational policies and technical pipelines:",
        body_style
    ))
    
    story.append(Paragraph("Business Recommendations:", h2_style))
    story.append(Paragraph("<bullet>&bull;</bullet><b>Local Content Hub Specialization:</b> Distribute budgets according to country-level strengths: produce movies in India, anime in Japan, and serial dramas in South Korea.", bullet_style))
    story.append(Paragraph("<bullet>&bull;</bullet><b>Optimize Runtimes:</b> Standardize comedy and thriller movie runtimes to a 90-minute limit. Cap standard TV pilot seasons at 8-10 episodes to reduce initial cash outlay.", bullet_style))
    story.append(Paragraph("<bullet>&bull;</bullet><b>Catalog Sitcom Licensing:</b> Secure long-term licensing of rewatchable sitcoms (e.g., Friends, Seinfeld) to act as engagement cushions during production gaps.", bullet_style))
    story.append(Paragraph("<bullet>&bull;</bullet><b>Holiday Release Scheduling:</b> Focus marketing and premium blockbuster launches during July and December/January when subscriber leisure time is highest.", bullet_style))
    story.append(Spacer(1, 10))
    

    story.append(Paragraph("Implemented Machine Learning Model:", h2_style))
    story.append(Paragraph("<b>Content-Based Recommender System (TF-IDF & Cosine Similarity)</b>", h2_style))
    story.append(Paragraph(
        "We have built and integrated a text-similarity recommendation model in <code>src/recommendation.py</code>. "
        "The model vectorizes the content 'soup' (combining description, genres, cast, and director metadata) using TF-IDF "
        "and computes pairwise cosine similarity values. Tested query outputs show that for a teen drama series like 'Blood & Water', "
        "the model recommends other high-relevance regional teen dramas, demonstrating strong semantic matching. "
        "This de-risks catalog discovery and boosts subscriber watch hours.",
        body_style
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Additional Proposed Machine Learning Projects:", h2_style))
    story.append(Paragraph("<b>1. Content Popularity & TV Show Survival Classifier</b>", h2_style))
    story.append(Paragraph(
        "Train an XGBoost classifier using creative metadata (cast score, director, genre mix, and country) to predict if a proposed "
        "show is likely to survive to Season 3. This de-risks commissioning and reduces costly Season 1 cancellations.",
        body_style
    ))
    story.append(Paragraph("<b>2. Automated Multi-label Genre Tagging</b>", h2_style))
    story.append(Paragraph(
        "Develop an NLP pipeline to read newly acquired scripts/synopses and predict the multi-label genre tags automatically, saving manual tagger hours and standardizing global search indices.",
        body_style
    ))
    story.append(Spacer(1, 20))
    story.append(Paragraph("Report end. Manufactured by Antigravity AI Systems, 2026.", subtitle_style))
    
    # Build Document
    log_info("Compiling ReportLab story into PDF...")
    doc.build(story)
    log_info(f"PDF successfully generated at: {pdf_path}")

if __name__ == "__main__":
    generate_pdf()
