"""Barème exploratoire v1 : aucune calibration statistique ni certification."""
DIMENSIONS = {
    "numerique": ("Outils numériques", 20),
    "processus": ("Processus documentés", 15),
    "donnees": ("Données disponibles", 25),
    "competences": ("Compétences internes", 20),
    "gouvernance": ("Gouvernance", 20),
}
LEVELS = {
    "numerique": ["Papier dominant", "Fichiers isolés", "Outils partagés", "Outils intégrés", "Outils pilotés et maintenus"],
    "processus": ["Non décrits", "Pratiques informelles", "Étapes décrites", "Responsables et indicateurs", "Amélioration continue"],
    "donnees": ["Absentes", "Dispersées et peu fiables", "Accessibles, à nettoyer", "Structurées et contrôlées", "Qualité et accès suivis"],
    "competences": ["Aucune sensibilisation", "Découverte individuelle", "Référent identifié", "Équipe formée", "Compétences et formation suivies"],
    "gouvernance": ["Aucun cadre", "Consignes informelles", "Responsable désigné", "Charte et validations", "Risques et incidents suivis"],
}

def score(answers):
    """Somme des niveaux / 4 × poids. Refuse les réponses manquantes ou invalides."""
    rows = []
    for key, (label, weight) in DIMENSIONS.items():
        value = answers.get(key)
        if type(value) is not int or not 0 <= value <= 4:
            raise ValueError(f"{key} doit être un entier de 0 à 4")
        rows.append({"Dimension": label, "Niveau": value, "Poids": weight,
                     "Contribution": value / 4 * weight})
    total = round(sum(row["Contribution"] for row in rows), 2)
    label = "Fondations à construire" if total < 40 else "Structuration en cours" if total < 70 else "Expérimentation encadrée"
    return total, label, rows

def priority(value, feasibility, cost, risk):
    """Notes 1-5 : valeur/faisabilité croissantes, coût/risque pénalisants."""
    for item in (value, feasibility, cost, risk):
        if type(item) not in (int, float) or not 1 <= item <= 5:
            raise ValueError("Les quatre notes doivent être comprises entre 1 et 5")
    return round(100 * (.35 * (value - 1) + .30 * (feasibility - 1)
                        + .15 * (5 - cost) + .20 * (5 - risk)) / 4, 1)
