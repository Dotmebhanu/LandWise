CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE circle_rate (
  id SERIAL PRIMARY KEY,
  state TEXT,
  district TEXT,
  area_name TEXT,
  geom GEOGRAPHY(POINT,4326),
  circle_rate NUMERIC
);

CREATE TABLE market_listing (
  id SERIAL PRIMARY KEY,
  area_name TEXT,
  geom GEOGRAPHY(POINT,4326),
  listed_price NUMERIC,
  listed_area_sqyd NUMERIC,
  listing_date DATE
);

CREATE TABLE location_features (
  id SERIAL PRIMARY KEY,
  lat DOUBLE PRECISION,
  lng DOUBLE PRECISION,
  connectivity_index NUMERIC,
  demand_score NUMERIC,
  computed_at TIMESTAMP DEFAULT now()
);

CREATE TABLE predictions (
  id SERIAL PRIMARY KEY,
  lat DOUBLE PRECISION,
  lng DOUBLE PRECISION,
  predicted_price NUMERIC,
  circle_rate NUMERIC,
  demand_score NUMERIC,
  connectivity_index NUMERIC,
  status TEXT,
  computed_at TIMESTAMP DEFAULT now()
);

