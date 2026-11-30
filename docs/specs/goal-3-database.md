# Specification — Goal 3: Database

> Epic: #95 · Stories: #96, #97, #98, #99, #100
> Owner: Max Kwatcher · Sprint: 4 · Status: draft

The database stores the project's whale call data: the recordings and where
they came from, the labeled calls and noises used to train the detector, and
the detected and located calls the system produces.

## Scope

**In scope.** A Postgres database run in Docker, its schema and seed data,
loading recordings and labels from files, reading training data for the
detector, and saving detected calls and located calls.

**Out of scope.** Hosting the database anywhere except a local Docker
container, user accounts and access control, a user interface or web API for
researchers, real-time writes from live hydrophones, storing the audio itself
inside the database, backups of real research data, and identifying
individual whales (a stretch goal).

## Functional requirements

| ID | Requirement | Story |
|---|---|---|
| FR-1 | The schema shall define tables for species and noise classes, recording sources, audio files, annotations, and located calls, related as shown in `docs/design/diagrams/database-er.mmd`. | #96 (3.1) |
| FR-2 | When started from a fresh clone with the documented command, the system shall create the database with every table, type and seed row defined in `db/init/`, with no manual step. | #97 (3.2) |
| FR-3 | When given an audio file and its label, the ingestion script shall register the file with its source, format, duration, sample rate, channel count and checksum, and create its annotation. | #98 (3.3) |
| FR-4 | When the same file is ingested twice, the database shall hold one row for it. | #98 (3.3) |
| FR-5 | After ingestion, the database shall hold at least 200 labeled clips for each of at least three whale species (including humpback) and for a noise class that includes boat noise. | #98 (3.3) |
| FR-6 | When asked for training data, the system shall return annotated clips filtered by class and by dataset split. | #99 (3.4) |
| FR-7 | The system shall assign 80–85% of labeled clips to training and the remainder to testing, and no audio file shall have annotations in more than one split. | #99 (3.4) |
| FR-8 | When the detector hears a whale call, the system shall save it with its timestamp and hydrophone ID. | #100 (3.5) |
| FR-9 | When the locator estimates a call's position, the system shall save its direction, distance, x and y position, and number of hydrophones in a `localizations` row linked to the detection by `annotation_id`. | #100 (3.5) |
| FR-10 | The database shall reject an annotation whose end time is not after its start time, a confidence score outside 0–1, an audio file with a duration or sample rate of 0 or less, a duplicate file path, and a localization with no matching detection. | #100 (3.5) |

## Non-functional requirements

| ID | Requirement | Why it matters here |
|---|---|---|
| NFR-1 | The database name, user and password come from environment variables, with example values in `prototype/.env.example` and no real credentials committed. | Teammates run this on different machines, and review item C6 forbids committed credentials. |
| NFR-2 | Audio is stored outside the database; `audio_files` holds the file's path and an MD5 checksum. | Recordings are large. Keeping them out keeps the database small, and the checksum shows when a file has changed. |
| NFR-3 | The rules in FR-10 are enforced by the database itself, not only by Python code. | The ingestion script, the detector and the locator all write to it, and any of them could make a mistake. |
| NFR-4 | Every functional requirement has an automated test that CI runs on every pull request. | Keeps the requirements checked as the schema and code change. |

## Acceptance criteria (epic level)

- [ ] FR-1 through FR-10 each have a test that fails if the behavior is removed.
- [ ] A teammate on a fresh clone creates the database with the documented command and lists the seeded classes with a query, verified on at least two team members' machines.
- [ ] The ER diagram matches `db/init/schema.sql` table for table and column for column.
- [ ] `python .github/scripts/check_repo.py` is green and the prototype tests pass.

## Open questions

| Question | Owner | Needed by |
|---|---|---|
| Where do the audio files live: a local folder, or object storage as the comment on `storage_path` suggests? Goal 1 asks the same question. | Team, Max | Sprint 4 |
| How does the detector read training data: queries from Python (no Postgres driver is in `requirements.txt` yet), or an export it converts to `.npz`? | Max, Matt | Sprint 4 |
| Does one row in `audio_sources` mean a station or a single hydrophone? The locator needs every channel of a call from several hydrophones at once, but an audio file has one source and one channel count. How are recordings from one array grouped and time-aligned? | Max, Aylani | Sprint 4 |
| Can one detection have more than one localization (for example, if it is re-located), or at most one? | Aylani, Max | Sprint 4 |
| Do we rename `docker_compose.yaml` to `compose.yaml`? Docker does not find the underscore name on its own, so the command needs `-f docker_compose.yaml`. Also, `.env.example` is in `prototype/` but the compose file at the repo root reads `.env` from the root. | Max | Sprint 4 |
| How do schema changes reach an existing database? Init scripts only run on an empty volume, so adding `localizations` needs a volume reset or a migration step. | Max | Sprint 4 |
| How will CI run the database tests? `ci.yml` has no Postgres service today. | Max | Sprint 4 |
| Which datasets supply the 200 labeled clips for each class, and do their licenses let us use them? | Max, Matt | Sprint 4 |
