"""Interface locale de diagnostic exploratoire, entièrement fondée sur des règles."""
from copy import deepcopy
import pandas as pd
import plotly.express as px
import streamlit as st
from core.catalog import PROFILES, TASKS, CATALOG, use_cases
from core.scoring import DIMENSIONS, LEVELS, score, priority
from core.recommendations import GUARDRAILS, SOURCE, roadmap
from core.report import build_pdf

st.set_page_config(page_title="AI Readiness & Impact", page_icon="◈", layout="wide")
st.markdown("""<style>
.block-container {max-width:1280px;padding-top:4rem;}
[data-testid="stToolbar"] {display:none;}
[data-testid="stElementToolbar"] {display:none;}
h1 {letter-spacing:-1.6px;} h2 {letter-spacing:-.6px;}
[data-testid="stMetric"] {background:white;border:1px solid #E1E8EF;border-radius:14px;padding:18px;}
.eyebrow {color:#087F8C;font-weight:700;letter-spacing:2px;font-size:12px;}
.intro {color:#52647A;font-size:18px;max-width:850px;}
</style>""", unsafe_allow_html=True)
with st.sidebar:
    st.markdown("### ◈ AI Readiness\n& Impact")
    st.caption("DU BESOIN MÉTIER AU PILOTE RESPONSABLE")
    demo = st.selectbox("Entreprise fictive", list(PROFILES))
    st.info("Simulation uniquement. Ne saisissez aucune donnée réelle d'entreprise.")
    st.markdown("**Parcours**\n\n1. Qualifier les besoins\n2. Comprendre la maturité\n3. Prioriser et cadrer\n4. Décider sous 90 jours")
    st.caption("Initiative personnelle\n\nTransformation numérique et IA responsable • Méthode v1")

st.markdown('<div class="eyebrow">DIAGNOSTIC EXPLORATOIRE / PME</div>', unsafe_allow_html=True)
st.title("AI Readiness & Impact")
st.markdown('<p class="intro">Identifier les bons usages de l’IA, préparer les équipes et construire une trajectoire responsable.</p>', unsafe_allow_html=True)
profile = deepcopy(PROFILES[demo])
with st.expander("01 · Questionnaire — adapter la simulation", expanded=False):
    st.caption("Les modifications recalculent immédiatement les résultats. Les niveaux vont de 0 à 4 ; choisissez la description la plus proche du scénario fictif.")
    left, right = st.columns(2)
    profile['sector'] = left.selectbox("Secteur d'activité", list(CATALOG), index=list(CATALOG).index(profile['sector']), key=f"sector_{demo}")
    profile['staff'] = right.number_input("Effectif fictif", 1, 249, profile['staff'], key=f"staff_{demo}")
    profile['tasks'] = st.multiselect("Tâches répétitives à explorer", TASKS, default=profile['tasks'], key=f"tasks_{demo}")
    for key, (label, _) in DIMENSIONS.items():
        profile[key] = st.select_slider(label, options=list(range(5)), value=profile[key], format_func=lambda v, k=key: f"{v} · {LEVELS[k][v]}", key=f"{key}_{demo}")

total, maturity, details = score(profile)
cases = use_cases(profile)
st.subheader(f"{demo} · votre point de départ")
a,b,c = st.columns(3)
a.metric("Maturité indicative", f"{total:g} / 100")
b.metric("Cas d'usage adaptés", len(cases))
c.metric("Horizon de décision", "90 jours")
st.caption(f"{maturity} • {profile['sector']} • {profile['staff']} salariés fictifs. L'effectif contextualise le diagnostic sans modifier le score.")
st.warning("Indicateur exploratoire, non certifié. Aucun gain financier ni résultat opérationnel mesuré n'est annoncé.")
tabs = st.tabs(["Maturité", "Priorisation", "Feuille de route", "IA responsable & rapport"])
with tabs[0]:
    col1,col2 = st.columns([1.2,1])
    df = pd.DataFrame(details)
    fig = px.bar(df, x="Niveau", y="Dimension", orientation="h", range_x=[0,4], color_discrete_sequence=["#087F8C"], text="Niveau")
    fig.update_layout(height=340, margin=dict(l=0,r=20,t=20,b=0), plot_bgcolor="white", paper_bgcolor="rgba(0,0,0,0)", xaxis_title="Niveau déclaré / 4", yaxis_title=None)
    col1.plotly_chart(fig, width="stretch", config={"displayModeBar":False,"locale":"fr"})
    with col2:
        st.markdown("#### Un score que l’on peut expliquer")
        st.write("Chaque niveau est divisé par 4, puis multiplié par son poids. La somme donne le score sur 100.")
        st.dataframe(df, hide_index=True, width="stretch")
        st.caption("< 40 : fondations · 40 à < 70 : structuration · ≥ 70 : expérimentation encadrée. Pondérations et seuils choisis pour le prototype, non validés statistiquement.")
    weakest = min(details, key=lambda r:r['Niveau'])
    st.info(f"Point de départ conseillé : {weakest['Dimension'].lower()}. Confirmer ce besoin en atelier avec les équipes avant de choisir un outil.")

with tabs[1]:
    st.subheader("Prioriser la valeur, vérifier les conditions")
    st.write("Ajustez les quatre notes de 1 à 5 avec le métier. Valeur = utilité attendue ; faisabilité = capacité de mise en œuvre ; coût = effort relatif ; risque = exposition potentielle.")
    st.caption("Faisabilité initiale : -1 si données < 2 et -1 si compétences < 2 (minimum 1). Risque : +1 si gouvernance < 2 (maximum 5). Notes du catalogue fictives, à challenger.")
    if cases:
        edited = st.data_editor(pd.DataFrame(cases), hide_index=True, width="stretch", disabled=["Cas d'usage", "Prérequis", "Indicateur à mesurer"], column_config={key:st.column_config.NumberColumn(key,min_value=1,max_value=5,step=1,required=True) for key in ["Valeur","Faisabilité","Coût","Risque"]}, key=f"matrix_{demo}_{profile['sector']}_{profile['donnees']}_{profile['competences']}_{profile['gouvernance']}_{','.join(profile['tasks'])}")
        edited['Priorité'] = edited.apply(lambda r: priority(int(r['Valeur']),int(r['Faisabilité']),int(r['Coût']),int(r['Risque'])),axis=1)
        edited = edited.sort_values('Priorité',ascending=False,kind='stable')
        cases = edited.to_dict('records')
        fig = px.scatter(edited, x="Faisabilité", y="Valeur", size="Coût", color="Risque", hover_name="Cas d'usage", hover_data=["Priorité"], range_x=[.5,5.5], range_y=[.5,5.5], range_color=[1,5], color_continuous_scale=["#087F8C","#E7A949","#BA4252"], size_max=38)
        fig.add_hline(y=3,line_dash="dot",line_color="#CAD4DF")
        fig.add_vline(x=3,line_dash="dot",line_color="#CAD4DF")
        fig.update_layout(height=340, paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="white",margin=dict(t=10,b=10))
        st.plotly_chart(fig,width="stretch",config={"displayModeBar":False,"locale":"fr"})
        st.caption("Taille = coût relatif ; couleur = risque. Des points peuvent se superposer. Le classement ci-dessous conserve tous les cas.")
        st.dataframe(edited[["Cas d'usage","Priorité","Prérequis","Indicateur à mesurer"]],hide_index=True,width="stretch")
        chosen = st.selectbox("Piste retenue pour la feuille de route", edited["Cas d'usage"].tolist(), key=f"choice_{demo}")
        if any(r['Risque'] >= 4 for r in cases):
            st.warning("Risque élevé : revue spécifique obligatoire avant un pilote, indépendamment du classement.")
    else:
        chosen = "Atelier de découverte des besoins"
        st.info("Aucun cas du catalogue ne correspond aux tâches choisies. Organisez un atelier de découverte ou adaptez le questionnaire.")
    st.caption("Priorité = 100/4 × [0,35(V−1) + 0,30(F−1) + 0,15(5−C) + 0,20(5−R)]. Le score ne vaut pas autorisation de déploiement.")

with tabs[2]:
    st.subheader("90 jours pour prendre une décision éclairée")
    st.write("Piste retenue : **" + chosen + "**")
    if profile['donnees'] < 2 or profile['gouvernance'] < 2:
        st.warning("Préparation prioritaire : fiabiliser les données et définir la gouvernance avant d'engager le pilote.")
    for col, item in zip(st.columns(3), roadmap(profile, chosen)):
        period,title,owner,actions,gate = item
        with col:
            with st.container(border=True):
                st.markdown(f"### {period}\n**{title}**")
                st.caption(owner)
                st.write(actions)
                st.info(gate)

with tabs[3]:
    st.subheader("Des garde-fous dès le cadrage")
    for title,body in GUARDRAILS:
        with st.expander(title, expanded=True):
            st.write(body)
    st.markdown(f"Référence : [CNIL — IA : comment se mettre en conformité ?]({SOURCE}) · consultée le 1 décembre 2026.")
    st.caption("Repères de cadrage à confirmer avec les responsables compétents ; aucune conclusion juridique automatique.")
    st.download_button("Télécharger le diagnostic PDF", build_pdf(demo,profile,cases,chosen), file_name=f"diagnostic_{demo.lower().replace(' ','_')}.pdf", mime="application/pdf", type="primary")
    st.caption("Le PDF reprend les réponses, les notes ajustées et la piste retenue. Génération en mémoire, sans sauvegarde automatique. Aucun appel à un service d'IA ni clé API.")
st.divider()
st.caption("AI Readiness & Impact • Projet de portfolio • Toutes les entreprises et situations présentées sont fictives.")
