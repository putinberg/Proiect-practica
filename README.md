# Generare imagini cu DALL·E

Aplicație web creată cu **Streamlit** și API-ul OpenAI pentru a genera imagini pe baza unui prompt text.

## Cum rulezi local
1. Instalează dependențele:
   ```bash
   pip install -r requirements.txt
   ```
2. Setează cheia API:
   ```bash
   export OPENAI_API_KEY="cheia_ta"
   ```
3. Rulează aplicația:
   ```bash
   streamlit run app.py
   ```

## Publicare pe Streamlit Cloud
1. Încarcă proiectul pe GitHub.
2. Conectează contul GitHub la [https://share.streamlit.io](https://share.streamlit.io).
3. Adaugă cheia `OPENAI_API_KEY` în **Settings → Secrets**.
4. Publică aplicația.

## Costuri
- 512×512: **0,020 USD** / imagine  
- 1024×1024: **0,040 USD** / imagine

## Limitări
- Respectarea politicilor de conținut OpenAI
- Timp mediu de răspuns: 5–10 secunde
