from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI()

CATALOGO_SERVICE_URL = "http://catalogo-service:8001/jogos/"

@app.get("/colecao/{id}")
async def get_minha_colecao(id: str):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{CATALOGO_SERVICE_URL}{id}", timeout=2.0)
            
            if response.status_code == 404:
                raise HTTPException(status_code=404, detail="Item não existe no catálogo")
            
            return {
                "status": "Item na coleção",
                "dados_catalogo": response.json()
            }
    except httpx.ConnectError:
        raise HTTPException(status_code=503, detail="Serviço de catálogo fora do ar")
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="O catálogo demorou demais para responder")