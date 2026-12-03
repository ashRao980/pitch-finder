CREATE TABLE IF NOT EXISTS pitches(
    id INTEGER PRIMARY KEY, 
    pitch_name TEXT NOT NULL, 
    lat DOUBLE PRECISION NOT NULL, 
    lng DOUBLE PRECISION NOT NULL, 
    surface_type TEXT, 
    is_indoor BOOLEAN,
    has_lights BOOLEAN,
    is_free BOOLEAN,
    source TEXT NOT NULL,
    location GEOGRAPHY(Point, 4326) NOT NULL 

);

CREATE INDEX IF NOT EXISTS idx_pitches_location
    ON pitches USING GIST (location);


