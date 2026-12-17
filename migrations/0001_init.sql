-- Runtime tables only: what the Worker needs to check answers and count picks.
-- The full player-club-season database lives in stages/01_data/output/ and is never loaded here.
-- No personal data: picks count answers per day, never people (CLAUDE.md hard rules).

CREATE TABLE IF NOT EXISTS players (
  id   INTEGER PRIMARY KEY,          -- stable id from stages/01_data
  name TEXT NOT NULL,                -- display name, with accents
  fame REAL NOT NULL DEFAULT 0       -- how well known (Wikimedia pageviews); breaks bare-surname ties
);

-- Every normalised name a player answers to: full name plus aliases ("tugay", "jo").
CREATE TABLE IF NOT EXISTS player_names (
  key       TEXT NOT NULL,
  player_id INTEGER NOT NULL REFERENCES players(id),
  PRIMARY KEY (key, player_id)
);

-- The 11 questions of a day, one per shirt. Only these texts reach the browser.
CREATE TABLE IF NOT EXISTS rounds (
  day      TEXT NOT NULL,            -- YYYY-MM-DD, UK date
  shirt    INTEGER NOT NULL,         -- 1 to 11
  position TEXT NOT NULL,            -- GK, RB, CB, LB, RM, CM, LM, ST
  question TEXT NOT NULL,
  PRIMARY KEY (day, shirt)
);

-- Valid answers for each round. Never sent to the browser.
CREATE TABLE IF NOT EXISTS round_answers (
  day       TEXT NOT NULL,
  shirt     INTEGER NOT NULL,
  player_id INTEGER NOT NULL REFERENCES players(id),
  prior     REAL NOT NULL,           -- expected share (0 to 1) before anyone plays: the cold-start guess
  cliche    INTEGER NOT NULL DEFAULT 0, -- 1 = known cliche pick, capped at the 15-point tier
  PRIMARY KEY (day, shirt, player_id),
  FOREIGN KEY (day, shirt) REFERENCES rounds(day, shirt)
);

-- How many times each answer was given. Counts only: no IP, device or account.
CREATE TABLE IF NOT EXISTS picks (
  day       TEXT NOT NULL,
  shirt     INTEGER NOT NULL,
  player_id INTEGER NOT NULL,
  n         INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (day, shirt, player_id)
);
