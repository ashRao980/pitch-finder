from fastapi import FastAPI, Query
import psycopg
from psycopg.rows import dict_row

DATABASE_URL = "postgresql://pitch:pitch@localhost:5432/pitchfinder"


app = FastAPI()

@app.get("/")

def read_root():
    return {"message": "Pitch Finder is running!"}

@app.get("/pitches")
def get_pitches():
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT
            id,
            pitch_name,
            lat,
            lng,
            surface_type,
            is_indoor,
            has_lights,
            is_free,
            source
            FROM pitches 
            ORDER BY id; 
            
            """)
            return cur.fetchall()
        


@app.get("/pitches/nearby")
def get_nearby_pitches(lat: float = Query(...,ge = -90, le = 90), 
                       lng: float = Query(..., ge = -180, le = 180), 
                       radius_miles: float = Query(5.0, gt = 0, le = 50)):
    
    
    radius_meters = radius_miles*1609.344
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            SELECT
            id,
            pitch_name,
            lat,
            lng,
            surface_type,
            is_indoor,
            has_lights,
            is_free,
            source,
            ROUND((ST_Distance(location, ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography)/1609.344)::numeric, 2) AS distance_miles
            FROM pitches 
            WHERE ST_Dwithin(location, ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography, %s)
            ORDER BY distance_miles
            """,
            (lng, lat, lng, lat, radius_meters)
            )
            return cur.fetchall()
            







    








