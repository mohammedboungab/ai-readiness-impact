"""Recommandations de cadrage ; pas de décision juridique automatisée."""
SOURCE = "https://www.cnil.fr/fr/ia-comment-se-mettre-en-conformite"
GUARDRAILS = [
    ("RGPD", "Avant toute donnée personnelle : définir la finalité, examiner la base légale, minimiser les données, fixer une durée de conservation et organiser les droits. Évaluer la nécessité d'une AIPD avec le référent compétent."),
    ("Confidentialité", "Classer les informations, limiter les accès et vérifier les conditions des prestataires. Ne pas transmettre de secret à un outil public sans cadre approuvé."),
    ("Supervision humaine", "Nommer un responsable, relire les sorties, conserver une possibilité de correction et prévoir l'arrêt du pilote en cas d'erreur critique."),
    ("Sobriété numérique", "Comparer d'abord une règle simple à l'IA. Réutiliser les outils existants, limiter volumes et fréquence, suivre les ressources consommées sans annoncer d'économie non mesurée."),
]

def roadmap(profile, chosen):
    weak_data = profile["donnees"] < 2
    return [
        ("J1-30", "Cadrer et préparer", "Chef de projet + référent métier",
         f"Décrire le besoin : {chosen}. " + ("Inventorier et nettoyer les données. " if weak_data else "Vérifier qualité et droits d'accès. ") + "Comparer une solution sans IA, définir la référence initiale et les critères de succès.",
         "Livrable : fiche de cadrage, registre des risques, jeu fictif. Jalon : sponsor valide le périmètre et les critères."),
        ("J31-60", "Tester à petite échelle", "Référent métier + responsable technique",
         "Construire un pilote sur données fictives, former les utilisateurs, mesurer erreurs et temps de traitement face à la référence. Faire valider chaque sortie.",
         "Livrable : protocole et résultats du test. Jalon : absence d'erreur critique et seuils convenus atteints ; sinon corriger ou arrêter."),
        ("J61-90", "Décider et accompagner", "Sponsor + chef de projet + référent protection des données",
         "Revoir les résultats, les coûts constatés et les risques. Préparer support, suivi des incidents et retour arrière. Vérifier les obligations avant toute donnée réelle.",
         "Livrable : bilan et décision documentée. Jalon : poursuivre, ajuster ou arrêter ; aucun déploiement automatique."),
    ]
