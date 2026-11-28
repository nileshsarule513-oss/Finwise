# FinWise AI
Educational Streamlit finance assistant with TF-IDF retrieval and optional Gemini generation. knowledge.json is a small original educational dataset, not a verified regulatory corpus.

## Deploy
Upload the extracted files to a GitHub repository, including the .streamlit directory. At https://share.streamlit.io select the repository, main branch and app.py. Choose Python 3.11. In Advanced settings > Secrets paste the contents of .streamlit/secrets.example.toml with your actual key and an available Gemini model. Never commit the actual key.

## Local
pip install -r requirements.txt
streamlit run app.py

Calculators work without Gemini. Projections are illustrative, not financial advice. Do not enter sensitive financial identifiers into the chat. No ChromaDB or external dataset is required.
