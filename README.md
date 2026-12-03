# Pitch Finder
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20development-orange)
![PostGIS](https://img.shields.io/badge/PostGIS-lightgrey)


Find local soccer pitches in Chicago and organize pickup games.

**Status:** Phases 4 in progress. API and PostGIS is live. 

## Tech Stack

- Python
- pandas (data cleaning ONLY)
- FastAPI + uvicorn (API, in progress)
- PostgreSQL + PostGIS
- psycopg
- pytest
- Planned: Leaflet, deployment

## Data

Pitch locations are seeded from the Chicago Park District facilities dataset on the [Chicago Data Portal](https://data.cityofchicago.org/), which reflects facilities as of 2016.

- `clean_pitches.py` keeps the football/soccer combo fields (249 of 4,467 rows) and writes `data/pitches.csv`.
- Columns: `id`, `pitch_name`, `lat`, `lng`, `surface_type`, `is_indoor`, `has_lights`, `is_free`, `source`.
- `surface_type`, `is_indoor`, `has_lights`, and `is_free` are intentionally empty because the source data doesn't include them. Empty means unknown, not "no".


**Limitations:** The data is from 2016, so some fields may have closed and new ones may be missing. Phase 4 addresses this by cross-checking against current Park District programs and OpenStreetMap.


## How to Run 
1. Start Postgres container 
2. Apply schema.sql 
3. Run load_pitches.py 
4. Start FastAPI or run pytest 




## Roadmap

### Phase 1: Data Foundation ✅
- [x] Source Chicago Park District facilities data
- [x] Reproducible cleaning script (`clean_pitches.py`) producing 249 soccer fields
- [x] Project repo, README, and documented data limitations

### Phase 2: REST API ✅ 
- [X] `GET /pitches` endpoint serving the dataset as JSON
- [X] Distance search by latitude, longitude, and radius (haversine)
- [X] Input validation and basic tests

### Phase 3: Database ✅
- [X] Migrate the CSV into PostgreSQL with PostGIS
- [X] Spatial queries for "pitches near me"

### Phase 4: Data Quality 🚧
- [ ] Enrich pitches (lights, surface) using OpenStreetMap
- [ ] Cross-check against current Park District soccer programs
- [ ] Spot-check pitches against satellite imagery and flag stale records

### Phase 5: Frontend
- [ ] Interactive map (Leaflet) showing nearby pitches
- [ ] Search by location and filters

### Phase 6: Pickup Games
- [ ] Create and join games at a pitch
- [ ] User accounts

### Phase 7: Deployment
- [ ] Deploy API, database, and frontend
- [ ] Automated tests and CI

 

