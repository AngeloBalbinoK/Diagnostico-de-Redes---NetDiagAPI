# NetDiag-API

API em Python com FastAPI para diagnostico de rede em camadas (DNS, TCP e HTTP/HTTPS), com historico em SQLite3 puro e empacotamento em Docker.

URL online e Swagger: https://networkdiagnostics-api.onrender.com/docs
Repositorio: https://github.com/AngeloBalbinoK/Diagnostico-de-Redes---NetDiagAPI

## O que e o projeto

O NetDiag-API verifica um host em etapas para mostrar onde ocorre falha ou lentidao:
1. Resolucao DNS: resolve o dominio com socket.gethostbyname e mede dns_ms.
2. Conexao TCP: tenta abrir socket na porta informada (padrao 443) e retorna tcp_open.
3. Requisicao HTTP/HTTPS: consulta o endereco com requests e registra http_status, http_latency_ms e status (UP, DEGRADED ou DOWN).
4. Historico: salva cada execucao na tabela checks do arquivo netdiag.db usando sqlite3 nativo, sem ORM.

## Tecnologias

- Python 3.12
- FastAPI e Uvicorn
- requests
- socket e sqlite3
- Docker
- Render

## Endpoints

- GET / : informacoes basicas e links das rotas
- GET /health : estado do servico e timestamp_utc
- GET /check?host=google.com&port=443 : executa o diagnostico e salva no historico
- GET /history?limit=20 : lista os ultimos registros (limite de 1 a 100)

## Como rodar o projeto

### Com Docker

Entre na pasta do projeto:

cd ~/Documentos/NetworkDiagnotics-API

Construa a imagem:

docker build -t netdiag-api .

Suba o container:

docker run --rm -p 8000:8000 netdiag-api


Acesse http://localhost:8000/docs

### Localmente com Python

Na pasta do projeto, crie e ative o ambiente virtual:

python3 -m venv .venv
source .venv/bin/activate

Instale as dependencias:

pip install -r requirements.txt

Inicie o servidor:

uvicorn main:app --reload

Acesse http://127.0.0.1:8000/docs

## Deploy no Render

O servico roda como Web Service via Dockerfile na branch main com health check em /health. No plano gratuito, o disco e eferemo e a instancia hiberna por inatividade, entao o arquivo netdiag.db pode ser reiniciado entre ciclos.
