from fastapi import FastAPI, Query
import pandas as pd 
import math 

app = FastAPI()
df = pd.read_csv("data/pitches.csv")
df = df.astype(object).where(df.notna(), None)



@app.get("/")

def read_root():
    return {"message": "Pitch Finder is running!"}

@app.get("/pitches")
def get_pitches():
    return df.to_dict(orient="records")
    


def haversine(lat1, lng1, lat2, lng2):
    lat1 = math.radians(lat1)
    lng1 = math.radians(lng1)
    lat2 = math.radians(lat2)
    lng2 = math.radians(lng2)

    dlat = lat2 - lat1
    dlng = lng2 - lng1

    a = pow(math.sin(dlat/2), 2) + (math.cos(lat1)* math.cos(lat2)*pow(math.sin(dlng/2), 2))
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

    return c * 3958.8

@app.get("/pitches/nearby")
def get_nearby_pitches(lat: float = Query(...,ge = -90, le = 90), 
                       lng: float = Query(..., ge = -180, le = 180), 
                       radius_miles: float = Query(5.0, gt = 0, le = 50)):
    
    nearby = []

    for pitch in df.to_dict(orient = "records"):
        dist = haversine(lat, lng, pitch["lat"], pitch["lng"])
        if(dist <= radius_miles):
            pitch["distance_miles"] = round(dist, 2)
            nearby.append(pitch)

    nearby.sort(key=lambda p: p["distance_miles"])
    return nearby


    








