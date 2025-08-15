import streamlit as st  # pyright: ignore[reportMissingImports]
import os
import openai  # pyright: ignore[reportMissingImports]

# Citește cheia API din variabilele de mediu (o vei seta în Streamlit Cloud)
openai.api_key = os.getenv("OPENAI_API_KEY")

if not openai.api_key:
    st.error("Cheia API OpenAI nu este setată. Asigură-te că ai configurat variabila de mediu `OPENAI_API_KEY`.")

st.set_page_config(page_title="Generare imagini DALL·E", page_icon="🎨")

st.title("🎨 Generare de imagini cu DALL·E")
st.write("Introduceți un prompt și apăsați **Generează** pentru a crea o imagine.")

prompt = st.text_area(
    "Prompt pentru imagine",
    "O pisică astronaut pe Lună, stil pictură în ulei"
)

if st.button("Generează"):
    if not prompt.strip():
        st.warning("Te rog introdu un prompt.")
    else:
        with st.spinner("Se generează imaginea..."):
            try:
                # Generare imagine cu DALL·E
                response = openai.Image.create(
                    prompt=prompt,
                    n=1,  # Numărul de imagini generate
                    size="512x512"
                )
                image_url = response['data'][0]['url']
                st.image(image_url, caption="Imagine generată")
                st.markdown(f"[🔗 Descarcă imaginea]({image_url})")

            except Exception as e:  # Catch all exceptions
                st.error(f"A apărut o eroare: {e}")

# To run the app, execute the following command in the terminal:
# streamlit run app.py
