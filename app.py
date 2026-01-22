import streamlit as st

st.title("🚀 Ma première app Streamlit")
st.write("Si tu vois ceci, Streamlit fonctionne correctement 🎉")

name = st.text_input("Entre ton nom")

if name:
    st.success(f"Bienvenue {name} 👋")
