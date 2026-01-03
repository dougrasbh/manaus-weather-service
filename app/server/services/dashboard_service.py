import pandas as pd

from app.server.repository.weather_data_repository import get_last_24_hours_weather_data

class DashboardService():

  async def get_main_dashboard(self) -> dict:
    df_weather = await get_last_24_hours_weather_data()
    df = df_weather.copy()

    df["timestamp_utc"] = pd.to_datetime(df["timestamp_utc"])
    df["timestamp_utc"] = df["timestamp_utc"].dt.tz_localize("UTC")
    df["timestamp"] = df["timestamp_utc"].dt.tz_convert("Etc/GMT+4")
    df["timestamp"] = df["timestamp"].apply(lambda x: x.isoformat())

    df = df.drop(columns=["timestamp_utc", "_id"])

    groups = {
      "temperature": ["temperature", "temperature_max", "temperature_min"],
      "humidity": ["humidity", "humidity_max", "humidity_min"],
      "dew_point": ["dew_point", "dew_point_max", "dew_point_min"],
      "rain": ["rain"],
      "wind": ["wind_speed", "wind_direction", "wind_gust"],
      "radiation": ["radiation"]
    }

    df["radiation"] = df["radiation"].fillna(0)

    dfs = {
      name: df[["timestamp"] + cols]
      for name, cols in groups.items()
    }

    dfs_last = {
      name: dataframe.tail(1) if not dataframe.empty else dataframe
      for name, dataframe in dfs.items()
    }

    response = {
      "charts": {},
      "current": {}
    }

    for name in groups.keys():
      response["charts"][name] = dfs[name].to_dict(orient="records")

      response["current"][name] = (
        dfs_last[name].iloc[0].to_dict()
        if not dfs_last[name].empty
        else None
      )

    return response