FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

ENV PORT=7860

EXPOSE 7860

CMD streamlit run app.py --server.port=$PORT --server.address=0.0.0.0 --server.headless=true