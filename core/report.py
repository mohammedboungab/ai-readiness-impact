"""Rapport PDF en mémoire : aucune conservation automatique des réponses."""
from io import BytesIO
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from core.scoring import score
from core.recommendations import GUARDRAILS, SOURCE, roadmap

def build_pdf(name, profile, cases, chosen):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=(595, 842), rightMargin=44, leftMargin=44, topMargin=46, bottomMargin=44)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="BodyFR", fontName="Helvetica", fontSize=10, leading=15, spaceAfter=9, textColor=colors.HexColor("#16263D")))
    styles["Title"].textColor = colors.HexColor("#087F8C")
    def p(text, style="BodyFR"):
        return Paragraph(escape(str(text)), styles[style])
    story = []
    def add(text, style="BodyFR"):
        story.append(p(text, style))
    def table(data, widths):
        t = Table([[p(c) for c in row] for row in data], colWidths=widths, repeatRows=1, hAlign="LEFT")
        t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#E3F1F1")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("BOTTOMPADDING", (0,0), (-1,-1), 8), ("TOPPADDING", (0,0), (-1,-1), 8), ("LINEBELOW", (0,0), (-1,-1), .3, colors.HexColor("#DCE3EA"))]))
        story.append(t)
    total, label, details = score(profile)
    add("AI Readiness & Impact", "Title")
    add("DIAGNOSTIC EXPLORATOIRE • SIMULATION FICTIVE")
    add(name, "Heading1")
    add(f"{profile['sector']} | {profile['staff']} salariés fictifs | Méthodologie v1")
    add(f"{total:g}/100 - {label}", "Heading1")
    add("Ce score déclaratif aide à préparer un atelier. Il ne constitue ni un audit certifié, ni une validation de conformité, ni une promesse de performance. Initiative personnelle consacrée à la transformation numérique, à l'adoption de l'IA et au numérique responsable.")
    add("1. Comprendre le score", "Heading2")
    table([["Dimension", "Niveau / 4", "Poids", "Points"]] + [[r['Dimension'], r['Niveau'], r['Poids'], f"{r['Contribution']:g}"] for r in details], [230,90,90,97])
    add("Formule : somme (niveau / 4 × poids). Seuils exploratoires : moins de 40, fondations ; de 40 à moins de 70, structuration ; à partir de 70, expérimentation encadrée. Ces seuils ne lèvent aucun prérequis de sécurité.")
    add("Besoins déclarés : " + (", ".join(profile['tasks']) or "aucun"))
    story.append(PageBreak())
    add("2. Prioriser les besoins métiers", "Heading1")
    add("Notes 1 à 5. Valeur et faisabilité élevées favorisent la priorité ; coût et risque élevés la réduisent. Coût = effort relatif, sans montant en euros. Notes initiales fictives à valider avec les métiers.")
    add("Priorité = 100 / 4 × [0,35 × (valeur - 1) + 0,30 × (faisabilité - 1) + 0,15 × (5 - coût) + 0,20 × (5 - risque)].")
    if cases:
        table([["Cas d'usage", "V / F / C / R", "Priorité / 100"]] + [[r["Cas d'usage"], f"{r['Valeur']} / {r['Faisabilité']} / {r['Coût']} / {r['Risque']}", r["Priorité"]] for r in cases], [290,117,100])
        for r in cases:
            add(r["Cas d'usage"], "Heading3")
            add(f"Prérequis : {r['Prérequis']}. Indicateur à mesurer : {r['Indicateur à mesurer']}.")
    else:
        add("Aucun cas correspondant : conduire un atelier de découverte avant de choisir une solution.")
    add("Une gouvernance ou des données inférieures à 2/4 impose une phase de préparation avant le pilote. Un risque de 4 ou 5/5 exige une revue dédiée, quelle que soit la priorité.")
    story.append(PageBreak())
    add("3. Feuille de route sur 90 jours", "Heading1")
    add("Piste retenue : " + chosen)
    for period, title, owner, actions, gate in roadmap(profile, chosen):
        add(f"{period} | {title}", "Heading2")
        add("Responsables : " + owner)
        add(actions)
        add(gate)
    story.append(PageBreak())
    add("4. Conditions d'un projet responsable", "Heading1")
    for title, body in GUARDRAILS:
        add(title, "Heading2")
        add(body)
    add("Référence de cadrage", "Heading2")
    add("CNIL - IA : comment se mettre en conformité ? Source consultée le 1 décembre 2026. Vérifier les règles applicables au cas réel avec les personnes compétentes.")
    add(SOURCE)
    add("Limites du prototype", "Heading2")
    add("Questionnaire court et auto-déclaratif ; pondérations non validées empiriquement ; catalogue limité à trois secteurs ; absence d'analyse juridique individualisée et de calcul de retour sur investissement. Aucun modèle d'IA n'est exécuté. Les indicateurs proposés restent à mesurer lors d'un pilote.")
    def footer(canvas, document):
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#52647A"))
        canvas.drawString(44, 25, "AI Readiness & Impact | Projet personnel | Données fictives")
        canvas.drawRightString(551, 25, str(document.page))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return buffer.getvalue()
