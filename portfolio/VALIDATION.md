# Vérification du prototype

## Démonstration publique — 1 décembre 2026

Application : https://ai-readiness-impact.streamlit.app/

Déploiement Streamlit Community Cloud avec Python 3.12. Contrôle effectué dans Brave, puis dans une session de navigateur distincte sans authentification à Streamlit : affichage de l'application et téléchargement du PDF accessibles sans compte.

Parcours observés :

- Atelier Boréal : score initial de 33,75/100 ; passage des données de 1 à 4/4, score recalculé à 52,5/100.
- Studio Sillage : 75/100 et trois cas d'usage.
- Comptoir Azur : 61,25/100 et deux cas d'usage ; matrice de priorisation affichée.
- Feuille de route : jalons J1-30, J31-60 et J61-90, responsables et conditions de décision visibles.
- Recommandations : RGPD, confidentialité, supervision humaine et sobriété présentes.
- Téléchargement du rapport Comptoir Azur réussi sans connexion ; PDF de quatre pages relu après téléchargement.

Le lien public figure en tête du README. L'historique publié utilise uniquement l'adresse GitHub noreply. Les documents privés sont exclus du dépôt. Le contrôle automatisé des objets Git et des métadonnées des livrables n'a détecté ni secret courant, ni adresse personnelle, ni chemin utilisateur ; il ne remplace pas un audit de sécurité exhaustif.

## Tests automatisés

La suite comprend 31 tests : calcul pondéré, bornes et seuils exacts, validation des entrées, monotonie, adaptation des cas d'usage, trois scénarios Streamlit, modification du questionnaire, absence de besoin sélectionné et contenu du rapport PDF.

La suite passe sur Python 3.10 sous Windows. GitHub Actions exécute également les tests sur Python 3.12 sous Linux. Consulter l'onglet Actions du dépôt pour le résultat de la dernière révision.

## Contrôle visuel

Les quatre onglets, les graphiques et le téléchargement PDF ont été contrôlés dans un navigateur. Les captures correspondent aux scénarios fictifs. Les quatre pages du rapport de démonstration ont été rendues puis inspectées : accents, tableaux et pagination lisibles.

## Limites de validation

Ces contrôles ne constituent pas un audit de sécurité, de conformité ou d'accessibilité. Les tableaux larges sont défilants horizontalement sur les fenêtres étroites. Le barème est exploratoire et ne repose pas sur une calibration statistique.
