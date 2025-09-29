
# À vista vs Parcelado — Streamlit

Aplicativo simples para comparar o **preço à vista** com o **valor presente** das parcelas, usando a sua **taxa de oportunidade**.

## Rodar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy no Streamlit Community Cloud
1. Crie um repositório no GitHub e envie estes arquivos (`app.py`, `requirements.txt`, `.streamlit/secrets.toml`).
2. Acesse https://streamlit.io/cloud → **Create app** → conecte seu GitHub → selecione repo/branch/arquivo `app.py` → **Deploy**.
3. Compartilhe a URL gerada (ex.: `https://seu-app.streamlit.app`).

## Como usar
- Informe **preço à vista**, **entrada** (opcional), **nº de parcelas**, **valor da parcela** e **sua taxa** (% a.m. ou % a.a. efetiva).
- O app calcula o **PV das parcelas**, mostra a **recomendação** e a **taxa de indiferença**.
