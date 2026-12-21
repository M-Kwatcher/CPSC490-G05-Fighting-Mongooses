# Project Proposal — WILS: Whale Identification/Location System

**Department of Computer Science**
**CPSC 490 Undergraduate Seminar in Computer Science — Proposal for Capstone Project**

**Group 5 — Fighting Mongooses** · Sponsor: independent
Authors: Kwatcher, Max (M-Kwatcher), Brambila, Matthew (matt-bram), Tran, Aylani (a-t-tran), Gargallo, Isabel (Isabel285)
Repository: https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses
Date: 2026-12-20

> **This file is the proposal document, not a README.** Its section numbers,
> titles, and guidance are copied from the course Word template, so it
> converts cleanly for Canvas submission. Write continuous academic prose —
> no task lists, no emoji, no repo jargon.
>
> Each section below opens with the template's own guidance in a quote block.
> **Delete the quote blocks and every 〈bracket〉 before submitting.**
>
> **Getting this into the Word template for Canvas.** The template numbers
> its headings **automatically** (a multilevel list: top-level sections at
> level 1, *Related Work* and *Problem Statements* at level 2). The numbers
> typed below exist so the repo copy is readable and checkable — so when you
> move the text into Word, do not end up with both sets.
>
> The reliable route, and the one most teams should use: **open the course
> template and paste your prose section by section**, leaving Word's own
> numbering to do the numbering. Ten minutes, no surprises.
>
> If you prefer to convert, `pandoc` can do it (install with
> `winget install pandoc`):
>
>     pandoc proposal/proposal.md -o proposal.docx --reference-doc="CPSC 490 Project Proposal Template Fall 2026.docx"
>
> Then in Word: delete the typed `0.` / `1.` / `1.1` prefixes (Word re-adds
> them from the list), and set *Related Work* and *Problem Statements* to the
> template's level-2 heading so they number as 1.1 and 1.2. Check figure
> placement, then submit.
>
> **Formatting requirements — the submitted Word document is graded against
> these, explicitly:**
>
> - **Cover page: use the template's cover page, unchanged in layout.** Fill
>   in only its fields — project title, group number and name, sponsor,
>   authors, date — and keep the template's own placement, fonts and spacing
>   for it. The header block at the top of this file carries the same fields
>   so the paste is a transcription, not a redesign.
> - **Font: Times New Roman, 11-point.** Body text, headings and captions
>   take their size and style from the template's own styles — do not
>   restyle anything by hand.
> - **Line spacing: 1.5.** **Margins: 1.0 inch** on all four sides.
> - **Section format, numbering and indentation must match the Word template
>   exactly** — the multilevel-list numbering, heading levels, and paragraph
>   indentation are the template's, not yours. If your document's §1.1 looks
>   different from the template's §1.1, fix yours.
> - **Length: the Final Project Proposal Paper (due Sun Dec 20) must exceed
>   50 pages** under exactly this formatting — font, spacing and margins are
>   fixed above precisely so page count means the same thing for every team.
>   The Preview paper (due Sun Nov 29) is the same document part-way; it has
>   no minimum, but it is graded on the same formatting.
>
> A paste into the template inherits all of this automatically **if you paste
> as text and let Word's styles apply** (Home → Paste → *Keep Text Only*, or
> apply the template's styles after pasting). A pandoc conversion with
> `--reference-doc` inherits it too — but verify font, spacing and margins
> afterward rather than assuming.
>
> Either way, keep this Markdown copy current — it is what peer review and CI
> can actually read. If your team writes in Word instead, commit the `.docx`
> here as well.

---

## 0. Abstract

*Author: Max Kwatcher*

Whales are among the most intelligent and ecologically important animals in the ocean, and there is still much to learn about their migration, population size, and behavior. Whale waste fertilizes the phytoplankton that anchor the marine food chain and produce much of the Earth's oxygen, so healthy whale populations support ocean ecosystems as a whole. Studying them is difficult, however, because researchers must avoid disturbing the animals they want to observe. Accurate data on where whales are, and which species and individuals they are, is also needed to protect threatened populations. Despite the 1986 global ban on commercial whaling, the North Atlantic right whale numbers only about 382, and nearly half of its documented deaths since 1970 trace to ship strikes or fishing-gear entanglement. Each avoidable loss matters.

Existing tracking methods fall short. Drones can follow migrating whales, but their engine noise and shadows can disturb the animals, and such disturbance is restricted under the Marine Mammal Protection Act of 1972. Tracking tags give detailed data on individuals, but attaching them is invasive, and tagging every whale in the ocean is impractical. Data collected through disruptive methods may also not reflect natural behavior.

This project presents WILS (Whale Identification/Location System), a passive system that locates and identifies whales from their vocalizations without disturbing them in any way. An array of hydrophones records whale songs and calls. To determine direction, the system uses timing differences between the hydrophones that detected the same call. To estimate range, it leverages additional hydrophones in the array to calculate the cross correlation and also uses the least squares approach. A trained deep learning model then classifies each call by species and, where the data allows, by individual whale. Because the system only listens, it can monitor continuously over a large area without the cost, risk, or disturbance of drones, tags, or ship-based surveys.

WILS is intended primarily as a research tool, giving scientists a non-invasive way to track and identify whale populations over time and to build long-term datasets on distribution and movement. It also supports conservation: knowing where whales are in near real time could help ships avoid them and reduce the strikes that threaten species like the right whale. The prototype currently has several limitations. Sound propagates much differently in water than it does in air, and currently our prototype assumes that the propagation is more similar to in air than in water, but it does use the average speed of sound in water. We are careful to say "average" with regards to the speed of sound in water because that too is variable depending on factors such as local salinity and the presence or absence of a thermocline layer.

## 1. Introduction

*Author: Max Kwatcher*

Sound travels at a mostly constant speed, which is useful for triangulation since you can measure the difference between one observation and another to begin calculating the origin's location. Because the speed of sound is not constant and varies with temperature and pressure, we built a simplified prototype that assumes a constant speed. This is especially beneficial to our system, as sound travels further in water due to the relative density of water compared against air. Sound travels by vibrating the molecules of the medium in which it travels. This means that for sound in water, it travels further than it would in air because the water molecules are more densely packed allowing the energy to propagate further before dissipating. This enables our system to track one or more whales over a considerable distance which would also reduce the total number of microphones needed over an area in order to track the whales. Identifying the whales poses a unique problem. We are hopeful that a properly trained deep learning model will be able to find patterns that the human mind cannot and therefore be able to differentiate one whale from another.

For our project, we seek to create a system that can passively track the location of whales as they transit the oceans of the world and potentially be able to identify specific whales or groups of whales as they are tracked.

Knowing where whales are and which species are present matters for protecting endangered populations, reducing collisions between whales and ships, and supporting responsible whale watching. A passive acoustic system can listen around the clock, in any weather, without disturbing the animals, and at a lower cost than aerial or boat surveys. Automating the detection and location of whale calls would let researchers make use of large amounts of underwater audio that are currently too time-consuming to review by hand.

### 1.1 Related Work

*Author: Matthew Brambila*

There is a similar project to ours that was done in 2025 by researchers from Cornell [[1](https://news.cornell.edu/stories/2025/02/new-study-advances-acoustic-monitoring-endangered-whale)]. Their goal was to passively and accurately count the right whale population as they fed in a common feeding ground off of Cape Cod. They specifically were interested in tracking right whales as they are an endangered species of whale. Their goal was to augment existing methods for tracking and tallying the right whale population by using a cheaper method than the traditional options which include an aerial survey. Using a deep learning model, the researchers were able to detect right whale sounds with a precision of 86%. Beyond Cape Cod, the researchers hope that their passive system will allow for an expanded range in which scientists can catalog and monitor right whale activity.

Another project with our common goal is an app similarly titled Whale Locator [[2](https://whalelocator.com/)]. Their goal was to reduce the number of ship strikes against whales by letting you know where they are so you could keep a safe distance away. Not only that, but they also provided you with knowledge of where other boats are in the water by using AIS (Automatic Identification System) vessel tracking. However, their service was reliant on people providing sighting reports of the locations of whales. They did also have camera and hydrophone setups to remotely watch and listen to whales, but these need the whale to be nearby to be seen.

An additional project seeking to protect whales is WhaleMap [[3](https://whalemap.org/)]. They seek to better communicate whale survey results to inform more effective conservation activities. Like the Cornell project, they had noticed the threat of extinction that is looming over right whales. They also mix the concepts seen in the previous two projects, utilizing both reports obtained from people and acoustics from whales. To search for the acoustics, they use an underwater glider that has an attached system to detect their noises. The issues with this however is that the gliders are expensive to implement on a large scale, as well as most data only existing between Cape Cod and the Honguedo Strait.

| Project | Pros | Cons | How Ours Differs |
|---------|------|------|------------------|
| 2025 Cornell Project | Able to detect the correct whales with 86% accuracy. Cheaper than traditional options. | Currently limited range. | Look out for more whale species. Alerts where to avoid whales. |
| Whale Locator | Marks locations of whales and vessels. Can give live notifications if you're nearing a whale. | Is reliant on the reports provided to it. | Use acoustics to locate whales. |
| WhaleMap | Uses autonomous gliders to acoustically locate whales. Marks locations of whales. | Limited range. Expensive. | Cheaper. Easier to scale. |

### 1.2 Problem Statements

*Authors: Matt and Aylani*

Tracking whales today relies largely on visual methods such as aerial surveys, which are expensive and only work in daylight and good weather. Getting close to whales is also restricted: the Marine Mammal Protection Act [13] makes it illegal to harass marine mammals, and federal guidelines limit how closely people, vessels, and aircraft, including drones, can approach them [[4](https://www.congress.gov/crs-product/R47892)]. Underwater recordings avoid these limits, but they are hard to use on their own, because listening through hours of audio by hand is slow and a recording alone does not show where a whale is.

Solving this is non-trivial. Ocean recordings are full of noise from ships, waves, and other animals, whale calls vary between species and individuals, and estimating a call's location requires precise timing across multiple hydrophones and accounting for how sound travels in water. This project will let us demonstrate skills from across our degree, including machine learning, signal processing, algorithm design, and software engineering, while building a tool that could benefit researchers and conservation efforts.

## 2. Goals and Objectives

*Author: Max and Isabel*

- **Goal 1: Build an AI capable of recognizing whale calls** ([epic:#8](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/8))
  - Objective 1.1: Put together a database of different whale calls to be used in training an AI, with at least 200 labeled clips for each of at least three whale species (including humpback) and a noise class that includes boat noise. ([story:#9](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/9))
  - Objective 1.2: Build an AI that is capable of recognizing specific noises, detecting whether a clip contains a whale call or only background noise with at least 80% accuracy on a held-out test set. ([story:#10](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/10))
  - Objective 1.3: Teach the AI to recognize different whale calls using the database, identifying the correct species with at least 75% accuracy on a held-out test set. ([story:#11](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/11))
  - Objective 1.4: Demonstrate that the AI is able to differentiate between whale calls and some other noises that could be somewhat similar, classifying humpback calls against boat noise with at least 85% accuracy on a held-out test set. ([story:#12](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/12))
  - Objective 1.5: Save a clip of the whale call to calculate the distance away it was created (possibly save to hard drive so researchers can keep it for alternate purposes), with every detected call saved along with its timestamp and hydrophone ID. ([story:#13](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/13))
- **Goal 2: Create a locator capable of detecting how far away a sound was created** ([epic:#14](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/14))
  - Objective 2.1: "Listen" to the sound clip provided by the AI and build the locator to first recognize which direction a sound is coming from, estimating the direction within 15 degrees in a simulated two-hydrophone setup. ([story:#15](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/15))
  - Objective 2.2: Add the capability to measure the distance from which the sound was created to the locator, estimating the distance within 10% of the true distance in a simulated setup. ([story:#16](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/16))
  - Objective 2.3: Demonstrate that the locator is able to determine the direction and distance that a sound was created from, meeting the targets of Objectives 2.1 and 2.2 in at least 80% of 20 simulated test scenarios. ([story:#17](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/17))
  - Objective 2.4: Reconfigure the calculations from Objective 2.2 to adjust how sound travels through the water (if first created around how sound travels in air), using the speed of sound in seawater (about 1,500 m/s) while still meeting the 2.1 and 2.2 targets. ([story:#18](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/18))
- **Goal 3: Design and build a database capable of storing and serving whale call data** ([epic:#95](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/95))
  - Objective 3.1: Design the database so it holds everything the detector and locator need, producing an ER diagram and a written design document in which every table and column is traced to a requirement from Goal 1 or Goal 2. ([story:#96](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/96))
  - Objective 3.2: Make the database reproducible, so that a teammate on a fresh machine can create it with the schema and seed data loaded using one command (`docker compose up`) and no manual steps, verified on at least two team members' machines. ([story:#97](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/97))
  - Objective 3.3: Load recordings into the database with a repeatable ingestion script, registering every file with its source, format, duration, sample rate, channel count, and checksum, so that 100% of ingested files have all required fields filled in and at least 200 labeled clips exist for each of at least three whale species and a noise class. ([story:#98](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/98))
  - Objective 3.4: Give the detector a way to read training data from the database, returning clips filtered by class and dataset split, with an 80–85% training share and the remainder held out for testing, and with no clip appearing in more than one split. ([story:#99](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/99))
  - Objective 3.5: Store the system's results alongside the recordings, saving every detected call with its timestamp and hydrophone ID and every located call with its direction and distance in a `localizations` table linked back to the detection it came from, verified by tests in which 100% of saved rows have the required fields filled in and invalid rows (such as an end time before a start time) are rejected. ([story:#100](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/100))

## 3. Proposed Approaches

*Author: Max Kwatcher*

WILS is composed of several interconnected pieces: detection, classification, storage of data, and then locating the origin of the sound. A hydrophone array records the whales, our classifier flags and labels calls, the clip is saved, and the locator estimates distance/direction.

WILS uses a passive hydrophone array which was decided because of our desire to prevent disturbances to whales to the best of our and potential researchers' ability. It is imperative to not only improve upon existing methods for tracking and identifying whales, but to prevent interference with their lives. Additionally, our system will cut down on the need for much more time consuming and expensive approaches such as using volunteers/paid individuals to count whales or requiring a pilot to fly and locate whales as they migrate near a coast. 

Using one or more drones was an appealing choice, but the Marine Mammal Protection Act defines disturbances to whales in a fairly broad sense, so even the shadow cast from a drone or the sound emitted by its rotors could be considered disturbances to their natural lives. Such a drone could also only operate in good weather and could only identify whales traveling near the surface of the ocean. Active sonar is completely out of the question since sound emissions would almost certainly count as disturbing the whales, so a passive hydrophone array became the natural choice for our project.

We opted for using a trained deep learning classifier to identify whales given that the ocean can be a noisy place, so a hand-crafted set of features with a classic machine learning model would struggle with identifying variations between calls. Additionally, we hope to further refine the deep learning model to be able to identify individual whales, though this is a stretch goal. If our model is incapable of identifying individual whales, that result will be reported in our repository.

For storage details, please refer to §4. This section also covers our tools, specs, and design documents.

Calls reach each hydrophone at slightly different times, and those differences allow us to calculate direction and distance. For locating the origin of the sounds emitted by whales, we opted for cross correlation because it holds up better against background noise than other methods like onset detection. We opted for using least squares because it is more tolerant of added noise, which closed-form equations are not. The choice to arrange the hydrophones in a square with side length of 50m gives additional timing delays to be measured making the calculations more accurate. Additionally, by using a timing based approach it removes the need to measure amplitude differences which would require information specific to each whale species and potentially each whale individually.

## 4. Required Environment, Resources, and Planned Activities

*Section 4 intro author: Max Kwatcher*

**Environment.** WILS is developed on the team members' own computers, since no special hardware is needed this semester. All code is written in Python, with its dependencies pinned in `prototype/requirements.txt`: NumPy and SciPy for the signal processing and the locator's least squares search, librosa and soundfile for reading audio and building spectrograms, PyTorch for the detector's neural network, and matplotlib for the demonstrations. Tests are written with pytest. The detector is also trained on these laptops, using only the CPU. This works because each species has its own model, but it limits how large the model can grow and how many training runs we can try. The database runs as a Postgres 16 server in a Docker container, defined in `docker_compose.yaml` and set up by the scripts in `db/init/`, so every teammate gets the same database with one command. Settings such as the database credentials and the folder for saved calls come from a `.env` file, so no secrets are committed.

**Resources.** The code, documents and project board live in one GitHub repository. GitHub Actions runs two jobs on every pull request, both using Python 3.12 on Ubuntu: a set of repository checks, which confirm that every document names its issues, every link resolves, and no credentials are committed, and the full prototype test suite. The most important outside resource is recorded whale audio. To train the detector, we need at least 200 labeled clips for each of at least three whale species (humpback, blue and North Atlantic right whale) and for boat noise and ambient ocean noise. We have not yet chosen which public datasets will supply them; that choice, along with checking that their licenses allow our use, is an open question in the Goal 3 specification. Until then, the detector's pipeline can generate synthetic stand-in audio to test itself, and the locator works on simulated recordings where the whale's true position is known. Whether we use real hydrophone hardware in CPSC 491 or stay with existing multi-hydrophone recordings is also undecided, and depends on budget and on finding a suitable dataset. The skills this project needs are digital signal processing (cross-correlation, time difference of arrival, spectrograms), deep learning for audio classification, relational database design, and software engineering practices such as testing and code review. Several of these are new to the team, and we are learning them as we build.

**Planned activities.** We follow an agile process in four two-week sprints, tracking work as GitHub issues. Each goal in Section 2 is an epic, and each objective is a user story with acceptance criteria, an owner, a priority and story points. Smaller pieces of work are tasks, listed in the table at the end of this section. Code and documents move through a Gitflow branching model. Each issue gets its own branch, and every change reaches `develop` through a pull request that links its issue, discloses any AI use, passes CI, and is approved by a teammate who did not write it. The team meets weekly on Discord, in addition to the class sprint meetings, and closes each sprint with a written review in `docs/sprint-reviews/`. This semester covers the proposal and prototype v0. Full implementation follows in CPSC 491 on the timeline in Section 6.

### Specification and design documents

| Document | Kind | Covers | Issues |
|---|---|---|---|
| [docs/specs/goal-2-locator.md](../docs/specs/goal-2-locator.md) | specification | Goal 2 locator: direction, distance, demo, speed of sound | #14, #15, #16, #17, #18, #41 |
| [docs/design/locator-design.md](../docs/design/locator-design.md) | design | Goal 2 locator: system context, components, data model, data flow, key decisions, known limits | #14, #15, #16, #18, #49 |
| [docs/specs/goal-1-detector.md](../docs/specs/goal-1-detector.md) | specification | Goal 1 AI Detector: training, listening, clipping the recorded audio | #8, #10, #11, #12, #13, #63 |
| [docs/design/ai-detector-design.md](../docs/design/ai-detector-design.md) | design | Goal 1 AI Detector: system context, components, data model, data flow | #8, #10, #11, #12, #13, #58 |
| [docs/specs/goal-3-database.md](../docs/specs/goal-3-database.md) | specification | Goal 3 database: schema, setup, ingestion, training data, saved calls | #95, #96, #97, #98, #99, #100 |
| [docs/design/database-design.md](../docs/design/database-design.md) | design | Goal 3 database: system context, components, ER diagram and table rationale, data flow, key decisions, known limits | #95, #96, #97, #98, #99, #100, #102 |

**Goal 2 locator specification.** [goal-2-locator.md](../docs/specs/goal-2-locator.md) defines what the locator must do: estimate the direction of a whale call from two hydrophones and its distance from four, using the speed of sound in seawater. It sets the scope (2-D, simulated recordings in CPSC 490), the functional and non-functional requirements traced to each story, acceptance criteria a teammate can check with the prototype's tests, and open questions such as the dataset's 2 kHz sample rate ([task:#41](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/41)).

**Goal 2 locator design.** [locator-design.md](../docs/design/locator-design.md) explains how the prototype meets that specification. It places the locator between the hydrophone array and the planned detector and database connections, describes its four modules (`config.py`, `simulate.py`, `tdoa.py`, `locate.py`), the data passed between them, and the math behind each estimate. It records the key decisions with the alternatives rejected: cross-correlation over onset detection, least squares over closed-form equations, and four hydrophones in a 50 m square over smaller layouts. It ends with known limits and open work, including sub-sample delay estimation for 2 kHz recordings ([task:#49](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/49), [task:#50](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/50)).

**Goal 3 database specification.** [goal-3-database.md](../docs/specs/goal-3-database.md) defines what the database must do: hold the recordings' details, the labeled calls the detector trains on, and the detected and located calls the system produces. It sets the scope (a local Postgres container, with audio kept outside the database), the functional and non-functional requirements traced to each story, acceptance criteria a teammate can check from a fresh clone, and open questions such as how recordings from a multi-hydrophone array are grouped ([task:#101](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/101)).

**Goal 3 database design.** [database-design.md](../docs/design/database-design.md) explains how the database is built. It places the Postgres container between the data, the detector and the locator, describes the setup scripts and the planned ingestion and data-access code, and gives the ER diagram with a table-by-table rationale for `species_classes`, `audio_sources`, `audio_files`, `annotations` and the planned `localizations` table. It records the key decisions with the alternatives rejected: audio kept as files rather than inside the database, one table for species and noise, and location values in their own typed table. It ends with known limits and open work, including how a hydrophone array is stored ([task:#102](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/102)).

**Goal 1 AI Detector Specs.** [docs/specs/goal-1-detector.md](../docs/specs/goal-1-detector.md) defines what the AI must do, which is listen for a whale call from a hydrophone, label what kind of whale made the call, and save the recording, timestamp, and hydrophone ID. It is trained using three different audio classes, the recorded audio of some whale species (all audio must be of the same species), the ambient noise of water with nothing disturbing it, and audio of what ships sound like from underwater. The ambient and boat audio provides a baseline for what it can hear, so that it can ignore it whenever it is heard. The model is trained to recognize a single whale, as whale calls vary in individual noise length and frequency, so keeping the audio it looks for specific allows the AI to be more certain of hearing what we're looking for. ([epic:#8](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/8), [story:#10](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/10), [story:#11](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/11), [story:#12](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/12), [story:#13](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/13), [task:#63](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/63))

**Goal 1 AI Detector Design.** [docs/design/ai-detector-design.md](../docs/design/ai-detector-design.md) explains how the prototype fits into the specifications. It takes in data from the database, whale calls, ambient audio, and boat noise audio, and uses it to train the AI to detect whale calls while teaching it to ignore the other noise classes. Once it hears a whale, it records the audio of the whale, while also saving the required information, before sending it off to the locator so that it can do its calculations. ([epic:#8](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/8), [task:#58](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/58), [task:#70](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/70))

### Goal 1: AI Detector

*Author: Matthew Brambila*

#### Requirements

The detector is responsible for answering whether a given noise belongs to a specific whale. It is Goal 1 of the project, and it uses machine learning in order to make a guess on if it is hearing the whale it is trained for. The reason it can only be trained for one whale for each model is because whales have various differences between their calls, such as the length of each noise and the frequency at which they are made. Trying to train multiple models with this in mind can cause the model to be too sensitive, as it doesn't fully understand what it is that it should be looking for. By running multiple models at once, it can allow them to be more certain that it is hearing what it is trained for. The work is split into five user stories, one for each objective in Section 2: a database with training data (Objective 1.1), general noise recognition (Objective 1.2), differentiation between whale species (Objective 1.3), distinction between whale calls and other noises that could be heard in the sea (Objective 1.4), and audio and information saving (Objective 1.5). The full specification is in [docs/specs/goal-1-detector.md](../docs/specs/goal-1-detector.md), and each story links to its issue on GitHub.

For this semester, the detector works on prerecorded audio, where the audio classification is already known. It listens for a whale of its given species to make a call, while ignoring other noises that are likely to be picked up. There are a few issues that we had to leave out for now: real hydrophone hardware, real-time streaming, and multiple whales calling at once. We left these out as our team does not have access to any hydrophones, as one semester is not enough time to fully implement our project. These are planned for CPSC 491, when the detector will be connected to a real hydrophone.

The detector has three functional requirements, with each having a story alongside it. When attempting to determine a whale call over empty noise, it should be able to determine it with at least 80% accuracy (Objective 1.2). When it correctly determines that it is hearing a whale call, it should be able to return with at least 75% accuracy what the species of the whale is (Objective 1.3). Finally, when listening for a whale against a boat making noise, it should be able to determine with 85% accuracy the correct output (Objective 1.4). We chose these targets as they are tight enough to prove the detector is able to make an informed decision over random guesswork, while still having some leeway for misinterpretations. 

#### Requirements Traceability

Below is a table with the seven functional requirements associated with the detector. It shows where each requirement was tied to its story, and what test is run in order to verify it. Continuous integration runs each test on every pull request, ensuring that any code changes don't worsen the model into underperforming.

| Req. | Requirement (short) | Story | Test | Results |
|---|---|---|---|---|
| FR-1 | Detector recognizes whale call | Objective 1.2 | `test_detection_quiet_water.py` | Pass |
| FR-2 | Audio clip, time, hydrophone ID are all saved | Objective 1.5 | *create test later* | N/A |
| FR-3 | Identify species correctly upon detection | Objective 1.3 | `test_species_identification.py` | N/A |
| FR-4 | Ignore boat noises | Objective 1.4 | `test_detection_boat_noise.py` | Pass |
| FR-5 | 80% accurate in simulated quiet water | Objective 1.2 | `test_detection_quiet_water.py` | HB: 100/100 |
| FR-6 | 85% accurate with simulated boat noises | Objective 1.4 | `test_detection_boat_noise.py` | HB: 100/100 |
| FR-7 | 75% accurate in differentiating whale species | Objective 1.3 | `test_species_identification.py` | N/A |
| NFR-1 | Different detector for each species | Objective 1.3 | `test_species_identification.py` | 1/3 |
| NFR-2 | FR-6 holds true when mixed with boat noises | Objective 1.4 | `test_detection_boat_noise.py` | Pass |
| NFR-3 | Simulations use untrained audio | Objectives 1.2, 1.3, 1.4 | N/A | N/A |
| NFR-4 | Every FR tested in CI each PR | all | `.github/workflows/ci.yml` | N/A |

In the Results column, "HB" stands for humpback, and a result such as 100/100 is the number of test windows detected out of the number tested. "1/3" for NFR-1 means that one of the three planned species detectors has been trained so far. "N/A" means the requirement has no result yet: FR-3 and FR-7 need at least two trained models before species identification can be measured, FR-2 has no test written, and NFR-3 and NFR-4 are checked by how the tests and the CI workflow are set up rather than by a measured score. The Testing and Results section below explains how each test works and what its result does and does not show.

#### Design

In order to be implemented, the detector has to work on the idea that the various noises made in the ocean are unique enough that you can tell the difference between them with enough training. This is why we must train various models to both search for a specific noise while also ignoring others. This keeps the model focused on its singular job, rather than overwhelming it with many jobs and confusing what it must search for.

![Figure 1. AI detector system context. Solid lines exist in the prototype; dashed lines are planned for CPSC 491.](../docs/design/diagrams/detector-context.png)

Figure 1 shows the context of where the detector exists in the project. It must first take in audio from the database to build/train the model with. Each data entry has a label associated with it to clarify if it is an empty noise, a boat noise, or a whale call from which species. After it receives the current entry, it enters the current context and is given to the audioConverter. The converter turns the format of the given audio file (.mp3, .wav, .ogg, or .flac) into an NPZ file. This allows for the detector to visualize the audio, and better interpret what it should be searching for. Each audio is passed through its own converter file dependent on the entry's classification, either `boat_converter.py`, `ambient_converter.py`, or `whale_converter.py` for its respective classification. Once a sufficient number of entries have been converted into an NPZ file, the detector can then start to be trained with them.

The aiTrainer located in `whale_detector.py` reads the NPZ files from the given classifications in order to teach the detector what it should look out for, as well as what it should disregard. While training, the trainer will mix in some synthetic boat audio over the whale "audio" in order to teach itself how to hear a whale over a boat. Once a model has been trained and tested, we can use it to detect whale calls using aiDetector, also located in `whale_detector.py`. After hearing a noise, it sends the necessary data for the locator to determine its distance, which is better defined in Goal 2.

![Figure 2. Data flow through the AI detector.](../docs/design/diagrams/detector-data-flow.png)

Figure 2 shows us how the data moves after it has been trained. The detector listens for live audio continuously. If it hears any ambient or boat noises, it simply ignores it and goes back to listening for a whale call. Upon hearing a whale call it uses saveInfo in order to save the information for the locator. This includes the recorded audio, the time it was recorded, the ID of the hydrophone it's located at, and what species model picked it up. Afterwards, it goes back to listening for more whale calls. However, we are not able to listen for whales live at this point in time, so the audio used is all prerecorded and separated from the training audio. Both diagrams were created for [task:#70](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/70).

Hydrophones record audio by turning water pressure into electrical signals which are then measured by an audio interface thousands of times a second. Each measurement is a number, and a recording is a long list of these numbers. Each model has its sample rate already determined from the frequency their calls exist at. They also have a window for how long they look at the noise, also specific to each whale and dependent on the length of each individual noise in a call. For this example, we use humpback whales, whose sample rate is eight thousand samples a second, and a window length of four seconds. The detector holds a buffer of the last 4 seconds, and every 2 seconds it takes a copy of the buffer to score.

A list of numbers is difficult to read for patterns, so the detector converts each window into a spectrogram, to show the frequencies currently present. It starts by cleaning up the window to match the sample rate it was trained on, removing differences in recording level. The window is sliced into overlapping 250 millisecond frames, 62.5 milliseconds apart, and each frame is broken into 64 frequency bands spaced the way hearing works, from 20 to 3,500 Hz. The result is a grid of 64 bands by 65 time steps with a call appearing as a bright shape, such as a rising sweep. Next we adapt to the steady background level in the bands, so that constant noises (such as a boat's hum) will disappear in the background, while something that changes, like a call, will stand out. Lastly, we standardize the grid so that it is scaled with a mean and spread measured by the training data, so the values are in the range the network expects. 

The picture created above goes into a small convolutional neural network, which is a stack of pattern detectors. During training, the model saw thousands of labelled pictures of whale calls, boat noises, and quiet water, and adjusted the internal numbers until its answers matched the labels. Four different layers slide "filters"  over the grid to respond to different features of the graph, so that it can see if it matches the whale calls. Then it turns these numbers into a probability about how closely the picture resembled the whale calls.

The probability isn't a decision however, as there could be outliers we need to look for to ensure we're listening to a whale call. There's a threshold of 1% so that non-whale validation windows score above it. The last three scores are averaged, so one odd window won't raise an alert. Finally, a detection occurs when the average crosses the threshold. It ends only when the average falls well below it (to 70% of it), so one call doesn't become several events. When an event ends, it is saved and sent to the locator. 

#### Alternatives Considered

**One For All Model.** We originally considered creating a singular model that was trained for many whale species. We had decided to go against this as this would lead to the model being more sensitive to noises, and returning positive for noises outside of whale calls. Using multiple models instead also allows for them to individually run faster, as they can split the work looking over their training data to see if they are listening to a whale. 

Other approaches that were not evaluated. The following approaches were not tried in this project. They are listed because they are common alternatives, and so the reader can see why the chosen design was kept.

| Approach | Why it Was Not Used |
|---|---|
| Fixed rules, such as measuring the energy in a frequency band | Simple and fast, but a boat's rumble and a call share frequencies, so rules tuned for one fail easily when the noise changes |
| A pretrained general-purpose sound model | Such models are usually trained on sounds recorded in air, so whale calls and underwater noise are unlike their training data. They would need to be fine-tuned on our recordings anyway |
| Log-mel spectrograms without the background adaptation step | Steady boat hum would stay bright in every window. The adaptation step makes steady sounds fade while changing sounds stand out |

#### Implementation

The detector was written in Python with the help of NumPy, Librosa, Soundfile, and Torch. NumPy was used for a variety of functions, such as creating a buffer window for evaluating the model, testing for silence and scaling the window, subtracting the training mean and dividing it by the training standard deviation to see if the audio is in scope, and averaging a few probabilities so that one noisy event won't trigger an alert. NumPy also mixes whale calls into boat noise at a chosen loudness while the training data is built, and computes the scores used to evaluate the model. Librosa was used to match the sample rate of the audio to the one used for the model when training, and to turn the window into a spectrogram that suppresses steady background noise, like a boat. Soundfile reads and writes the audio files: it plays prerecorded audio through the detector in place of a hydrophone, and it writes out the recorded clips. Reading from a real hydrophone, planned for CPSC 491, will need a separate audio-capture library for the hardware. Finally, Torch defines and trains the neural network, scores the likelihood (from 0 to 1) that the current window holds a whale call, and saves and loads the model files.

#### Testing and Results

Each functional requirement has one automated test. A test builds the situation it is checking: a whale call mixed into noise at a chosen loudness, in the same way the training data was built. It then passes that audio through the same scoring code the detector uses, and counts how often the answer is right. This design means the tests check the detector as it will actually run, including the audio preparation, rather than only the neural network by itself.

| Test | Requirement | What One Trial Is | Passes When |
|---|---|---|---|
| test_detection_quiet_water.py	| FR-1, FR-5 | A call of the model's species mixed into quiet-water noise, at a random loudness from 0 to 15 dB above the noise. 100 trials per model | At least 80% of calls score at or above the model's threshold |
| test_detection_boat_noise.py | FR-4, FR-6, NFR-2 | The same call mixed into boat noise instead, at the same loudness range. 100 trials per model | At least 85% of calls score at or above the model's threshold |
| test_species_identification.py | FR-3, FR-7, NFR-1 | A call shown to every available model, at 5 to 15 dB above quiet-water noise. 50 calls per species | The correct species is named for at least 75% of all calls |

The detection tests run separately for each species, so one species can fail while the others pass. Both detection tests count a trial as a success when the probability reaches the model's own saved threshold, which checks the model exactly as it will be used. It also means a model with a very low threshold would pass easily, which is another reason a false alarm test is needed. The species identification test needs at least two models, because with one model there is nothing to tell apart. A call that no model accepts counts as a wrong answer.

The tests look for each model at prototype/ai-detector/models/model_<species>.pt, using the same names as the rest of the prototype. If a model file is missing, the tests for that species are skipped and not failed. Test audio is created from fixed random seeds, so the same model always gets the same result, and it is generated separately from the training audio (NFR-3). The 80%, 85% and 75% limits, the number of trials and the loudness ranges are constants at the top of each test file, so they can be changed in one place.

##### Running the tests

From the repository root, python -m pytest prototype/tests -v -rs runs all three tests and shows the reason for every skipped test. They can also be run without pytest by using python -m unittest discover -s prototype/tests -v. In continuous integration the tests only verify a model when its file is available to the workflow, because a missing model file means the test is skipped. A workflow that reports every test as skipped has not checked anything, so the workflow should provide the model files, or train them first, for the result to mean something.

##### What the tests do not check yet

- Test audio is simulated. By default both the calls and the noise are generated by the synthetic audio script. The test windows are new samples, and the seeds are different from those used for training, but they come from the same generator as any synthetic training data, so they are not fully independent of it. Real recordings are cleaner to analyze and harder for a model, so a high score on simulated audio shows the pipeline works, not that real whales will be found. The tests can be pointed at real recordings that were never used for training, by setting the folders for calls, boat noise and quiet water.
- False alarms are not measured. All three tests ask whether a call is found. None asks whether a window with no call is wrongly flagged, so a detector that flagged everything would pass the two detection tests. A false alarm test is the most important test still to be added.
- The tests score single windows. Real use is a long recording, where smoothing decides how many events one call produces. The tests do not yet check that one call gives one event.
- Faint calls are not separated. The tests pool every loudness from 0 to 15 dB into one rate, so they do not show at which loudness detection begins to fail.
- Sample size. With 100 trials a rate near a limit can move by a few points depending on the seed.

#### Audio Detection Results

The table shows the results measured so far. Each result is the number of test windows detected out of the number tested, and "Not run" means the test has not been run for that species yet.

| Test | Required	| Humpback | Blue	| Right |
|---|---|---|---|---|
| Quiet water detection (FR-5) | At least 80%	| 100/100 (100%), pass | Not run, model not yet trained |	Not run, model not yet trained |
| Boat noise detection (FR-6) |	At least 85% | 100/100 (100%), pass	| Not run, model not yet trained | Not run, model not yet trained |
| Species identification (FR-7) |	At least 75% | Not run, needs at least two models |	Not run |	Not run |

The humpback detector found every one of the 100 test calls in both conditions, which meets the 80% and 85% targets with a wide margin. This result shows that the full chain works: audio is converted, the model scores it, the score is compared with the saved threshold, and the test counts the answer. It also shows that the humpback model can tell a simulated humpback call from simulated quiet water and simulated boat noise at loudness from 0 to 15 dB. The result has limits, which the previous section explains. The audio is simulated, simulated calls are cleaner than real ones, and a perfect score is more likely to mean that the simulated task is easy than that the model is flawless. It should not be taken as a prediction of the accuracy on a real hydrophone.

The species identification result cannot be measured until a second model has been trained, because the test needs at least two models to compare. The blue whale and right whale models are the next to be trained. Until then NFR-1, which asks for a different detector for each species, stands at one of three.

To update this section when new results are available, run the tests and copy the counts shown in each test's output. A failing test prints the exact count, the loudness range, the threshold and the kind of audio used, so a number can be traced back to how it was produced. Once real recordings are available, the same tests can be repeated on them and reported in a second table next to this one, which would show the difference between simulated and real performance directly.

#### Development History

The first real step in our development was getting the objectives to be more clearly defined after receiving some feedback on them ([#7](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/7)). What this meant was adding on measurable goals for some of our objectives, and adding a story under Goal 1's epic for each of the five objectives associated with it. Sprint 1 was difficult for us, as we were still finding our footing with how to use GitHub in a new context. All of our proposal work had been accomplished in a Google Doc rather than a repository, unassigned issues being created after the sprint was over, and none of our stories having an owner assigned to them. So we moved the stories for Objectives 1.1 through 1.5 into Sprint 2, assigning owners, a priority, and story points. During Sprint 2, I had completed the wiring for the AI detector. However in my inexperience, I had only used a single branch (`feature/10-noise-detection`) to create all the files. I had first started by creating the conversion files, starting with the boat, and then the whales. I had then created the AI trainer to start getting the model built. After building the model, I created a file to help evaluate how well the AI was working, only to find it running somewhat poorly. The thing that helped the detector was the ambience converter, as it helped erase the empty noise from being seen as a part of the whale call. The creation of the detector was the first time I had delved into machine learning, so I had to learn how machines best interpret audio data. The only design change came when it was time to train with multiple whales in mind. Originally, I had planned on using a single model for all three whales, but later realized during testing that this only harms the model from being able to accurately distinguish the data. So I had switched over to the multi-model format to keep its integrity. 

#### CPSC 491 Plan for Detector

| Work Item | Why | How it Will be Tested |
|---|---|---|
| Several Species Models Simultaneously | Current development has only been able to hold one model at a time | Replay single species recordings, with each model firing on its respective species. Measure cross firing, and total CPU load on edge device |
| Edge Speed and long run stability | Never run on a real device | real time factor under 1 (audio seconds processed per second); a 24-72 hour soak test watching memory, dropped audio buffers and disk use |
| Fault handling | Field systems can lose audio, disk space, and power | unplug interface mid run, fill the disk, power-cycle: must recover, log it, and flags gaps |
| Agree to clip sample rate | The locator and detector use varying kHz | Integration test that the clip rate equals the locator's expected rate, or is converted in one defined place |
| Real multi-hydrophone with known positions | proves the chain works | any dataset with known source positions |

### Goal 2: Locator

*Author: Aylani Tran*

#### Requirements

The locator is the part of the system that answers the question "where did this call come from?" It is Goal 2 of the project, and it estimates the direction and distance of a whale call using the time difference of arrival (TDOA) between hydrophones. This matters because a recording on its own only tells us that a whale made a sound, not where the whale is, and location is what researchers need to track animals or keep ships away from them. The work is split into four user stories, one for each objective in Section 2: direction (Objective 2.1), distance (Objective 2.2), a demonstration over many scenarios (Objective 2.3), and using the speed of sound in seawater (Objective 2.4). The full specification is in [docs/specs/goal-2-locator.md](../docs/specs/goal-2-locator.md), and each story links to its issue on GitHub.

For this semester, the locator works on simulated recordings where the true position of the whale is known ahead of time. It estimates direction from two hydrophones, estimates distance from four, is evaluated on a 20-scenario demonstration, and uses a speed of sound of 1,500 m/s. Several things are deliberately left out: real hydrophone hardware, real-time streaming, depth (a full 3-D position), more than one whale calling at once, and echoes off the surface or seafloor. We left these out because the team does not have a hydrophone array yet and because one semester is not enough time to handle all of them well. They are planned for CPSC 491, when the locator will be connected to real recordings.

The locator has four functional requirements, each tied to a story. With two hydrophones placed 10 m apart, the estimated direction must be within 15° of the true direction for any source between −80° and 80° (Objective 2.1). With four hydrophones arranged in a 50 m square, the estimated distance must be within 10% of the true distance for sources from 25 m to 500 m away, in any direction (Objective 2.2). When run on 20 simulated scenarios, at least 16 of them (80%) must meet these targets (Objective 2.3), and every calculation must use the seawater speed of sound of 1,500 m/s (Objective 2.4). We chose these targets because they are tight enough to be useful for pointing a researcher toward a whale, while still being realistic for a small, inexpensive array.

The locator also has several non-functional requirements. All constants, such as the speed of sound, sample rate and hydrophone positions, are stored in one file, `config.py`, because the datasets we may use record at different sample rates (one is only 2 kHz), and changing a value should only require editing one line. The locator must keep working when background noise is as loud as the call itself, since the ocean is rarely quiet. The simulated noise is seeded, so a test produces the same result every time it runs. Finally, every requirement has an automated test, and those tests run on every pull request through continuous integration.

#### Requirements Traceability

The table below shows how each requirement can be traced back to the work that delivered it. Every requirement is tied to a user story, to at least one test that fails if the behavior breaks, and to the result we got when we ran that test. Since continuous integration runs all of these tests on every pull request, the results in the table are checked again each time the code changes.

| Req. | Requirement (short) | Story | Test(s) | Result |
|-------|-------------|------|-------------------|-------|
| FR-1 | Direction from two recordings | Objective 2.1 | `test_tdoa.py`: `testFindDelayKnownShift`, `testFindDelaySignTellsWhoIsLater`, `testStraightAheadGivesNoDelay`, `testDelayToAngleKnownValues`, `testDelayToAngleClipsNoisyRatio` | Pass |
| FR-2 | Direction within 15°, −80° to 80°, 10 m spacing | Objective 2.1 | `testAngleWithin15DegreesWithNoise` (11 angles from −80° to 80°, noise 0.3) | 11/11 pass |
| FR-3 | Distance from the 4-hydrophone array | Objective 2.2 | `test_locate.py`: `testPredictedDelaysHandExample`, `testPredictedDelaysZeroAtEqualDistance` | Pass |
| FR-4 | Distance within 10%, 25–500 m, any direction | Objective 2.2 | `testDistanceWithin10PercentWithNoise` (5 distances × 4 directions, noise 0.3) | 20/20 pass |
| FR-5 | ≥ 16 of 20 scenarios pass | Objective 2.3 | `test_scenarios.py`: `test_at_least_twenty_scenarios`, `test_scenarios_are_distinct`, `test_pass_rate_meets_requirement`, `test_noise_free_case_is_accurate`, `test_left_and_right_have_opposite_signs` | 19/20 (95%) |
| FR-6 | Speed of sound 1,500 m/s | Objective 2.4 | `test_speed_of_sound.py`: `testSpeedOfSoundIsSeawater`, `testDelayToAngleUsesSeawaterSpeed`; `test_tdoa.py`: `testConfigLoads` | Pass |
| NFR-1 | Constants in `config.py` | Objective 2.4 | Checked by review: every module imports its constants from `config.py` | Met |
| NFR-2 | Works with noise as loud as the call | Objective 2.1, Objective 2.2 | Scenarios 9–17 (noise 1.0–2.0); distance sweep at noise 1.0 | Scenarios pass up to 1.5, 1 failure at 2.0; sweep 93/96 at 1.0 |
| NFR-3 | Seeded, repeatable noise | Objective 2.3 | `test_runs_are_repeatable` | Pass |
| NFR-4 | Every FR tested in CI on each PR | all | `.github/workflows/ci.yml` | 49/49 pass |

#### Design

The locator is based on a simple idea: a hydrophone that is farther from the whale hears the call slightly later than one that is closer. Those small delays, measured in fractions of a millisecond, contain enough information to work out the direction of the call and, with enough hydrophones, its distance. Figure 3 shows how the locator fits into the rest of the system.

![Figure 3. Locator system context. Solid lines exist in the prototype; dashed lines are planned for CPSC 491.](../docs/design/diagrams/locator-context.png)

In Figure 3, the input to the locator is a set of recordings, one per hydrophone. For now these recordings are generated by `simulate.py`, which lets us place a whale at a known position and check the answer. The locator outputs a direction when it has two hydrophones and a distance when it has four. Two other parts of the system sit outside the locator: the AI detector from Goal 1, which decides which clips actually contain whale calls, and the Postgres database, which stores the results. Both connections are drawn as dashed lines because they will be built in CPSC 491.

The locator is split into four modules. `config.py` holds the shared settings, `simulate.py` creates fake recordings with a known answer, `tdoa.py` estimates direction, and `locate.py` estimates distance. We split the code this way so that each part can be tested on its own; for example, the direction code can be checked without running the distance code. Keeping every constant in `config.py` also means that a change, such as a new sample rate, happens in exactly one place.

![Figure 4. Data flow through the locator.](../docs/design/diagrams/locator-data-flow.png)

Figure 4 shows how data moves through the locator. Every path begins with `findDelay`, which uses cross-correlation to measure the delay between two recordings [6]. With two hydrophones, the delay goes to `delayToAngle`, which converts it into a direction. With four hydrophones, the delays go to `estimatePosition`, which uses least squares to find the whale's position, and the distance is computed from that position. The dotted lines show that `config.py` supplies settings to every step. Both diagrams were made for [task:#65](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/65).

To estimate direction, we assume the whale is far enough away that the sound arrives as a flat wave across both hydrophones. The extra distance the sound travels to reach the second hydrophone can be written two ways: as c·Δt, where c is the speed of sound and Δt is the measured delay, and as d·sin θ, where d is the spacing between the hydrophones and θ is the direction. Setting these equal gives θ = arcsin(c·Δt / d), with c = 1,500 m/s [5]. Because noise can push the ratio c·Δt / d slightly above 1 or below −1, which would give an impossible angle, the ratio is clipped to the range [−1, 1] first. For a sense of scale, one sample at 48 kHz corresponds to 3.125 cm of sound travel, which limits how precisely a delay can be measured.

Estimating distance takes more than one delay. For any guessed position (x, y), we can predict the delay each hydrophone should see relative to the first one as (rᵢ − r₁) / c, where rᵢ is the distance from the guess to hydrophone i. Least squares then searches for the (x, y) whose predicted delays best match the measured ones. Because this search can settle on a wrong answer, it is started from 36 different guesses around the array (12 directions at 20 m, 100 m and 500 m), and the best fit is kept. The distance reported is the distance from the center of the array to that point.

#### Worked Example

**Direction (smoke test: true 30°, 10 m spacing, 48 kHz)**

| Step | Calculation | Value |
|---|---|---|
| Extra path to far hydrophone | d · sin θ = 10 · sin 30° | 5.00 m |
| Delay | 5.00 m ÷ 1,500 m/s | 3.333 ms |
| Delay in samples | 3.333 ms × 48,000 | 160 samples |
| Back to angle | arcsin(1,500 × 0.003333 ÷ 10) = arcsin(0.5) | 30.0° |
| Code output | `python -m locator.smoke` | 30.0° |

For the direction case, we placed the whale at 30° from a pair of hydrophones spaced 10 m apart. The sound has to travel an extra 10 · sin 30°, or 5 m, to reach the far hydrophone. At 1,500 m/s, that extra 5 m takes 3.333 ms, which is 160 samples at 48 kHz. Working backward, 1,500 × 0.003333 ÷ 10 gives 0.5, and the arcsin of 0.5 is 30°, which is the angle we started with. When we ran `python -m locator.smoke`, the code also reported 30.0°, so the hand calculation and the code agree.

**Distance (smoke test: 45°, 100 m from the center of the 50 m square)**

| Step | Value |
|---|---|
| Array center | (25, 25) |
| Source position | (95.71, 95.71) |
| Distance to H1 (0,0), H2 (50,0), H3 (0,50), H4 (50,50) | 135.36 m, 106.07 m, 106.07 m, 64.64 m |
| Delays vs. H1, (rᵢ − r₁) / c | H2: −19.53 ms, H3: −19.53 ms, H4: −47.14 ms |
| Delays in samples | −937, −937, −2,263 |
| Code output | 100.4 m (0.4% error) |

For the distance case, we placed the whale 100 m from the center of the 50 m square at 45°, which puts it at (95.71, 95.71). Its distances to the four hydrophones are 135.36 m to H1, 106.07 m to H2 and H3, and 64.64 m to H4. Dividing each difference from H1 by 1,500 m/s gives delays of −19.53 ms for H2 and H3 and −47.14 ms for H4, or −937, −937 and −2,263 samples. The delays are negative because H1 is the farthest hydrophone, so every other hydrophone hears the call before H1 does. H2 and H3 have the same delay because the whale sits on the diagonal of the square, exactly the same distance from both of them. When we gave these recordings to the code, it estimated 100.4 m, which is only 0.4% away from the true distance of 100 m.

Several design decisions shaped the locator, and in each case we considered an alternative. We measure delays with cross-correlation instead of detecting the start (onset) of the call with a threshold, because threshold onset fails once the noise is loud enough to cross the threshold on its own. We find position with least squares instead of solving the closed-form hyperbolic equations, because the closed-form solution breaks down when the measured delays are noisy. We use four hydrophones in a 50 m square instead of three hydrophones 10 m apart, because in the same 288-case sweep the smaller array passed only 93 of 288 cases (32%) and was only reliable at about 25 m. Finally, we built the prototype on simulated data instead of real recordings, both because we do not have an array yet and because simulation gives us the true answer to compare against.

#### Alternatives Considered

This section builds on the key decisions above by comparing our approach with three common alternatives for locating a sound source.

**GCC-PHAT.** Knapp and Carter extended plain cross-correlation into a "generalized" cross-correlation that adds a weighting step before finding the peak [9]. The PHAT version of this weighting keeps only the phase of each frequency, which gives one sharp peak at the time delay. The Tufts team uses this method in their system [5]. The sharper peak makes the correct delay easier to pick out, but GCC-PHAT still only finds delays to the nearest whole sample, so it does not fix that limit on its own. We did not switch to it yet because plain cross-correlation already passed 19 of 20 scenarios. It is still worth testing in CPSC 491 on scenario 17, where the locator picked the wrong peak.

**Beamforming.** Beamforming does not measure one delay per hydrophone pair. It scans the incoming sound across every possible direction and picks the strongest one [11]. To avoid ambiguous results, the hydrophones need to be no more than half a wavelength (λ/2) apart, and the method works best with many closely spaced hydrophones; for example, Tran et al. estimated sperm whale bearings using beamforming on a densely sampled towed array [12]. At our highest frequency of 3 kHz, λ/2 is only 0.25 m, while our hydrophones are 10 m and 50 m apart and we use only two to four of them, so beamforming does not fit our array.

**Closed-form TDOA.** Chan and Ho solve for the source position directly from the hyperbolas defined by the time differences, with no iteration [10]. This method is fast and accurate when noise is low, but its accuracy breaks down once noise passes a certain threshold [10]. We did not choose it because our tests go up to noise as loud as the call itself, and least squares with 36 starting guesses kept working at that level.

Overall, the approach we built is simple and suits our small array, and GCC-PHAT is the alternative we plan to test next.

#### Implementation

The locator is written in Python using NumPy and SciPy, which provide cross-correlation and least squares out of the box, along with matplotlib for the demonstrations. Tests are written with pytest and run automatically through GitHub Actions. We chose Python partly because the detector team also uses it, which will make it easier to connect the two parts in CPSC 491.

`findDelay` computes the cross-correlation of two recordings with `scipy.signal.correlate` and gets the matching lag values from `correlation_lags` [7]. The lag with the highest correlation peak, divided by the sample rate, is the delay in seconds. `delayToAngle` clips the ratio c·Δt / d to [−1, 1] and applies arcsin to get the angle. `estimatePosition` uses `scipy.optimize.least_squares`, with the residuals expressed in milliseconds so the numbers stay in a convenient range for the solver [8]. To create test data, `simulate.py` generates a chirp (a sound that sweeps from 500 Hz to 3,000 Hz), shifts it to each hydrophone by the correct delay, and adds seeded noise to each recording.

Running `python -m locator.smoke` from the `prototype` folder prints one direction and one distance estimate; currently it reports 30.0° for a true direction of 30° and 100.4 m for a true distance of 100 m. `python -m locator.demo_direction` runs the interactive demonstration that Max built for Objective 2.3.

#### Key Code

```python
def findDelay(signalA, signalB):
    """Return how many seconds signalB lags signalA, using cross-correlation."""
    corr = correlate(signalB, signalA)
    lags = correlation_lags(len(signalB), len(signalA))
    delaySamples = lags[np.argmax(corr)]
    return delaySamples / SAMPLE_RATE
```

`findDelay` slides one recording past the other and picks the lag where they line up best, then turns that lag into seconds. The important choice is `argmax`, which always takes the single highest peak. This works well most of the time, but it is also the reason scenario 17 failed, since a noise spike made a higher peak than the real call.

```python
def delayToAngle(delayS, spacingM):
    ratio = np.clip(SPEED_OF_SOUND * delayS / spacingM, -1.0, 1.0)
    return float(np.degrees(np.arcsin(ratio)))
```

`delayToAngle` turns a delay into a direction using θ = arcsin(c·Δt / d). The ratio is clipped to [−1, 1] before arcsin is applied, because noise can push it slightly out of that range, and arcsin would then return NaN instead of an angle.

```python
    def mismatch(xy):
        return (predictedDelays(xy, hydrophones) - measured) * 1000   # in ms

    bestFit = None
    for angleDeg in range(0, 360, 30):
        for rangeM in (20, 100, 500):
            angleRad = np.radians(angleDeg)
            guess = [centerX + rangeM * np.sin(angleRad), centerY + rangeM * np.cos(angleRad)]
            fit = least_squares(mismatch, guess)
            if bestFit is None or fit.cost < bestFit.cost:
                bestFit = fit
```

This part of `estimatePosition` measures how far the predicted delays are from the measured ones and runs least squares from 36 starting guesses, 12 directions at 20 m, 100 m and 500 m, keeping the fit with the lowest cost. The mismatch is measured in milliseconds so the solver works with reasonably sized numbers, and the many starting points keep it from settling on a wrong answer close to its first guess.

#### Testing and Results

Because the recordings are simulated, we always know where the whale really is, so each test compares the locator's estimate to the true answer. Every requirement has at least one pytest test, and continuous integration runs the full suite on every pull request so that a change cannot quietly break an earlier result. All 49 prototype tests currently pass.

For the direction demonstration, we ran 20 scenarios that ranged from clean recordings to very heavy noise and from hydrophone spacings of 1 m to 20 m. Nineteen of the 20 scenarios passed (95%), well above the required 80%, and in every passing case the error was 1° or less. The one failure had a true direction of 55° with noise twice as strong as the call, and the locator estimated −4.7°. This happened because a spike in the noise produced a higher correlation peak than the real call, so `findDelay` picked the wrong delay.

#### Direction Scenario Results

| # | Scenario | True (°) | Noise | Spacing | Estimate (°) | Error (°) | Result |
|----|------------|------|------|------|-------|------|-------|
| 1 | Clean, far left | −75 | 0.00 | 10 m | −74.9 | 0.1 | Pass |
| 2 | Clean, left | −45 | 0.00 | 10 m | −44.9 | 0.1 | Pass |
| 3 | Clean, slightly left | −15 | 0.00 | 10 m | −15.0 | 0.0 | Pass |
| 4 | Clean, straight ahead | 0 | 0.00 | 10 m | 0.0 | 0.0 | Pass |
| 5 | Light noise, slightly right | 20 | 0.30 | 10 m | 19.9 | −0.1 | Pass |
| 6 | Light noise, right | 50 | 0.30 | 10 m | 50.0 | 0.0 | Pass |
| 7 | Light noise, far right | 80 | 0.30 | 10 m | 79.9 | −0.1 | Pass |
| 8 | Moderate noise, far left | −80 | 0.50 | 10 m | −80.9 | −0.9 | Pass |
| 9 | Moderate noise, left | −60 | 1.00 | 10 m | −60.0 | 0.0 | Pass |
| 10 | Moderate noise, right | 35 | 1.00 | 10 m | 35.1 | 0.1 | Pass |
| 11 | Moderate noise, wide right | 65 | 1.00 | 10 m | 65.0 | 0.0 | Pass |
| 12 | Heavy noise, left | −50 | 1.50 | 10 m | −49.7 | 0.3 | Pass |
| 13 | Heavy noise, right | 25 | 1.50 | 10 m | 25.3 | 0.3 | Pass |
| 14 | Heavy noise, wide right | 70 | 1.50 | 10 m | 69.1 | −0.9 | Pass |
| 15 | Very heavy noise, near ahead | 10 | 2.00 | 10 m | 9.7 | −0.3 | Pass |
| 16 | Very heavy noise, left | −30 | 2.00 | 10 m | −30.4 | −0.4 | Pass |
| 17 | **Very heavy noise, right** | **55** | **2.00** | **10 m** | **−4.7** | **−59.7** | **Fail** |
| 18 | 5 m spacing, moderate noise | 40 | 1.00 | 5 m | 40.5 | 0.5 | Pass |
| 19 | 20 m spacing, moderate noise | −20 | 1.00 | 20 m | −19.9 | 0.1 | Pass |
| 20 | 1 m spacing, light noise | 60 | 0.50 | 1 m | 61.0 | 1.0 | Pass |

*Table: 20 direction scenarios from `python -m locator.scenarios`. Pass = within 15°. 19 of 20 passed (95%).*

We chose the 20 scenarios before running them, starting with clean recordings and adding noise step by step until it went past what we expected the method to handle, then changing the hydrophone spacing. The largest error in a passing scenario was 1.0°, in scenario 20, where the hydrophones were only 1 m apart. The one failure was not a small drift away from the answer. The locator picked the wrong peak entirely, so the estimate was off by almost 60°, which means the failure is all-or-nothing rather than gradual.

For distance, the locator stayed within 10% of the true distance across the full required range of 25 m to 500 m. We also ran a wider sweep of 288 cases, combining 8 distances, 12 directions and 3 noise levels, and 284 of them passed (98.6%).

#### Distance Sweep

![Figure 5. Distance error in the 288-case sweep.](../docs/design/diagrams/locator-distance-sweep.png)

| Noise level | Cases passed |
|---|---|
| 0.0 (none) | 96 / 96 |
| 0.3 | 95 / 96 |
| 1.0 (as loud as the call) | 93 / 96 |
| **Total** | **284 / 288 (98.6%)** |

| Failed case | Direction | Noise | Estimate | Error |
|---|---|---|---|---|
| 500 m | 60° | 1.0 | 401.1 m | −19.8% |
| 500 m | 180° | 0.3 | 550.5 m | +10.1% |
| 500 m | 180° | 1.0 | 607.5 m | +21.5% |
| 500 m | 270° | 1.0 | 352.9 m | −29.4% |

*Table: from `python -m locator.sweep` (distances 25–500 m, directions every 30°, noise 0, 0.3, 1.0).*

Every failure happened at 500 m, which is the edge of the required range. The error grows with distance because, from far away, the sound reaches the 50 m array as an almost flat wave, so the delays barely change as the whale moves farther out, and a small timing error turns into a large distance error. All cases from 25 m to 300 m passed at every noise level.

#### Layout Comparison

We first tested the locator with three hydrophones placed 10 m apart. Because the distance estimates were unreliable, we compared that layout against four hydrophones arranged in a 50 m square. Both layouts were run through the same 288-case sweep (8 distances × 12 directions × 3 noise levels) using the same random seeds and the same code, so the only difference between the two runs is the hydrophone layout.

![Figure 6. Hydrophone layout comparison.](../docs/design/diagrams/locator-layout-comparison.png)

| Distance | 3 hydrophones, 10 m apart | 4 hydrophones, 50 m square |
|---|---|---|
| 25 m | 32 / 36 | 36 / 36 |
| 50 m | 16 / 36 | 36 / 36 |
| 75 m | 12 / 36 | 36 / 36 |
| 100 m | 13 / 36 | 36 / 36 |
| 150 m | 8 / 36 | 36 / 36 |
| 200 m | 5 / 36 | 36 / 36 |
| 300 m | 3 / 36 | 36 / 36 |
| 500 m | 4 / 36 | 32 / 36 |
| **Total** | **93 / 288 (32%)** | **284 / 288 (99%)** |

*Table: same 288-case sweep run on each layout. Cases within 10% of the true distance.*

Figure 6 shows both layouts drawn to scale on the left, and on the right it shows the percentage of the 36 cases at each distance that landed within 10% of the true distance. The three-hydrophone layout did well at 25 m (32/36), but it fell to 16/36 at 50 m and kept getting worse after that. It finished at 93/288 overall, and its worst misses were off by hundreds of percent or more. The 50 m square passed all 36 cases at every distance through 300 m and only dropped at 500 m, where it got 32/36, for 284/288 overall.

A wider array works better because the locator gets distance from how curved the sound wave is when it reaches the array. A wider array sees more of that curve. The distance error grows roughly with distance² ÷ array size², so making the array 5× wider makes it about 25× less sensitive to timing error. Having four hydrophones also beats having three. Three hydrophones give two time delays to solve for two unknowns (x and y), which leaves nothing to check the answer against. Four hydrophones give three delays, so there is one extra measurement to check against. We did not save the original three-hydrophone layout, so this comparison uses an L shape at (0, 0), (10, 0), and (0, 10). A triangle layout gave about the same result (82/288).

These results have limits. Every test so far uses simulated recordings with perfect timing between hydrophones, which real equipment will not have. We have also not yet tested at the 2 kHz sample rate used by one of our datasets ([task:#50](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/50)). At that rate, one sample corresponds to 0.75 m of sound travel, and a quick test showed distance accuracy dropping to 25 of 40 cases without interpolation. The test chirp also sweeps up to 3,000 Hz, which is above the 1 kHz limit a 2 kHz recording can capture, so the simulation itself will need to change for that dataset. The next steps for CPSC 491 are adding sub-sample interpolation, testing on real recordings, and connecting the locator to the detector.

#### Delay Resolution and Sample Rate

| | 48 kHz (simulation) | 2 kHz (dataset, [task:#50](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/50)) |
|---|---|---|
| Sound travel per sample | 3.125 cm | 75 cm |
| Max delay, 10 m pair | 320 samples | 13 samples |
| Max delay, 50 m pair | 1,600 samples | 67 samples |
| Angle error from 1-sample miss at 0° (10 m) | 0.18° | 4.3° |
| … at 30° | 0.21° | 5.1° |
| … at 60° | 0.36° | 10.2° |
| Highest frequency recordable (Nyquist) | 24 kHz | 1 kHz |

At 48 kHz, missing the delay by one sample changes the angle by less than half a degree, but at 2 kHz the same mistake costs 4.3° straight ahead and 10.2° at 60°, which uses up most of the 15° limit from a single sample. The 2 kHz rate also cannot record anything above 1 kHz, so most of our 500 Hz to 3,000 Hz test chirp could not even be represented in that dataset. In a preliminary test that is not yet in the repository, distance accuracy at 2 kHz without interpolation dropped to 25 of 40 cases. This is why sub-sample interpolation is the first task we plan to take on in CPSC 491.

#### Development History

The locator did not start out in its current form. In Sprint 1, our objectives were written too loosely, so after instructor feedback ([#7](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/7)) we rewrote them as measurable results, folded Objective 2.5 into 2.1, and filed the Goal 2 epic with one story for each of Objectives 2.1 through 2.4 (PR #19). Sprint 1 itself was rough for us. Most of the proposal work happened in a shared Google Doc instead of the repository, and the issues were created after the sprint had already ended. The instructor's Sprint 1 evaluation on October 14 also pointed out that our stories had no milestone or owner, so we moved the stories for Objectives 2.1 through 2.4 into Sprint 2 and gave each one an owner, a priority and story points. The branches in the repository show the order the locator was built in: direction first (`feature/15-direction-estimate`), then distance (`16-distance-estimate`), then the seawater speed of sound (`18-seawater-speed-of-sound`), then Max's scenario demonstration (`17-direction-scenarios-demo`), followed by the prototype cleanup (`42-prototype-cleanup`), the design document (`49-locator-design`) and finally this section (`89-locator-section`). Building the locator also meant learning math that was new to me. Before I could understand how the locator worked or help build it, I had to learn ideas I had not used in my classes, such as time difference of arrival, cross-correlation and least squares. I learned them by watching YouTube videos, taking notes and working through practice problems until I was confident in my calculations, and I had Claude double-check my work. The biggest design change came during the distance work. We first tried three hydrophones 10 m apart, but that layout was only reliable at about 25 m (93 of 288 cases overall in the layout comparison), so we switched to four hydrophones in a 50 m square. One issue is still open: [task:#50](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/50), the 2 kHz sample rate, which we found only after the prototype was built and which is now the first item in our CPSC 491 plan.

#### CPSC 491 Plan for the Locator

| Work item | Why | How it will be tested |
|---|---|---|
| Sub-sample delay (parabolic interpolation around the correlation peak) | Recover precision at 2 kHz ([task:#50](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/50)) | Rerun scenarios + sweep at 2 kHz; target same pass rates as 48 kHz |
| Band-limited test call for 2 kHz | Current chirp goes above the 1 kHz Nyquist limit | Unit test: simulated call has no energy above fs/2 |
| Run on real multi-hydrophone recordings | Prove it works outside simulation | Compare against any dataset with known source positions |
| Connect to the detector (Goal 1) | Only locate clips flagged as whale calls | Integration test: detector output → locator → result |
| Save located calls to Postgres | Store results with the call | Test that a located call row has direction/distance filled |
| Depth (3-D) and sound-speed profile | Out of scope this semester | Needs hydrophones at multiple depths |

Sub-sample interpolation comes first, because the real dataset we plan to use is recorded at 2 kHz and, at that rate, the delays are not precise enough for the direction or distance targets. Until the delays are fixed, running on real recordings, connecting to the detector, and saving results would only pass imprecise locations further down the system.

#### Detector-to-Locator Handoff

The handoff connects the Goal 1 detector to the locator. It is planned for CPSC 491 and appears as the dashed line to the detector in Figure 3.

**What the detector passes in.** `whale_detector.py` writes each detected call as an event with a `start_s`, an `end_s`, and a `peak_prob`. Separately, `save_call.py` saves one WAV file per hydrophone and returns its `timestamp`, `hydrophone_id`, and `filepath`.

**What the locator needs.** The locator needs the same time window from every hydrophone (at least 2 for direction and 4 for distance), along with the position of each hydrophone. All of the recordings must also be on the same clock, or the time delays between them will be wrong.

**What the locator returns.** With two hydrophones, the locator returns a direction in degrees. With four, it returns an (x, y) position and a distance in meters.

**What gets saved to Postgres.** The database schema in `db/init/schema.sql` has four tables: `species_classes`, `audio_sources`, `audio_files`, and `annotations`. Detector results would fit in `annotations`, which stores the start and end time and a `confidence_score`. No table has location columns yet, so we plan to add a new `localizations` table with `annotation_id`, `direction_deg`, `x_m`, `y_m`, `distance_m`, and `n_hydrophones`. Each row links back to the detection it came from through `annotation_id`. Keeping the location values in their own typed columns, instead of inside `annotations.metadata`, makes them easier to query and validate.

**Open problems.** Right now the detector runs on a single channel, but the locator needs every channel. Nothing handles clock sync between the hydrophones yet either. To test the handoff, we will run an integration test that takes detector output, sends it through the locator, and checks the row saved to the database, as listed in the CPSC 491 plan table. This section was written under [task:#89](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/89).

### Goal 3: Database

*Author: Max Kwatcher*

#### Requirements

The database is the part of the system that remembers what was heard. It is Goal 3 of the project, and it stores the details of every recording, the labeled calls and noises the detector (Goal 1) learns from, and the calls the system detects and locates. Without it, the detector and the locator would each keep their own files, and nobody could ask which recording a detected call came from or where that call was located. The work is split into five user stories, one for each objective in Section 2: the schema design (Objective 3.1), a reproducible setup (Objective 3.2), loading recordings (Objective 3.3), giving the detector its training data (Objective 3.4), and saving the system's results (Objective 3.5). The full specification is in [docs/specs/goal-3-database.md](../docs/specs/goal-3-database.md), and each story links to its issue on GitHub.

For this project, the database is a Postgres 16 server running in a local Docker container, created from the schema and seed scripts in `db/init/`. The audio itself is kept as files on disk, and the database records where each file is and what it contains. Several things are deliberately left out: hosting the database anywhere except a local container, user accounts and access control, a user interface or web API for researchers, real-time writes from live hydrophones, and backups of real research data. A single team running a prototype does not need them yet, and none of the goals in Section 2 depend on them.

The database has ten functional requirements, each tied to a story. The schema must hold species and noise classes, recording sources, audio files, annotations and located calls (Objective 3.1). A fresh clone must create the database, with every table and seed row, from one documented command (Objective 3.2). The ingestion script must register each file with its source, format, duration, sample rate, channel count and checksum, must not register the same file twice, and must load at least 200 labeled clips for each of at least three whale species and a noise class (Objective 3.3). The detector must be able to read clips filtered by class and split, with 80–85% of clips used for training and no file appearing in more than one split (Objective 3.4). Finally, every detected call must be saved with its timestamp and hydrophone ID, every located call with its direction and distance, and the database must reject invalid rows, such as an annotation that ends before it starts (Objective 3.5).

The database also has four non-functional requirements. The database name, user and password come from environment variables, so no real credentials are committed. Audio stays outside the database, with only its path and an MD5 checksum stored, because recordings are large and the checksum shows when a file has changed. The rules for valid rows are enforced by the database itself rather than only in Python, because the ingestion script, the detector and the locator will all write to it, and any of them could make a mistake. Finally, every functional requirement will have an automated test that runs on every pull request.

#### Requirements Traceability

The table below ties each requirement to its story and records where it stands today. Unlike the locator, the database has no automated tests yet, so the last column says what exists in the repository rather than a test result.

| Req. | Requirement (short) | Story | Where it stands |
|-------|-------------|------|-------|
| FR-1 | Tables for classes, sources, files, annotations, located calls | Objective 3.1 ([story:#96](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/96)) | Four of five tables exist in `db/init/schema.sql`; `localizations` is designed but not written |
| FR-2 | One command creates the database from a fresh clone | Objective 3.2 ([story:#97](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/97)) | `docker_compose.yaml` and `db/init/` exist; not yet verified on two machines |
| FR-3 | Ingestion registers each file's details and label | Objective 3.3 ([story:#98](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/98)) | Not started |
| FR-4 | Re-ingesting a file adds no duplicate | Objective 3.3 | `storage_path` is unique in the schema; no ingestion script yet |
| FR-5 | ≥ 200 labeled clips per class, ≥ 3 species and a noise class | Objective 3.3 | Five classes seeded; no clips loaded |
| FR-6 | Read clips by class and split | Objective 3.4 ([story:#99](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/99)) | `split` column exists; no data-access code yet |
| FR-7 | 80–85% train; no file in two splits | Objective 3.4 | Not started |
| FR-8 | Save detected calls with timestamp and hydrophone ID | Objective 3.5 ([story:#100](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/100)) | Fields exist (`recorded_at`, `start_time_seconds`, `source_id`); detector not connected |
| FR-9 | Save located calls in `localizations` | Objective 3.5 | Planned for CPSC 491 |
| FR-10 | Reject invalid rows | Objective 3.5 | `CHECK`, `UNIQUE` and foreign-key rules in `schema.sql` cover every case except a localization with no detection, which needs the new table; untested |
| NFR-1 | Credentials from environment variables | Objective 3.2 | Met: `docker_compose.yaml` reads them, with examples in `prototype/.env.example` |
| NFR-2 | Audio outside the database, path and checksum stored | Objective 3.1 | Met by the schema (`storage_path`, `md5_checksum`) |
| NFR-3 | Rules enforced by the database | Objective 3.5 | Met by the schema for the four existing tables |
| NFR-4 | Every FR tested in CI on each PR | all | Not started; CI has no Postgres service |

#### Design

The database sits in the middle of the system. Recordings and labels come in from public datasets, the detector reads its training data out and writes detected calls back in, and in CPSC 491 the locator will add the position of each call. Figure 7 shows these connections.

![Figure 7. Database system context. The container and schema exist; every connection to them is planned.](../docs/design/diagrams/database-context.png)

In Figure 7, every arrow is dashed because nothing is connected to the database yet: the detector's converters read audio straight from folders, and the locator works on simulated recordings in memory. The database itself is a Docker container named `whale_db` that keeps its data in a volume, so it survives restarts. When the container starts with an empty volume, Postgres runs the scripts in `db/init/` in alphabetical order: `schema.sql` creates the tables and `seed.sql` adds the five starting classes (humpback, blue and North Atlantic right whales, boat noise, and ambient ocean noise).

![Figure 8. Database ER diagram. Solid relationships exist in `db/init/schema.sql`; the dashed relationship and the `localizations` table are planned for CPSC 491.](../docs/design/diagrams/database-er.png)

Figure 8 shows the four existing tables and the planned fifth. `species_classes` is the list of labels the detector learns to tell apart. It holds whale species and noise types in one table, separated by a `category` column, because the detector treats boat noise as a class just like a species. `audio_sources` says where a recording was made, and only the station name is required, so a dataset that does not publish its location can still be loaded. `audio_files` is a registry of recordings: it stores each file's path, format, duration, sample rate, channel count and checksum, but not the audio itself. `annotations` holds one labeled stretch of a recording, with its class, start and end time, an optional confidence score, and the `split` the clip belongs to. The planned `localizations` table will hold the direction, position and distance the locator works out, with each row linked back to its detection through `annotation_id`.

![Figure 9. Data flow through the database. Solid arrows are relationships in the schema; dashed arrows are planned.](../docs/design/diagrams/database-data-flow.png)

Figure 9 shows how data will move through the tables. Ingestion registers each file in `audio_files` and its labels in `annotations`. Training reads `annotations` filtered by class and split, and uses each file's path to find the audio. When the detector hears a call, it adds a new annotation. The call's timestamp is the file's `recorded_at` plus the annotation's start time, and its hydrophone is the file's `audio_sources` row, which gives Objective 1.5 the timestamp and hydrophone ID it needs. All three diagrams are written in Mermaid, with their editable sources in `docs/design/diagrams/`, and the full design is in [docs/design/database-design.md](../docs/design/database-design.md).

#### Key Decisions

Several decisions shaped the database, and in each case we considered an alternative. We keep the audio as files and store only their paths, instead of storing the audio inside the database, because recordings are large and the detector's code already reads audio from files. We use Postgres instead of a single-file database such as SQLite, because the schema relies on enumerated types, `CHECK` rules and JSONB, and several programs will write to it at once; running it in Docker gives every teammate the same setup. We keep species and noise in one table instead of two, so that adding a class is adding a row. We store detector results in the same `annotations` table as human labels, because they have the same shape, which lets a reviewed detection be reused as a label. We put location values in their own `localizations` table instead of in `annotations.metadata`, because most annotations never get a location, and typed columns are easier to query and check than JSON. We store each clip's split on the annotation, instead of choosing it each time training runs, so that test clips are never used for training by accident. Finally, we enforce the rules for valid rows in the database instead of only in Python, because every program that writes to it is covered at once.

#### Running It

From the root of the repository, `docker compose -f docker_compose.yaml up -d` starts the database, and `docker exec -it whale_db psql -U dev_user -d whale_acoustics -c "SELECT common_name FROM species_classes;"` lists the five seeded classes. The `-f` flag is needed because Docker does not find a file named `docker_compose.yaml` on its own. Because the scripts in `db/init/` only run on an empty volume, `docker compose -f docker_compose.yaml down -v` deletes the data so the database can be created again from scratch.

#### Known Limits

The largest open problem is that the schema describes a recording station, not an array. An audio file has one source and one channel count, but the locator needs recordings from several hydrophones heard at the same moment, and nothing yet groups those recordings or keeps their clocks aligned. This is the same open problem noted in the detector-to-locator handoff above, and it has to be settled before `localizations` can be written. Other limits are smaller. Nothing in `annotations` says whether a row is a human label or a detector result. Schema changes only reach a new database, so adding `localizations` to an existing one will need its volume deleted or a migration step. The setup also disagrees with itself in two places: the compose file's default password differs from the one in `prototype/.env.example`, and that example file sits in `prototype/` while the compose file reads `.env` from the repository root. Finally, nothing has been loaded yet, so the database holds only the five seeded classes.

#### Development History

I designed the database schema using the free version of Claude during sprint 2. To my knowledge, not much has changed about the schema except that it will need to be adapted to handle multiple recordings from multiple hydrophones. A potential fix would be to find a way to condense the multiple recordings to a single audio file, but I am uncertain if that would be a sufficient solution. The most recent design and spec documents I have generated with the paid version of Claude. Using both the free and paid versions on this project has definitely taught me a great deal about the efficacy and usefulness of these tools, and I am quite impressed with what they are capable of. I have built several databases between personal projects, work related projects, and school projects, so to be able to offload that task to a tool and get usable output was quite impressive.

#### CPSC 491 Plan for the Database

| Work item | Why | How it will be tested |
|---|---|---|
| Database setup on every machine | Every teammate needs the same database (Objective 3.2) | Fresh clone on two team members' machines creates it with one command |
| Finish the schema design | Decide how a hydrophone array is stored (Objective 3.1) | ER diagram matches `schema.sql` table for table |
| Ingestion script | Load recordings repeatably (Objective 3.3) | One file and its label load in; re-running adds no duplicate |
| Load the dataset | The detector needs at least 200 clips per class (Objectives 1.1, 3.3) | Count of labeled clips per class |
| Training-data access and splits | The detector reads clips by class and split (Objective 3.4) | 80–85% train; no file in two splits |
| Save detected and located calls | Store the system's results (Objective 3.5) | A saved row has its required fields filled |
| Database tests in CI | Keep the rules checked as the schema changes (Objective 3.5) | Invalid rows are rejected in tests that CI runs against Postgres |

Setting up the database and settling the schema come first, because the ingestion script, the training split and the saved results all depend on tables that will not change under them. The hours and owners for each item are in Section 6.

### Planned activities — the work items

| Issue | Type | Activity | Parent | Owner | Sprint |
|---|---|---|---|---|---|
| [task:#20](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/20) | task | Write the Sprint 1 review | — | Aylani | Sprint 1 |
| [task:#24](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/24) | task | Fix Goal 1 link formatting | Goal 1 | Isabel | Sprint 1 |
| [task:#25](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/25) | task | Fix Goal 2 link formatting | Goal 2 | Isabel | Sprint 1 |
| [task:#26](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/26) | task | Comparative analysis (§1.1) | — | Matt | Sprint 1 |
| [task:#33](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/33) | task | Merge main back into develop | — | Aylani | Sprint 1 |
| [task:#29](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/29) | task | Finish the Sprint 1 review | — | Aylani | Sprint 2 |
| [task:#31](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/31) | task | Fill meetings attended in the Sprint 1 review | — | Aylani | Sprint 2 |
| [task:#35](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/35) | task | Release 0.1 to main | — | Aylani | Sprint 2 |
| [task:#41](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/41) | task | Write the Goal 2 specification | Goal 2 | Aylani | Sprint 2 |
| [task:#42](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/42) | task | Clean up prototype/ for a fresh-machine setup | Goal 2 | Aylani | Sprint 2 |
| [task:#49](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/49) | task | Locator design doc | Goal 2 | Aylani | Sprint 3 |
| [task:#50](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/50) | task | Locator works at the dataset's sample rate | Goal 2 | Aylani | Sprint 3 |
| [task:#51](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/51) | task | Fix reference [1] in the prototype README | Goal 2 | Aylani | Sprint 3 |
| [task:#52](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/52) | task | Sprint 3 review | — | Aylani | Sprint 3 |
| [task:#53](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/53) | task | List work items in proposal §4 | — | Aylani | Sprint 3 |
| [task:#66](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/66) | task | Create a diagram of the database | #57 | Max | Sprint 3 |
| [task:#67](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/67) | task | Diagram demonstrating the full working model | #57 | — | Sprint 3 |
| [task:#75](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/75) | task | Make test scenarios for Objective 2.3 | Objective 2.3 | Max | Sprint 4 |
| [task:#76](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/76) | task | Run the locator through the test scenarios | Objective 2.3 | Max | Sprint 4 |
| [task:#77](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/77) | task | Build a demo of the direction detection logic | Objective 2.3 | Max | Sprint 4 |
| [task:#56](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/56) | task | Fill the database with whale calls, ambient noise and boat noise | Objective 1.1 | — | Sprint 4 |
| [task:#87](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/87) | task | Add additional goals to proposal §2 | — | Max | Sprint 4 |
| [task:#101](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/101) | task | Write the Goal 3 specification | Goal 3 | Max | Sprint 4 |
| [task:#102](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/102) | task | Database design doc | Goal 3 | Max | Sprint 4 |
| [task:#104](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/104) | task | Section 4 introduction | — | Max | Sprint 4 |
| [task:#107](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/107) | task | Add more to Section 4 Goal 1 of proposal | Goal 1 | Matt | — |
| [task:#109](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/109) | task | Address instructor feedback on the proposal for the Final | — | — | Sprint 4 |
| [task:#57](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/57) | task | Create diagrams of the project | — | — | — |
| [task:#61](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/61) | task | Remerge main into develop | — | — | — |
| [task:#68](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/68) | task | §3: Design and diagrams | — | — | — |
| [task:#71](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/71) | task | Fill section 4 of the proposal | — | Max | — |
| [task:#84](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/84) | task | Add the environment and resources for the AI | — | Matt | — |
| [task:#23](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/23) | task | Update the README.md file | — | Max | Sprint 1 |
| [task:#47](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/47) | task | Merge develop in to main | — | Max | — |
| [task:#58](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/58) | task | Create a diagram of the AI | Goal 1 | Matt | Sprint 3 |
| [task:#63](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/63) | task | Write the specifications file for the AI detector | Goal 1 | Matt | Sprint 3 |
| [task:#65](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/65) | task | Create diagram for locator | Goal 2 | Aylani | Sprint 3 |
| [task:#69](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/69) | task | Create design files | — | — | Sprint 3 |
| [task:#70](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/70) | task | AI Detector Design | Goal 1 | Matt | Sprint 3 |
| [task:#73](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/73) | task | Fix the Locator Design Doc | Goal 2 | Isabel | Sprint 3 |
| [task:#81](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/81) | task | Write the proposal's abstract | — | Matt, Max | Sprint 4 |
| [task:#86](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/86) | task | Update proposal lua script | — | Aylani | Sprint 4 |
| [task:#89](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/89) | task | Write the Goal 2 locator section of proposal §4 | Goal 2 | Aylani | Sprint 4 |
| [task:#91](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/91) | task | Write proposal §5 Project Outcomes and §7 AI Usage | — | Isabel | Sprint 4 |
| [task:#92](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/92) | task | Write proposal §3 Proposed Approaches | — | Max | Sprint 4 |

## 5. Project Outcomes
When completed, the Whale Identification and Location System (WILS) will provide researchers and conservation organizations with a tool for detecting whale vocalizations and estimating whale locations using acoustic data. The completed system will include a whale-call detection component, a localization component for estimating whale position, and a database for storing recordings, detection results, and related metadata. Final deliverables will include the source code, database files, project documentation, installation instructions, final reports, and the team GitHub repository containing all project artifacts. 

The repository currently includes prototype v0, which demonstrates the basic end to end workflow of processing whale audio data through the system. The prototype validates the project's core concept by showing that whale recordings can be analyzed automatically and prepared for future localization functionality. Users can run the prototype by cloning the repository, installing the required dependencies, and following the instructions provided in the repository documentation. 


**Goal 2: Locator.** When finished, the locator will take a detected whale call recorded on several hydrophones and report the direction and distance it came from, so researchers can track whales over time and ships can be warned away from them. Its deliverables are the locator source code in `prototype/locator/`, its pytest suite, the scripts that run the scenario and sweep tests, the Goal 2 design document and specification, and, by the end of CPSC 491, located calls saved to the Postgres database in a new `localizations` table. Prototype v0 already works on simulated recordings: it estimates direction within 15° in 19 of 20 scenarios and distance within 10% from 25 m to 500 m in 284 of 288 cases, though it is not yet connected to the detector or the database. To run it, open the `prototype/` folder and run `python -m locator.smoke`, which prints one direction and one distance estimate, or `python -m pytest -q tests` to run all 49 tests, while `python -m locator.scenarios` and `python -m locator.sweep` reproduce the results tables in §4.

**Goal 3: Database.** When finished, the database will hold every recording's details, the labeled calls the detector trains on, and the calls the system detects and locates, so that researchers and the other components share one record of what was heard and where it came from. Its deliverables are `docker_compose.yaml` and the schema and seed scripts in `db/init/`, the ingestion script and data-access code, their tests, the Goal 3 specification and design document with its ER diagram, and a database loaded with at least 200 labeled clips for each of at least three whale species and a noise class. Prototype v0 already creates the empty database with its four tables and five seeded classes, though nothing is loaded into it yet and the detector and locator are not connected to it. To run it, start it from the repo root with `docker compose -f docker_compose.yaml up -d`, then run `docker exec -it whale_db psql -U dev_user -d whale_acoustics -c "SELECT common_name FROM species_classes;"` to list the seeded classes.

## 6. Project Timeline

| Task (objective) | Milestone | Owner | Est. hours | Spring phase |
|---|---|---|---|---|
| Commit the missing detector files and tests (Objectives 1.2–1.4) | The three detector tests run from a fresh clone | Matthew Brambila | 4 | Phase 1 (weeks 1–3) |
| Agree on the clip sample rate with the locator | Integration test: clip rate equals the locator's expected rate, or is converted in one defined place | Matthew Brambila + Aylani Tran | 4 | Phase 1 (weeks 1–3) |
| Train the blue and right whale models and test species identification (Objective 1.3, #11) | Correct species for at least 75% of held-out clips | Matthew Brambila | 14 | Phases 2–3 (weeks 4–9) |
| Retest quiet water and boat noise on real recordings (Objectives 1.2 and 1.4, #10, #12) | At least 80% (quiet water) and 85% (boat noise) accuracy on held-out clips | Matthew Brambila | 14 | Phases 2–3 (weeks 4–9) |
| Run several species models at once | Each model fires on its own species; cross firing and CPU load measured | Matthew Brambila | 10 | Phase 3 (weeks 7–9) |
| Edge speed and long-run stability | Real-time factor under 1; 24–72 hour soak test completed | Matthew Brambila | 10 | Phase 4 (weeks 10–13) |
| Fault handling | Recovers from a lost interface, a full disk and a power cycle, and logs the gaps | Matthew Brambila | 8 | Phase 4 (weeks 10–13) |
| **Total (detector)** | | | **64** | |
| Sub-sample delay interpolation (#50) | Scenarios and sweep pass at 2 kHz at the same rates as 48 kHz | Aylani Tran | 10 | Phase 1 (weeks 1–3) |
| Band-limited test call for 2 kHz | Simulated call has no energy above 1 kHz | Aylani Tran | 4 | Phase 1 (weeks 1–3) |
| Test GCC-PHAT against plain cross-correlation | Scenario 17 rerun with both; pick one | Aylani Tran | 8 | Phase 2 (weeks 4–6) |
| Run on real multi-hydrophone recordings | Locator results on a dataset with known source positions | Aylani Tran | 20 | Phases 2–3 (weeks 4–9) |
| Detector-to-locator handoff | Integration test: detector output → locator → result | Aylani Tran + detector owner | 12 | Phases 3–4 (weeks 7–10) |
| `localizations` table in Postgres | A located call row has direction and distance filled | Aylani Tran + database owner | 8 | Phase 4 (weeks 10–13) |
| **Total (locator)** | | | **62** | |
| Database setup on every machine (Objective 3.2) | A fresh clone creates the database with one documented command on two team members' machines | Max Kwatcher | 6 | Phase 1 (weeks 1–3) |
| Finish the schema design (Objective 3.1) | ER diagram matches `schema.sql`; how an array of hydrophones is stored is decided | Max Kwatcher + Aylani Tran | 8 | Phase 1 (weeks 1–3) |
| Ingestion script (Objective 3.3) | One file and its label load in, and re-running adds no duplicates | Max Kwatcher | 14 | Phases 1–2 (weeks 1–6) |
| Load the dataset (Objective 3.3) | At least 200 labeled clips for each of at least three species and a noise class | Max Kwatcher + Matthew Brambila | 12 | Phase 2 (weeks 4–6) |
| Training-data access and splits (Objective 3.4) | Detector reads clips by class and split; 80–85% train; no file in two splits | Max Kwatcher + Matthew Brambila | 12 | Phases 2–3 (weeks 4–9) |
| Save detected calls (Objective 3.5) | A detected call row has its timestamp and hydrophone ID | Max Kwatcher + Matthew Brambila | 8 | Phase 3 (weeks 7–9) |
| Database tests in CI (Objective 3.5) | Bad rows (end before start, confidence outside 0–1, duplicate path) are rejected, and CI runs the tests against Postgres | Max Kwatcher | 10 | Phases 3–4 (weeks 7–13) |
| **Total (database)** | | | **70** | |

### Conclusion

*Author: Max Kwatcher*

In conclusion, our project seeks to leverage modern technology to reduce the cost of accurately identifying and tracking whales. Because existing methods require either human labor and/or additional tools or vessels such as high-powered cameras or planes and boats, current counting strategies are costly. Especially since researchers often have limited budgets with which to operate, WILS seeks to close this gap and provide a system that can accurately identify, locate, and track whales for the purposes of research and conservation. By leveraging a deep learning model, we aim to be able to automatically identify whale calls with a high degree of accuracy and then measure their location from the recordings captured by the hydrophones. Our prototype currently passes 19 out of 20 test cases showing that we have a good grasp of the math involved, but this is all based on generated data for the moment. Because we are working with testing data, we still have much work ahead of us in order to bring this project to fruition. However, I feel strongly that our project has a solid foundation and will provide a great deal of value to both researchers and conservationists, so I look forward to finishing what we have started and provide a valuable system to the scientific community. 

## 7. AI Usage

**Aylani Tran (Goal 2 locator).** I used Claude (Anthropic) from Sprint 2 through Sprint 4. While learning the math behind the locator, I worked the calculations myself, and Claude checked them, then checked my math again. In Sprint 2, Claude wrote the first version of the locator code and its tests, and I read through them to understand how each part worked. From Sprint 3 on, I wrote the code myself and used Claude only to review it and explain errors. Claude drafted most of the Goal 2 design doc and specification. I then rewrote parts of them, corrected details that did not match our setup, such as the dataset's sample rate, and added the open questions for the team. For this proposal section, Claude made an outline of what information I needed and where it went, and drafted the placeholder paragraphs, which I then edited and added to. I also used Claude for small tasks, like writing PR descriptions and commit messages. Approximately, Claude assisted with about 40% of the Sprint 2 locator code and tests, 10% of the Sprint 3–4 code, 30% of the design doc and spec, and 30% of my parts of this proposal. To check its work, I ran the tests and scripts myself and matched the numbers they gave against my own hand calculations before committing anything.

**Isabel Gargallo** I used Copilot during Sprint 2 through Sprint 4 to assist with proposal drafting, editing, and project documentation task. Approximately 20% of proposal-related work was AI-assisted, primarily for organizational suggestions, wording improvements, and revision support. All final text was reviewed, edited and validated against course requirements and repository documentation before submission. 

**Max Kwatcher (Goal 3 database)** I used Claude from Sprint 2 through Sprint 4 as well. Until this sprint, I was using Claude purely in the context of a chat window and then moving files and content around by hand. For this sprint I took the plunge and purchased a monthly subscription allowing Claude to directly manipulate the project repo and its files. Using Claude I generated the various design and specification documents related to the database. Claude also helped guide me in terms of keeping track of where I needed to make changes especially with regards to the proposal. Like Lani, I also used Claude to draft pull request messages which I found to be a particular timesaver after writing them by hand for the two sprints I did not have a paid subscription. 

**Matthew Brambila (Goal 1 AI Detector).** I used Claude from Sprint 2 to Sprint 4. As I was inexperienced with machine learning, I had Claude take the lead in developing the code, while trying to figure out why it built the detector the way it did. I learned that part of how it worked was reliant on the frequencies it would need to hear, so I made sure I did research on the three whale species in regards to their calls. This research included what frequencies they exist at and how long the length of each individual noise lasts for in that species. I also used Claude to write the test files for the created models to ensure they are passing the functional requirements. Claude also explained what would still need to be completed in CPSC 491 to get the project fully online. Sprint 2 saw the most use with about 70% being done by Claude. Sprint 3 saw the least, with Claude only being used for clarifications and never directly writing anything itself, about 5%. Finally Sprint 4 had Claude be used for about 30% of the work. 

## 8. References

[1] M. L. Garcia, I. Tolkova, S. Madhusudhana, A. Rahaman, C. S. Baker, C. A. Mayo, C. A. Hudak, and H. Klinck, "Acoustic abundance estimation for critically endangered North Atlantic right whales in Cape Cod Bay, Massachusetts, USA," *Endangered Species Research*, vol. 56, pp. 101–115, 2025, doi: 10.3354/esr01384.

[2] Melonping, "Whale Locator: Live Community Sightings Network." [Online]. Available: https://whalelocator.com/ (accessed Dec. 20, 2026).

[3] H. Johnson, D. Morrison, and C. Taggart, "WhaleMap: a tool to collate and display whale survey results in near real-time," *Journal of Open Source Software*, vol. 6, no. 62, art. 3094, 2021, doi: 10.21105/joss.03094.

[4] A. R. Marshak, "The Marine Mammal Protection Act (P.L. 92-522): Primer and Issues for Congress," Congressional Research Service, Rep. R47892, updated Jun. 25, 2026. [Online]. Available: https://www.congress.gov/crs-product/R47892

[5] C. Berry, "Where is the Sound?," ECE Senior Capstone Project 2023 Tech Notes, Dept. of Electrical and Computer Engineering, Tufts University, 2023. [Online]. Available: https://sites.tufts.edu/eeseniordesignhandbook/files/2023/05/ee98_shp_Callaghan_Berry.pdf

[6] The MathWorks, Inc., "Cross-Correlation of Delayed Signal in Noise," Signal Processing Toolbox Documentation. [Online]. Available: https://www.mathworks.com/help/signal/ug/cross-correlation-of-delayed-signal-in-noise.html

[7] SciPy Developers, "scipy.signal.correlation_lags," SciPy Reference Documentation. [Online]. Available: https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlation_lags.html

[8] SciPy Developers, "scipy.optimize.least_squares," SciPy Reference Documentation. [Online]. Available: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html

[9] C. H. Knapp and G. C. Carter, "The generalized correlation method for estimation of time delay," *IEEE Trans. Acoust., Speech, Signal Process.*, vol. 24, no. 4, pp. 320–327, 1976, doi: 10.1109/TASSP.1976.1162830.

[10] Y. T. Chan and K. C. Ho, "A simple and efficient estimator for hyperbolic location," *IEEE Trans. Signal Process.*, vol. 42, no. 8, pp. 1905–1915, 1994, doi: 10.1109/78.301830.

[11] B. D. Van Veen and K. M. Buckley, "Beamforming: A versatile approach to spatial filtering," *IEEE ASSP Mag.*, vol. 5, no. 2, pp. 4–24, Apr. 1988, doi: 10.1109/53.665.

[12] D. D. Tran, W. Huang, A. C. Bohn, D. Wang, Z. Gong, N. C. Makris, and P. Ratilal, "Using a coherent hydrophone array for observing sperm whale range, classification, and shallow-water dive profiles," *J. Acoust. Soc. Am.*, vol. 135, no. 6, pp. 3352–3363, Jun. 2014, doi: 10.1121/1.4874601.

[13] Marine Mammal Protection Act of 1972, 16 U.S.C. § 1361 et seq.
