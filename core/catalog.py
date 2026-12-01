"""Profils et cas d'usage entièrement fictifs ; notes initiales à discuter en atelier."""
TASKS = ["Documents", "Relation client", "Planification", "Qualité"]
PROFILES = {
    "Atelier Boréal": dict(sector="Industrie", staff=42, tasks=["Documents", "Qualité"], numerique=2, processus=2, donnees=1, competences=1, gouvernance=1),
    "Comptoir Azur": dict(sector="Commerce", staff=18, tasks=["Relation client", "Planification"], numerique=3, processus=2, donnees=3, competences=2, gouvernance=2),
    "Studio Sillage": dict(sector="Services", staff=65, tasks=["Documents", "Relation client"], numerique=3, processus=3, donnees=3, competences=3, gouvernance=3),
}
# titre, tâche, valeur, faisabilité, coût, risque, prérequis, indicateur
CATALOG = {
    "Industrie": [
        ("Extraire les bons de commande", "Documents", 4, 4, 2, 2, "Documents types et validation des champs", "Taux de champs corrigés"),
        ("Assister l'analyse des non-conformités", "Qualité", 4, 3, 3, 3, "Historique qualité annoté", "Pertinence des pistes validée par le responsable qualité"),
        ("Aider à planifier la production", "Planification", 4, 2, 4, 3, "Contraintes et historiques fiables", "Écarts au planning observés"),
    ],
    "Commerce": [
        ("Préparer les réponses clients", "Relation client", 4, 4, 2, 3, "FAQ validée, relecture avant envoi", "Taux de réponses corrigées"),
        ("Explorer la prévision des stocks", "Planification", 4, 3, 3, 3, "Historique des ventes et saisonnalité", "Erreur de prévision face à une référence simple"),
        ("Extraire les factures fournisseurs", "Documents", 3, 4, 2, 2, "Factures fictives et règles de contrôle", "Taux de champs corrigés"),
    ],
    "Services": [
        ("Rechercher dans les procédures internes", "Documents", 4, 4, 2, 2, "Corpus à jour et droits d'accès", "Taux de réponses sourcées et exactes"),
        ("Préparer des comptes rendus", "Documents", 3, 4, 2, 3, "Notes fictives et validation humaine", "Taux de corrections après relecture"),
        ("Orienter les demandes clients", "Relation client", 4, 3, 3, 3, "Catégories et exemples validés", "Taux d'orientation correcte"),
    ],
}

def use_cases(profile):
    """Filtre par secteur et besoins ; ajuste la faisabilité aux prérequis internes."""
    rows = []
    for title, task, value, feasibility, cost, risk, prerequisite, metric in CATALOG[profile["sector"]]:
        if task not in profile["tasks"]:
            continue
        penalty = int(profile["donnees"] < 2) + int(profile["competences"] < 2)
        rows.append({"Cas d'usage": title, "Valeur": value, "Faisabilité": max(1, feasibility - penalty),
                     "Coût": cost, "Risque": min(5, risk + int(profile["gouvernance"] < 2)),
                     "Prérequis": prerequisite, "Indicateur à mesurer": metric})
    return rows
