from fastapi import FastAPI, HTTPException
import asyncio 

app = FastAPI()

jogos = {
    "1": {"nome": "The Legend of Zelda", "plataforma": "Switch"},
    "2": {"nome": "Resident Evil Village", "plataforma": "Multi"},
    "3": {"nome": "Mario Kart 8", "plataforma": "Switch"}
}

@app.get("/jogos/{id}")
async def get_jogo(id: str, delay: int = 0):
    if delay > 0:
        await asyncio.sleep(delay) 
    
    if id not in jogos:
        raise HTTPException(status_code=404, detail="Jogo não encontrado")
    return jogos[id]