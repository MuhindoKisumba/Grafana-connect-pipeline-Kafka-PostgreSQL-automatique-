CREATE TABLE IF NOT EXISTS cas_epidemio (
    id SERIAL PRIMARY KEY,
    date TIMESTAMP,
    region TEXT,
    cas INT,
    deces INT,
    gueris INT
);

CREATE INDEX idx_date ON cas_epidemio(date);
