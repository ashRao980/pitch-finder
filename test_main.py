from fastapi.testclient import TestClient
from main import app 

client = TestClient(app)

def testNearbySorted():
    response = client.get("/pitches/nearby", params={"lat": 41.8781 , "lng": -87.6298, "radius_miles":  3})
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    distances = [p["distance_miles"] for p in data]
    assert distances == sorted(distances)

def testInvalidLat():
    response = client.get("/pitches/nearby", params={"lat": 400, "lng": -87.6298})
    assert response.status_code == 422

