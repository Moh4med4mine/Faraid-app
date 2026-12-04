import streamlit as st
from fractions import Fraction

st.set_page_config(page_title="Calculateur Fara'id", page_icon="🕌")
st.title("Calculateur d'Héritage Islamique")

montant = st.number_input("Montant total de l'héritage (€)", min_value=0.0, value=100000.0)
mari = st.checkbox("Mari (Époux)")
epouses = st.number_input("Nombre d'épouses", min_value=0, max_value=4, value=0)
fils = st.number_input("Nombre de fils", min_value=0, value=0)
filles = st.number_input("Nombre de filles", min_value=0, value=0)
mere = st.checkbox("Mère")
pere = st.checkbox("Père")

if st.button("Calculer la répartition"):
    parts = {}
    enfants = fils + filles > 0
    
    if mari:
        parts['Mari'] = Fraction(1, 4) if enfants else Fraction(1, 2)
    if epouses > 0:
        part_epouse = Fraction(1, 8) if enfants else Fraction(1, 4)
        parts['Épouses'] = part_epouse
    if mere:
        parts['Mère'] = Fraction(1, 6) if enfants else Fraction(1, 3)
    if pere:
        parts['Père'] = Fraction(1, 6) if enfants else Fraction(0)

    if enfants:
        somme_fard = sum(parts.values())
        reste = 1 - somme_fard
        
        if fils > 0:
            parts['Fils'] = reste * Fraction(2 * fils, 2 * fils + filles)
            if filles > 0:
                parts['Filles'] = reste * Fraction(filles, 2 * fils + filles)
        elif filles > 0:
            if filles == 1:
                parts['Filles'] = Fraction(1, 2)
            elif filles >= 2:
                parts['Filles'] = Fraction(2, 3)
            reste = 1 - sum(parts.values())
            if pere:
                parts['Père'] = parts.get('Père', 0) + reste

    total_parts = sum(parts.values())
    if total_parts > 1:
        parts = {k: v / total_parts for k, v in parts.items()}
    
    st.write("### Répartition")
    for heritier, fraction in parts.items():
        if fraction > 0:
            montant_part = float(fraction * montant)
            st.write(f"**{heritier}** : {fraction} (soit {montant_part:,.2f} €)")
