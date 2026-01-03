import pandas as pd
from datetime import datetime, timedelta, timezone

from app.server.db.mongo import get_db
from app.server.enums.collections import MongoCollections

async def get_last_24_hours_weather_data() -> pd.DataFrame:
  try:
    db = await get_db()
    now = datetime.now(timezone.utc)
    last_24h = now - timedelta(hours=24)
    future_limit = now + timedelta(hours=2)

    query = {
      "timestamp_utc": {
        "$gte": last_24h,
        "$lte": future_limit
      }
    }

    cursor = db[MongoCollections.WEATHER_DATA.value].find(query)
    docs = await cursor.to_list(length=None)
    return pd.DataFrame(docs)

  except Exception as e:
    print(f"Error: {e}")
    return pd.DataFrame()
