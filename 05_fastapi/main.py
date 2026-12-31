from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def confirmando_api():
    return {"mensagem": "API da Obza rodando"}

@app.get('/projeto/{projeto_id}')
def leitura_projeto_api(projeto_id: int):
    return {'id': projeto_id, 'status': 'recebido'}