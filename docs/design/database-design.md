# Design — Goal 3: Database

> Epic: #95 · Stories: #96, #97, #98, #99, #100 · Task: #102
> Owner: Max Kwatcher · Sprint: 4 · Status: draft · Spec: [goal-3-database.md](../specs/goal-3-database.md)

## 1. System context

```mermaid
flowchart LR
  data([Recordings and labels<br/>from datasets]) -.->|ingestion script| db
  subgraph ours["Database (docker_compose.yaml, db/init/)"]
    db[(Postgres 16<br/>whale_acoustics)]
  end
  db -.->|training clips by class and split| det[AI detector<br/>Goal 1]
  det -.->|detected calls| db
  loc[Locator<br/>Goal 2] -.->|CPSC 491: located calls| db
```

*Figure 1. System context. The database container and its schema exist; every connection to it is planned.*

The database is the project's shared store for whale call data. It holds the recordings' details and labels that the detector (Goal 1) learns from, the calls the detector finds, and, from CPSC 491, the positions the locator (Goal 2) works out. Today the container, schema and starting data exist, but nothing is loaded into it and nothing connects to it: the detector's converters read audio from folders, and the locator works on simulated recordings in memory. The audio itself is not stored in the database. The database keeps each file's path and details, and the files stay on disk.

## 2. Components

The database is made of a Docker container and the scripts that set it up. The ingestion script and the data-access code are planned and not written yet.

| Component | Responsibility | Interface | Where |
|---|---|---|---|
| Database container | Runs Postgres 16 in Docker as `whale_db`, keeps its data in the `pgdata` volume, and has a healthcheck that reports when the database is ready. | port 5432; `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` | `docker_compose.yaml` |
| Schema | Creates the `uuid-ossp` extension, the `class_category` and `dataset_split` types, and the four tables. | SQL, run on first start | `db/init/schema.sql` |
| Seed data | Adds the five starting classes: humpback, blue and North Atlantic right whales, boat noise, and ambient ocean noise. | SQL, run on first start | `db/init/seed.sql` |
| Settings | Holds the database name, user and password, and `CALLS_DIR`, the folder where detected calls are saved as .wav files. | `.env`, copied from `.env.example` | `prototype/.env.example` |
| Ingestion script (planned) | Registers audio files and their labels in the database, and does nothing new when a file is already registered. | not designed yet | not written yet (Objective 3.3) |
| Data-access code (planned) | Gives the detector and the locator functions for reading training data and saving calls, so they do not write raw SQL. | not designed yet | not written yet (Objectives 3.4, 3.5) |

### Running it

From the repo root, `docker compose -f docker_compose.yaml up -d` starts the database. Postgres runs the scripts in `db/init/` in alphabetical order (`schema.sql`, then `seed.sql`), and only when its data volume is empty. To start over from a clean database, run `docker compose -f docker_compose.yaml down -v`, which deletes the volume, and then start it again.

## 3. Data model

```mermaid
erDiagram
  audio_sources |o--o{ audio_files : "source of"
  audio_files ||--o{ annotations : "labeled by"
  species_classes ||--o{ annotations : classifies
  annotations ||..o{ localizations : "located as"

  species_classes {
    uuid id PK
    varchar common_name UK
    varchar scientific_name
    class_category category
    text description
  }

  audio_sources {
    uuid id PK
    varchar station_name
    numeric latitude
    numeric longitude
    numeric depth_meters
    text hardware_info
  }

  audio_files {
    uuid id PK
    uuid source_id FK
    text storage_path UK
    varchar file_format
    real duration_seconds
    int sample_rate_hz
    int channels
    varchar md5_checksum
    timestamptz recorded_at
  }

  annotations {
    uuid id PK
    uuid audio_file_id FK
    uuid class_id FK
    real start_time_seconds
    real end_time_seconds
    real min_frequency_hz
    real max_frequency_hz
    real confidence_score
    dataset_split split
    text annotator_info
    jsonb metadata
  }

  localizations {
    uuid id PK
    uuid annotation_id FK
    real direction_deg
    real x_m
    real y_m
    real distance_m
    int n_hydrophones
  }
```

*Figure 2. Database ER diagram. Solid relationships exist in `db/init/schema.sql`; the dashed relationship and the `localizations` table are planned for CPSC 491. Each table except `localizations` also has a `created_at` timestamp, left out of the figure.*

Figure 2 shows the four existing tables and the planned fifth. Every table has a UUID primary key. The sections below say what each table is for and why it is shaped the way it is. The editable source for Figure 2 is `docs/design/diagrams/database-er.mmd`.

### species_classes

This table is the list of labels the detector learns to tell apart. It holds whale species and noise types together, separated by the `category` column (`whale_species` or `noise`), because the detector treats boat noise and ambient noise as classes just like a species ([story:#96](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/96)). `common_name` is unique so a script can look up a class by name. `scientific_name` can be empty because noise has none. An annotation cannot point at a class that has been deleted: the link uses `ON DELETE RESTRICT`.

### audio_sources

This table says where a recording was made: a station name, its latitude, longitude and depth, and a note on the hardware. Only `station_name` is required, so a dataset that does not publish where it was recorded can still be loaded. One row describes a station, which is not the same as one hydrophone; section 6 covers why that matters for the locator.

### audio_files

This table is a registry of recordings. The audio is not inside the database: `storage_path` holds where the file is (unique, so one file cannot be registered twice), and the table records its format, duration, sample rate, number of channels, an MD5 checksum, and when it was recorded. Duration and sample rate are required and must be above zero, because the detector's converters and the locator both depend on them (the locator design notes that one dataset is sampled at 2 kHz, which changes how precise its delays are). `source_id` can be empty, and if a station is deleted its recordings stay (`ON DELETE SET NULL`).

### annotations

This table holds one labeled stretch of a recording: which file, which class, the start and end time in seconds, and optionally the frequency band and a confidence score between 0 and 1. The database rejects a window that ends before it starts, and a frequency band whose top is not above its bottom. Deleting a file deletes its annotations (`ON DELETE CASCADE`), since a label means nothing without its audio. The `split` column (`train`, `validation`, `test` or `unassigned`, starting as `unassigned`) records which part of the data the clip belongs to, so the 80–85% used for training and the held-out remainder stay fixed from run to run ([story:#99](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/99)). `annotator_info` says who or what made the label, and `metadata` is a JSONB column for extra details that a particular dataset provides.

### localizations (planned)

This table will hold where a detected call came from. The proposal plans it with the columns `annotation_id`, `direction_deg`, `x_m`, `y_m`, `distance_m` and `n_hydrophones`, so that each row links back to the detection it came from. The values get their own typed columns instead of going into `annotations.metadata`, because that makes them easier to query and validate. The `id` column, the column types, and whether a detection can have more than one localization are not settled; the sketch in Figure 2 assumes a UUID `id`, `real` for the measurements and zero or more localizations per detection. Direction and distance are likely to need to be allowed empty, because the locator gives a direction from two hydrophones and a distance only from four, and `n_hydrophones` records which case a row is.

## 4. Data flow

```mermaid
flowchart LR
  F[Audio files and labels] -.->|ingest| AF[audio_sources<br/>audio_files]
  F -.->|ingest| AN[annotations]
  SC[species_classes<br/>seeded] --> AN
  AF --> AN
  AN -.->|filter by class and split| T[Detector training]
  D[Detector output] -.->|new annotation| AN
  AN -.->|CPSC 491| L[localizations]
  LOC[Locator output] -.->|direction, distance| L
```

*Figure 3. Data flow through the database. Solid arrows are relationships in the schema; dashed arrows are planned.*

Figure 3 shows how data gets in and out. Ingestion registers each audio file in `audio_files` (and its station in `audio_sources`) and creates its labels in `annotations`, each pointing at a class from `species_classes`. Training reads `annotations` filtered by class and split, and uses each file's path to find the audio. When the detector hears a call, it adds an annotation. A detected call's timestamp is the file's `recorded_at` plus the annotation's `start_time_seconds`, and its hydrophone is the `audio_sources` row of its file, which gives Goal 1 the timestamp and hydrophone ID it needs to save. In CPSC 491 the locator adds a `localizations` row for each call it works out, linked back by `annotation_id`. The editable sources for Figures 1 and 3 are `docs/design/diagrams/database-context.mmd` and `database-data-flow.mmd`.

## 5. Key decisions

Each decision below lists the options we considered and why we chose one. Nothing here has been measured yet; the reasons come from how the schema and the prototype code work.

| Decision | Options considered | Chosen | Why |
|---|---|---|---|
| Where the audio lives | Inside the database (as binary data); as files with only the path in the database | Files outside the database, registered by path and checksum | Recordings are large, and the detector's converters and `librosa` read audio from files, so the database only needs to say where each file is. Objective 1.5 also saves detected clips to a folder (`CALLS_DIR`). Where the files are kept is still open (section 6). |
| Database engine | A single-file database such as SQLite; a document database; Postgres | Postgres 16 in Docker | The schema uses enumerated types, `CHECK` rules, and JSONB, and several programs (ingestion, the detector, the locator) will write to it. Docker gives every teammate the same setup. |
| Species and noise | Separate tables for species and for noise; one table with a category | One `species_classes` table with a `category` column | The detector treats noise as a class like any species, so one table keeps the labels uniform, and adding a class is adding a row. |
| Labels and detections | A separate table for detector output; the same `annotations` table | The same table | A detection has the same shape as a label (file, class, start, end, confidence), so a reviewed detection can be reused as a label. The cost is that nothing says which is which (section 6). |
| Where location values go | Inside `annotations.metadata`; as columns on `annotations`; in their own `localizations` table | Their own table with typed columns | Most annotations are training labels that never get a location, so the columns would sit empty. Typed columns are easier to query and validate than JSON. |
| Training and test split | Chosen each time training runs; stored in a separate table; stored on each annotation | A `split` column on `annotations` | The held-out data stays the same from run to run, so test clips are never used for training by accident. The remaining risk is two annotations from the same file landing in different splits, which the spec rules out (FR-7). |
| Where rules are enforced | In Python code only; in the database as `CHECK` and foreign-key rules | In the database | The ingestion script, the detector and the locator will all write to it, and any of them could make a mistake. |

## 6. Known limits and not designed yet

### Known limits

- **The schema describes a station, not an array.** An `audio_file` has one source and one channel count, but the locator needs recordings from several hydrophones heard at the same moment. Nothing groups those recordings or keeps their clocks aligned, so the detector-to-locator handoff cannot be stored yet (open problems in the proposal's locator section).
- **Labels and detections look the same.** Nothing in `annotations` says whether a row is a human label or a detector result, except what `annotator_info` or `metadata` happen to say.
- **No indexes besides the keys.** Searching by class and split is fine for a few thousand clips, but it may need indexes if the data grows.
- **The setup does not match in two places.** The compose file's default password (`dev_password`) differs from the example (`change_me`), and `.env.example` is in `prototype/` while the compose file at the repo root reads `.env` from the root. Docker also does not find `docker_compose.yaml` on its own, so the command needs `-f docker_compose.yaml`.
- **Schema changes do not reach an existing database.** The scripts in `db/init/` only run when the data volume is empty, so adding the `localizations` table to a database that already exists means deleting its volume or adding a migration step.
- **Nothing is loaded.** The database has the five seeded classes and no recordings. The 200 labeled clips for each of at least three species (Objective 1.1) have not been loaded, and the repository has no ingestion code.

### Not designed yet

- **The ingestion script** and where the audio files are kept (Objective 3.3).
- **How the detector reads the database during training**, and whether it needs a Postgres driver (none is in `requirements.txt` yet) (Objective 3.4).
- **The `localizations` table**, as SQL, with its columns, types and rules settled (Objective 3.5, CPSC 491).
- **How recordings from one hydrophone array are grouped and time-aligned.**
- **Updating an existing database** when the schema changes.
- **Hosting beyond a local container, access control, and backups**, which are out of scope for this project's goals.
- **Identifying individual whales**, which is a stretch goal.
