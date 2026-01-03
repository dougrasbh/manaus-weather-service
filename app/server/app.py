from fastapi import FastAPI, HTTPException
from app.server.controllers.main_dashboard_controller import get_main_dashboard_data

app = FastAPI()

@app.get(
    "/dashboard",
    tags=["Dashboard"],
    summary="Retorna dados do dashboard principal",
    description=(
        "Endpoint responsável por fornecer os dados do dashboard climático.\n\n"
        "- **charts**: séries temporais para gráficos\n"
        "- **current**: snapshot com os valores mais recentes de cada métrica"
    ),
    response_model=dict)
async def retrieve_dashboard():
  try:
    return await get_main_dashboard_data()
  except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))