import pandas as pd 
import psycopg

DATABSE_URL = "postgresql://pitch:pitch@localhost:5432/pitchfinder"

df = pd.read_csv("data/pitches.csv")
df = df.astype(object).where(df.notna(), None)

insert_sql = """
    INSERT INTO pitches(
        id, pitch_name, lat, lng, surface_type, is_indoor, has_lights, is_free, source, location 
    )
    VALUES(

    %s, %s, %s, %s, %s, 
    %s, %s, %s, %s, 
    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
    )
    ON CONFLICT (id) DO NOTHING;
"""

with psycopg.connect(DATABSE_URL) as conn:
    with conn.cursor() as cur: 
        for pitch in df.to_dict(orient="records"):
            cur.execute(insert_sql, (
                pitch["id"],
                pitch["pitch_name"],
                pitch["lat"],
                pitch["lng"],
                pitch["surface_type"],
                pitch["is_indoor"],
                pitch["has_lights"],
                pitch["is_free"],
                pitch["source"], 
                pitch["lng"],
                pitch["lat"],
            ))
    conn.commit()

print(f"Loaded {len(df)} pitches.")



