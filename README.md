# AI Readiness & Impact

**[Tester la démonstration en ligne](https://ai-readiness-impact.streamlit.app/)** — accès public, sans installation ni création de compte.

**Du besoin métier au pilote IA responsable.** Initiative personnelle consacrée à la transformation numérique, à l'adoption de l'IA et au numérique responsable. Ce prototype aide les PME à explorer leur maturité, à identifier leurs besoins métiers et à préparer un pilote encadré.

![Tableau de bord du prototype](portfolio/01_tableau_de_bord.jpg)

[Rapport fictif de démonstration](portfolio/diagnostic_comptoir_azur.pdf)

## Ce que montre le projet

Un parcours complet de cadrage : recueillir les besoins, rendre les hypothèses explicites, prioriser des usages, identifier les prérequis, coordonner les acteurs et préparer une décision à 90 jours. L'application utilise des règles déterministes et un catalogue métier : elle n'exécute pas de modèle d'IA.

- Questionnaire français : secteur, effectif, tâches répétitives et cinq dimensions de maturité.
- Score transparent sur 100 et tableau de bord Plotly.
- Cas d'usage filtrés par secteur et besoins, avec notes de priorité modifiables.
- Feuille de route avec responsables, livrables et jalons de poursuite ou d'arrêt.
- Repères RGPD, confidentialité, supervision humaine et sobriété.
- Rapport PDF généré en mémoire à partir des réponses et notes courantes.
- Trois entreprises fictives : Atelier Boréal (industrie), Comptoir Azur (commerce), Studio Sillage (services).

## Installation locale

Python 3.10 ou plus récent et Git. Aucun abonnement ni clé API. Internet est nécessaire pour installer les paquets ; le diagnostic fonctionne ensuite localement.

```powershell
cd AI_Readiness_Impact
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py --server.address=127.0.0.1
```

Ouvrir http://localhost:8501. Sous macOS/Linux, remplacer `.venv\Scripts\python` par `.venv/bin/python`. Arrêter le serveur avec Ctrl+C. La commande locale limite l'écoute à 127.0.0.1 ; lancer depuis la racine du projet pour charger `.streamlit/config.toml`. L'adresse n'est pas imposée dans le fichier de configuration afin de laisser l'hébergeur configurer son serveur.

Pour reproduire exactement les versions vérifiées, utiliser `requirements-lock.txt` à la place de `requirements.txt` dans un environnement Python 3.10 compatible. Les dépendances directes restent lisibles dans `requirements.txt`.

## Démonstration

Choisir Comptoir Azur dans la barre latérale, puis ouvrir le questionnaire. Parcourir Maturité, Priorisation et Feuille de route. Modifier une note dans le tableau pour voir le classement évoluer. Choisir la piste à retenir, puis télécharger le PDF dans « IA responsable & rapport ».

Les autres profils illustrent des niveaux contrastés. Aucun besoin sélectionné entraîne un message de découverte, sans recommandation forcée. L'effectif contextualise le projet sans pénaliser une petite entreprise.

La démonstration est hébergée gratuitement sur Streamlit Community Cloud. Un délai de démarrage peut être nécessaire après une période d'inactivité. Les réponses ne sont pas conservées entre les sessions ; télécharger le rapport avant de quitter.

## Méthodologie v1

Chaque dimension est évaluée sur une échelle descriptive de 0 à 4 : les libellés complets figurent dans `core/scoring.py` et dans le questionnaire.

| Dimension | Poids |
|---|---:|
| Outils numériques | 20 % |
| Processus documentés | 15 % |
| Données disponibles | 25 % |
| Compétences internes | 20 % |
| Gouvernance | 20 % |

**Score = somme(niveau / 4 × poids).** Les données pèsent davantage car elles conditionnent de nombreux pilotes. Les autres poids sont des choix pédagogiques, sans validation empirique. Moins de 40 : fondations à construire ; de 40 à moins de 70 : structuration ; à partir de 70 : expérimentation encadrée. Même un score élevé ne constitue pas un feu vert de déploiement.

La priorité repose sur quatre notes de 1 à 5 : valeur métier attendue (V), faisabilité (F), coût relatif (C), risque (R).

`Priorité = 100/4 × [0,35(V−1) + 0,30(F−1) + 0,15(5−C) + 0,20(5−R)]`

1 signifie faible, 3 moyen, 5 élevé. Les valeurs 2 et 4 sont intermédiaires. Le coût représente l'effort relatif d'intégration et d'exploitation, jamais un devis. Les notes initiales sont des hypothèses fictives à discuter avec les métiers. La faisabilité baisse d'un point si les données sont sous 2/4 et d'un autre si les compétences sont sous 2/4 (plancher 1). Le risque augmente d'un point si la gouvernance est sous 2/4 (plafond 5). L'utilisateur peut ajuster ces hypothèses. Les ex aequo conservent l'ordre du catalogue et n'impliquent pas une supériorité.

Les données ou la gouvernance sous 2/4 imposent une phase de préparation. Un risque de 4 ou 5/5 requiert une revue spécifique. Le classement propose un sujet d'atelier, pas une autorisation de projet. Le premier mois adapte la préparation à la qualité des données ; les responsables et jalons restent des suggestions à personnaliser.

## Données, responsabilité et limites

Toutes les entreprises et situations sont fictives. Ne saisir aucune donnée réelle. Les réponses restent dans la session Streamlit ; aucun fichier de diagnostic n'est conservé automatiquement. Le téléchargement est déclenché par l'utilisateur. Aucune API d'IA, aucun compte ni télémétrie Streamlit volontaire (`gatherUsageStats=false`). Il ne s'agit pas d'une application durcie pour une exposition publique.

Les scores sont auto-déclaratifs, non certifiés et non comparables à un benchmark sectoriel. Le catalogue est volontairement restreint. Aucun gain financier, taux de performance ou réduction carbone n'est mesuré ou inventé. Les indicateurs suggérés sont à mesurer avant/après un pilote avec une référence définie. La conformité réelle nécessite une analyse du contexte et des compétences appropriées.

Référence de cadrage consultée le 1 décembre 2026 : [CNIL — IA : comment se mettre en conformité ?](https://www.cnil.fr/fr/ia-comment-se-mettre-en-conformite). Les propositions de sobriété sont des choix de conception du prototype, sans certification environnementale.

## Structure

```text
app.py                    Interface et graphiques
core/scoring.py           Scoring et validation des entrées
core/catalog.py           Profils fictifs et catalogue métier
core/recommendations.py   Garde-fous et feuille de route
core/report.py            Export ReportLab
tests/                    Tests du moteur, de l'app et du PDF
scripts/generate_demo.py  Régénération du rapport exemple
portfolio/                Rapport fictif et captures de démonstration
```

## Vérification et rapport

```powershell
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python -m pytest -q
.venv\Scripts\python scripts/generate_demo.py
```

Les tests vérifient les bornes, entrées invalides, pondérations, monotonie, pénalités, parcours des trois profils, absence de besoin et contenu du PDF. Le contrôle visuel des graphiques et de la mise en page complète ces tests. Voir `portfolio/VALIDATION.md` pour les vérifications réalisées.

## Git et GitHub

Les environnements Python, fichiers privés et secrets sont exclus du dépôt. Pour contribuer depuis votre copie du dépôt :

```powershell
git add .
git commit -m "Décrit la modification"
git push
```

Les tests automatisés sont exécutés sur GitHub Actions à chaque publication de code. Ne pas ajouter de données réelles d'entreprise.

## Évolutions possibles

Valider le barème en ateliers PME, enrichir les secteurs, tester l'accessibilité avec des utilisateurs, ajouter un suivi de pilote et une comparaison à des solutions sans IA. Ces étapes doivent précéder toute prétention d'audit ou de retour sur investissement.
