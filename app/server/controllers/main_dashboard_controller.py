from fastapi.responses import JSONResponse
from app.server.services.dashboard_service import DashboardService

async def get_main_dashboard_data():
  response = await DashboardService().get_main_dashboard()
  return JSONResponse(content=response)
