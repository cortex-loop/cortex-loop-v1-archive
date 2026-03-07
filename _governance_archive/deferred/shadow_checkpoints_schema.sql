-- Deferred P6-C schema (not active in kernel runtime).
-- Retained for future re-evaluation if shadow-state debugging proves necessary.

CREATE TABLE IF NOT EXISTS shadow_checkpoints (
  checkpoint_id TEXT PRIMARY KEY,
  session_id TEXT NOT NULL,
  source_hook TEXT NOT NULL,
  source_event_id INTEGER NOT NULL,
  source_created_at TEXT NOT NULL,
  payload_json TEXT NOT NULL,
  created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_shadow_checkpoints_session_hook
  ON shadow_checkpoints(session_id, source_hook);

CREATE INDEX IF NOT EXISTS idx_shadow_checkpoints_source_event
  ON shadow_checkpoints(source_event_id);
