from pathlib import Path
import pandas as pd

print("Starting...", flush=True)

trip_dir = Path("ZerotoPandas/geovisualisation_data")

fuel_df = pd.read_csv(
    trip_dir / "transition-control-fuel-motorcycle-trip-data.csv"
)
elec_df = pd.read_csv(
    trip_dir / "transition-treatment-electric-motorcycle-trip-data.csv"
)
print(
    f"Loaded {len(fuel_df)} fuel and {len(elec_df)} electric rows.", flush=True
)

fuel_df["group"] = "Fuel (Control)"
elec_df["group"] = "Electric (Treatment)"

trips = pd.concat([fuel_df, elec_df], ignore_index=True)
trips = trips.dropna(
    subset=["start_lat", "start_lon", "end_lat", "end_lon"]
).copy()

# Passing format="mixed" avoids slow per-element dateutil fallback when formats vary slightly
trips["start_dt"] = pd.to_datetime(
    trips["start_date"].astype(str).str.strip()
    + " "
    + trips["start_time"].astype(str).str.strip(),
    format="mixed",
    errors="coerce",
)
trips["end_dt"] = pd.to_datetime(
    trips["end_date"].astype(str).str.strip()
    + " "
    + trips["end_time"].astype(str).str.strip(),
    format="mixed",
    errors="coerce",
)
trips = trips.dropna(subset=["start_dt", "end_dt"]).copy()

trips = trips[
    trips["start_lat"].between(-2.0, 0.5)
    & trips["start_lon"].between(36.0, 38.0)
    & trips["end_lat"].between(-2.0, 0.5)
    & trips["end_lon"].between(36.0, 38.0)
].copy()

trips["start_ts"] = trips["start_dt"].dt.strftime("%Y-%m-%d %H:%M:%S")
trips["end_ts"] = trips["end_dt"].dt.strftime("%Y-%m-%d %H:%M:%S")

out_cols = [
    "user_id",
    "group",
    "start_ts",
    "end_ts",
    "start_lat",
    "start_lon",
    "end_lat",
    "end_lon",
    "distance_km",
    "avg_moving_speed_kmh",
]
output_file = trip_dir.parent / "nairobi_transition_trips.csv"
trips[out_cols].to_csv(output_file, index=False)

print(f"Saved {output_file} ({len(trips)} rows).", flush=True)
print(trips["group"].value_counts(), flush=True)
print(trips["start_dt"].dt.date.value_counts().head(5), flush=True)
