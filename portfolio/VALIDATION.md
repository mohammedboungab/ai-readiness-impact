# Vérification du prototype

## Tests automatisés

La suite comprend 31 tests : calcul pondéré, bornes et seuils exacts, validation des entrées, monotonie, adaptation des cas d'usage, trois scénarios Streamlit, modification du questionnaire, absence de besoin sélectionné et contenu du rapport PDF.

La suite passe sur Python 3.10 sous Windows. GitHub Actions exécute également les tests sur Python 3.12 sous Linux. Consulter l'onglet Actions du dépôt pour le résultat de la dernière révision.

## Contrôle visuel

Les quatre onglets, les graphiques et le téléchargement PDF ont été contrôlés dans un navigateur. Les captures correspondent aux scénarios fictifs. Les quatre pages du rapport de démonstration ont été rendues puis inspectées : accents, tableaux et pagination lisibles.

## Limites de validation

Ces contrôles ne constituent pas un audit de sécurité, de conformité ou d'accessibilité. Les tableaux larges sont défilants horizontalement sur les fenêtres étroites. Le barème est exploratoire et ne repose pas sur une calibration statistique.
