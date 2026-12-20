CREATE EXTENSION IF NOT EXISTS timescaledb;

CREATE TABLE IF NOT EXISTS telemetry_readings (
    time TIMESTAMPTZ NOT NULL,
    device_id VARCHAR(100) NOT NULL,
    metric VARCHAR(100) NOT NULL,
    value DOUBLE PRECISION NOT NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (time, device_id, metric)
);

SELECT create_hypertable(
    'telemetry_readings',
    by_range('time'),
    if_not_exists => TRUE
);

CREATE INDEX IF NOT EXISTS idx_telemetry_device_metric_time
    ON telemetry_readings (device_id, metric, time DESC);
