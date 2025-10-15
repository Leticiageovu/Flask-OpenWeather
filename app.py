from flask import Flask, render_template, request
import requests
from dotenv import load_dotenv
import os

# Carrega .env
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
print("🔑 API_KEY carregada:", API_KEY)
if not API_KEY:
    print("Atenção: variável OPENWEATHER_API_KEY não encontrada. Crie um arquivo .env com a chave.")

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    clima = None
    erro = None
    if request.method == 'POST':
        cidade = request.form.get('cidade', '').strip()
        if not cidade:
            erro = 'Digite o nome de uma cidade.'
        else:
            params = {
                'q': cidade,
                'appid': API_KEY,
                'units': 'metric',
                'lang': 'pt'
            }
            try:
                resposta = requests.get('https://api.openweathermap.org/data/2.5/weather', params=params, timeout=10)
                resposta.raise_for_status()
                data = resposta.json()

                if data.get('main'):
                    clima = { 
                        'cidade': data.get('name'),
                        'pais': data.get('sys', {}).get('country'),
                        'temp': data['main']['temp'],
                        'sensacao': data['main']['feels_like'],
                        'umidade': data['main']['humidity'],
                        'descricao': data['weather'][0]['description'],
                        'icone': data['weather'][0]['icon']  # <--- aqui
                    }
                else:
                    erro = 'Cidade não encontrada.'
            except requests.exceptions.RequestException as e:
                erro = f'Erro ao consultar a API: {e}'             
    return render_template('index.html', clima=clima, erro=erro)
if __name__ == '__main__':
    app.run(debug=True)
