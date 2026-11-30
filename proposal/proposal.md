# Project Proposal — WILS: Whale Identification/Location System

**Department of Computer Science**
**CPSC 490 Undergraduate Seminar in Computer Science — Proposal for Capstone Project**

**Group 5 — Fighting Mongooses** · Sponsor: 〈RTX-3 / EL-1 / SNX-n / independent〉
Authors: Kwatcher, Max; Brambila, Matthew; Sainz, Michael; Tran, Aylani; Gargallo, Isabel
Date: 〈YYYY-MM-DD〉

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

> The primary purpose of abstract is to help the reader understand the main
> message of current document (proposal in this case) without reading the
> entire document. Therefore an abstract should include at least one or two
> paragraph of background (or motivation) information for the project, a
> brief description of the problem you are trying to solve in this proposal,
> a proposed ideas or solutions, the significance of your proposed idea
> elaborating why the proposed idea is non-trivial, significant, or
> beneficial in one or two paragraphs, the project goals and outcomes in one
> paragraph, and a brief description of what you will discuss in this
> proposal, giving a brief outline of this document in 1-2 sentences in one
> paragraph. Abstract should not exceed one page. Any abstract exceeded
> one-page limit must be shortened.

〈Your abstract. Write it last.〉

## 1. Introduction

Sound travels at a constant speed, which is useful for triangulation since you can measure the difference between one observation and another to begin calculating the origin's location. This is especially beneficial to our system, as sound travels further in water due to the relative density of water compared against air. Sound travels by vibrating the molecules of the medium in which it travels. This means that for sound in water, it travels further than it would in air because the water molecules are more densely packed allowing the energy to propagate further before dissipating. This enables our system to track one or more whales over a considerable distance which would also reduce the total number of microphones needed over an area in order to track the whales. Identifying the whales poses a unique problem. We are hopeful that a properly trained deep learning model will be able to find patterns that the human mind cannot and therefore be able to differentiate one whale from another.

For our project, we seek to create a system that can passively track the location of whales as they transit the oceans of the world and potentially be able to identify specific whales or groups of whales as they are tracked.

Knowing where whales are and which species are present matters for protecting endangered populations, reducing collisions between whales and ships, and supporting responsible whale watching. A passive acoustic system can listen around the clock, in any weather, without disturbing the animals, and at a lower cost than aerial or boat surveys. Automating the detection and location of whale calls would let researchers make use of large amounts of underwater audio that are currently too time-consuming to review by hand.

### 1.1 Related Work

There is a similar project to ours that was done in 2025 by researchers from Cornell [[1](https://news.cornell.edu/stories/2025/02/new-study-advances-acoustic-monitoring-endangered-whale)]. Their goal was to passively and accurately count the right whale population as they fed in a common feeding ground off of Cape Cod. They specifically were interested in tracking right whales as they are an endangered species of whale. Their goal was to augment existing methods for tracking and tallying the right whale population by using a cheaper method than the traditional options which include an aerial survey. Using a deep learning model, the researchers were able to detect right whale sounds with a precision of 86%. Beyond Cape Cod, the researchers hope that their passive system will allow for an expanded range in which scientists can catalog and monitor right whale activity.

Another project with our common goal is an app similarly titles Whale Locator [[2](https://whalelocator.com/)]. Their goal was to reduce the number of ship strikes against whales by letting you know where they are so you could keep a safe distance away. Not only that, but they also provided you with knowledge of where other boats are in the water by using AIS (Automatic Identification System) vessel tracking. However, their service was reliant on people providing sighting reports of the locations of whales. They did also have camera and hydrophone setups to remotely watch and listen to whales, but these need the whale to be nearby to be seen.

An additional project seeking to protect whales is WhaleMap [[3](https://whalemap.org/)]. They're pursuing to better communicate whale survey results to inform more effective conservation activities. Like the Cornell project, they had noticed the threat of extinction that are looming over right whales. They also mix the concepts seen in the previous two projects, utilizing both reports obtained from people and acoustics from whales. To search for the acoustics, they use an underwater glider that has an attached system to detect their noises. The issues with this however is that the gliders expensive to implement on a large scale, as well as most data only existing between Cape Cod to the Honguedo Strait.

| Project | Pros | Cons | How Ours Differs |
|---------|------|------|------------------|
| 2025 Cornell Project | Able to detect the correct whales with 86% accuracy. Cheaper than traditional options. | Currently limited range. | Look out for more whale species. Alerts where to avoid whales. |
| Whale Locator | Marks locations of whales and vessels. Can give live notifications if you're nearing a whale. | Is reliant on the reports provided to it. | Use acoustics to locate whales. |
| WhaleMap | Uses autonomous gliders to acoustically locate whales. Marks locations of whales. | Limited range. Expensive. | Cheaper. Easier to scale. |

### 1.2 Problem Statements

Tracking whales today relies largely on visual methods such as aerial surveys, which are expensive and only work in daylight and good weather. Getting close to whales is also restricted: the Marine Mammal Protection Act makes it illegal to harass marine mammals, and federal guidelines limit how closely people, vessels, and aircraft, including drones, can approach them [[4](https://www.congress.gov/crs-product/R47892)]. Underwater recordings avoid these limits, but they are hard to use on their own, because listening through hours of audio by hand is slow and a recording alone does not show where a whale is.

Solving this is non-trivial. Ocean recordings are full of noise from ships, waves, and other animals, whale calls vary between species and individuals, and estimating a call's location requires precise timing across multiple hydrophones and accounting for how sound travels in water. This project will let us demonstrate skills from across our degree, including machine learning, signal processing, algorithm design, and software engineering, while building a tool that could benefit researchers and conservation efforts.

## 2. Goals and Objectives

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

## 3. Proposed Approaches

> Describe your proposed approach to solve the problem, specifying how you
> will achieve the stated goals. List some possible strategies.

〈Your approach — **clear and concise**. State the strategy you chose, the
alternatives you considered, and the reasoning that decided between them.
Think of this as the argument, not the manual: a reader should finish this
section understanding *what* you will do and *why that* rather than the
alternatives.〉

**Keep the details out of this section.** Tooling, platforms, frameworks,
DBMS choices, environment setup, diagrams, and the work breakdown all belong
in §4 (Required Environment, Resources, and Planned Activities). If a
sentence here names a version number, a library, or a configuration, it
probably belongs in §4 — leave a pointer instead ("the implementation stack
is detailed in §4").

〈A few paragraphs, or a short list of candidate strategies with one line of
trade-off each. If it runs past a page, you are writing §4.〉

## 4. Required Environment, Resources, and Planned Activities

> Review the required and available resources and environment to complete
> your project. For example, server, platform, software tools, operating
> systems, DBMS, or any required skills.
>
> Describe the expected activities to achieve the stated goals, e.g.,
> software development process.

〈Your environment, resources, and planned activities.〉

**Diagrams belong in this section.** Include at minimum a high-level
architecture diagram and a system (context) diagram; add the ER/EER model and
a data-flow diagram where they help the reader understand what you are
building and what it depends on. Draw them with any graphical tool
(Lucidchart, draw.io, Miro, Mermaid, ERDPlus, Figma), keep the authoritative
copies in `docs/design/` with both editable source and exported image, and
reference them here.

〈Number every figure, caption it, and point at it from the prose — "Figure 1
shows the three deployment tiers and the trust boundary between them." A
figure the text never mentions is decoration. See `docs/design/DIAGRAMS.md`
for tools, conventions, and the rule that every box and arrow must be
verified against reality.〉

### Specification and design documents

**Every specification and design document the team writes is listed here**
with the objective it serves. This section is the index of the project's
technical detail: §3 holds the argument, §4 holds the documents that make it
buildable. CI gate G9 fails if a document exists in `docs/specs/` or
`docs/design/` that this section does not link.

| Document | Kind | Covers | Issues |
|---|---|---|---|
| [docs/specs/goal-2-locator.md](../docs/specs/goal-2-locator.md) | specification | Goal 2 locator: direction, distance, demo, speed of sound | #14, #15, #16, #17, #18, #41 |
| [docs/design/locator-design.md](../docs/design/locator-design.md) | design | Goal 2 locator: system context, components, data model, data flow, key decisions, known limits | #14, #15, #16, #18, #49 |
| [docs/specs/goal-1-detector.md](../docs/specs/goal-1-detector.md) | specification | Goal 1 AI Detector: training, listening, clipping the recorded audio | #8, #10, #11, #12, #13, #63 |
| [docs/design/ai-detector-design.md](../docs/design/ai-detector-design.md) | design | Goal 1 AI Detector: system context, components, data model, data flow | #8, #10, #11, #12, #13, #58 |

**Goal 2 locator specification.** [goal-2-locator.md](../docs/specs/goal-2-locator.md) defines what the locator must do: estimate the direction of a whale call from two hydrophones and its distance from four, using the speed of sound in seawater. It sets the scope (2-D, simulated recordings in CPSC 490), the functional and non-functional requirements traced to each story, acceptance criteria a teammate can check with the prototype's tests, and open questions such as the dataset's 2 kHz sample rate ([epic:#14](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/14), [story:#15](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/15), [story:#16](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/16), [story:#17](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/17), [story:#18](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/18), [task:#41](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/41)).

**Goal 2 locator design.** [locator-design.md](../docs/design/locator-design.md) explains how the prototype meets that specification. It places the locator between the hydrophone array and the planned detector and database connections, describes its four modules (`config.py`, `simulate.py`, `tdoa.py`, `locate.py`), the data passed between them, and the math behind each estimate. It records the key decisions with the alternatives rejected: cross-correlation over onset detection, least squares over closed-form equations, and four hydrophones in a 50 m square over smaller layouts. It ends with known limits and open work, including sub-sample delay estimation for 2 kHz recordings ([epic:#14](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/14), [task:#49](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/49), [task:#50](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/50)).

**Goal 1 AI Detector Specs.** [docs/specs/goal-1-detector.md](../docs/specs/goal-1-detector.md) defines what the AI must do, which is listen for a whale call from a hydrophone, label what kind of whale made the call, and save the recording, timestamp, and hydrophone ID. It is trained using three different audio classes, the recorded audio of some whale species (all audio must be of the same species), the ambient noise of water with nothing disturbing it, and audio of what ships sound like from underwater. The ambient and boat audio is provide a baseline for what it can hear, so that it can ignore it whenever it is heard. The model is trained to recognize a single whale, as whale calls vary in individual noise length and frequency, so keeping the audio it looks for specific allows the AI to be more certain of hearing what we're looking for. ([epic:#8](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/8), [story:#10](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/10), [story:#11](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/11), [story:#12](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/12), [story:#13](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/), [task:#63](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/63))

**Goal 1 AI Detector Design.** [docs/design/ai-detector-design.md](../docs/design/ai-detector-design.md) explains how the prototype fits into the specifications. It takes in data from the database, whale calls, ambient audio, and boat noise audio, and uses it to train the AI to detect whale calls while teaching it to ignore the other noise classes. Once it hears a whale, it records the audio of the whale, while also saving the required information, before sending it off to the locator so that it can do its calculations. ([epic:#8](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/8), [task:#58](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/58), [task#70](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/70))

### Goal 1: AI Detector

*Author: Matthew Brambila*

#### Requirements

The detector is responsible for answering whether a given noise is belongs to a specific whale. It is Goal 1 of the project, and it uses machine learning in order to make a guess on if it is hearing the whale it is trained for. The reason it can only be trained for one whale for each model is because whales have various differences between their calls, such as the length of each noise and the frequency at which they are made. Trying to train multiple models with this inn mind can cause the model to be too sensitive, as it doesn't fully understand what it is that it should be looking for. By running multiple models at once, it can allow them to be more certain that it is hearing what it is trained for. The work is split into five user stories, one for each objective in Section 2: a database with training data (Objective 1.1), general noise recognition (Objective 1.2), differentiation between whale species (Objective 1.3), distinction between whale calls and other noises that could be heard in the sea (Objective 1.4), and audio and information saving (Objective 1.5). The full specification is in [docs/specs/goal-1-detector.md](../docs/specs/goal-1-detector.md), and each story links to its issue on GitHub.

For this semester, the detector works on prerecorded audio, where the audio classification is already known. It listens for a whale of its given species to make a call, while ignoring other noises that are likely to be picked up. There are a few issues that we had to leave out for now: real hydrophone hardware, real-time streaming, and multiple whales calling at once. We left these out as our team does not have access to any hydrophones, as one semester is not enough time to fully implement our project. These are planned for CPSC 491, when the detector will be connected to a real hydrophone.

The detector has three functional requirements, with each having a story alongside it. When attempting to determine a whale call over empty noise, it should be able to determine it with at least 80% accuracy (Objective 1.2). When it correctly determines that it is hearing a whale call, it should be able to return with at least 75% accuracy what the species of the whale is (Objective 1.3). Finally, when listening for a whale against a boat making noise, it should be able to determine with 85% accuracy the correct output (Objective 1.4). We chose these targets as they are tight enough to prove the detector is able to make an informed decision over random guesswork, while still having some leeway for misinterpretations. 

#### Requirements Traceability

Below is a table with the seven functional requirements associated with the detectors. It shows where each requirement was tied to its story, and what test is ran in order to verify that it. Continuous integration runs each test on every pull request, ensuring that any code changes don't worsen the model into underperforming.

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

#### Design

In order to be implemented, the detector has to work on the idea that the various noises made in the ocean are unique enough that you can tell the difference between them with enough training. This is why we must train various models to both search for a specific noise while also ignoring others. This keeps the model focused on its singular job, rather than overwhelming it with many jobs and confusing what it must search for.

```mermaid
flowchart LR
 subgraph system["AI Detector (prototype/ai-detector/)"]
        audioConverter["audioConverter"]
        aiDetector["aiTrainer / aiDetector"]
  end
    audioConverter --> aiDetector
    database[("Database")] -- Audio recordings --> audioConverter
    aiDetector -. CPSC491: Distance Estimation from detected audio .-> locator["Goal 2: Locator"]
    liveDetector["Live hydrophone"] -. CPSC491: Audio clip .-> aiDetector

    audioConverter@{ shape: doc}
    aiDetector@{ shape: doc}
```

Figure 1 shows the context of where the detector exists in the project. It must first take in audio from the database to build/train the model with. Each data entry has a label associated it with it to clarify if it is an empty noise, a boat noise, or a whale call from which species. After it receives the current entry, it enters the current context and is given to the audioConverter. The converter turns the format of the given audio file (.mp3, .wav, .ogg, or .flac) into an NPZ file. This allows for the detector to visualize the audio, and better interpret what it should be searching for. Each audio is passed through its own converter file dependent on the entry's classification, either `boat_converter.py`, `ambient_converter.py`, or `whale_converter.py` for its respective classification. Once a sufficient number of entries have been converted into an NPZ file, the detector can then start to be trained with them.

The aiTrainer located in `whale_detector.py` reads the NPZ files from the given classifications in order to teach the detector what it should look out for, as well as what it should disregard. While training, the trainer will mix in some synthetic boat audio over the whale "audio" in order to teach itself how hear a whale over a boat. Once a model has been trained and tested, we can use it to detect whale calls using aiDetector, also located in `whale_detector.py`. After hearing a noise, it sends the necessary data for the locator to determine its distance, which is better defined in Goal 2.

```mermaid
---
config:
  theme: default
---
flowchart LR
    hydrophone["Listening Hydrophone"] -- Audio --> aiDetector["AI Detector"]
    boatNoises["Boat Noises<br>Ambient Noises<br>Whale Species Noises"] -. Trained With .-> aiDetector
    aiDetector -- Detected Whale --> saveInfo["saveInfo"]
    saveInfo -- Go Back to Listening --> aiDetector
    saveInfo --> recordedAudio["Recorded Audio"] & hydrophoneID["Hydrophone ID"] & timestamp["Timestamp"] & species["Species"]
    aiDetector -- Heard Boat/Ambience --> aiDetector

     hydrophone
     aiDetector
     boatNoises
     recordedAudio
     hydrophoneID
     timestamp
     species
```

Figure 2 shows us how the data moves after it has been trained. The detector listens for live audio continuously. If it hears any ambient or boat noises, it simply ignores it and goes back to listening for a whale call. Upon hearing a whale call it uses saveInfo in order to save the information for the locator. This includes the recorded audio, the time it was recorded, the ID of the hydrophone it's located at, and what species model picked it up. Afterwards, it goes back to listening for more whale calls. However, we are not able to listen for whales live at this point in time, so the audio used is all prerecorded and separated from the training audio. Both diagrams were created for [task#70](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/70).

Hydrophones record audio by turning water pressure into electrical signals which are then measured by an audio interface thousands of times a second. Each measurement is a number, and a recording is a long list of these numbers. Each model has their sample rate already determined from the frequency their calls exist at. They also have a window for how long they look at the noise, also specific to each whale and dependent on the length of each individual noise in a call. For this example, I'll be using humpback whales, whose sample rate is eight thousand samples a second, and a window length of four seconds. The detector holds a buffer of the last 4 seconds, and every 2 seconds it takes a copy of the buffer to score.

A list of numbers is difficult to read for patterns, so the detector converts each window into a spectrogram, to show the frequencies currently present. It starts by cleaning up the window to match the sample rate it was trained on, removing differences in recording level. The window is sliced into overlapping 250 millisecond frames, 62.5 milliseconds apart, and each frame is broken into 64 frequency bands spaced the way hearing works, from 20 to 3,500 Hz. The result is a grid of 64 bands by 65 time steps with a call appearing as a bright shape, such as a rising sweep. Next we adapt to the steady background level in the bands, so that constant noises (such as a boat's hum) will disappear in the background, while something that changes, like a call, will stand out. Lastly, we standardize the grid so that it is scaled with a mean and spread measured by the training data, so the values are in the range the network expects. 

The picture created above goes into a small convolutional neural network, which is a stack of pattern detectors. During training, the model saw thousands of labelled pictures of whale calls, boat noises, and quiet water, and adjusted the internal numbers until its answers matched the labels. Four different layers slide "filters"  over the grid to respond to different features of the graph, so that it can see if it matches the whale calls. Then it turns these numbers into a probability about how closely the picture resembled the whale calls.

The probability isn't a decision however, as there could be outliers we need to look for to ensure we're listening to a whale call. There's a threshold of 1% so that non-whale validation windows score above it. The last three scores are averaged, so one odd window won't raise an alert. Finally, a detection occurs when the average crosses the threshold. It ends only when the average falls well below it (to 70% of it), so one call doesn't become several events. When an event ends, it is saved and sent to the locator. 

#### Alternatives Considered

**One For All Model.** We originally considered creating a singular model that was trained for many whale species. We had decided to go against this as this would lead to the model being more sensitive to noises, and returning positive for noises outside of whale calls. Using multiple models instead also allows for them to individually run faster, as they can split the work looking over their training data to see if they are listening to a whale. 

#### Implementation

The detector was written in Python with the help of NumPy, Librosa, Soundfile, and Torch. NumPy was used for a variety of functions, such as creating a buffer window for evaluating the model, testing for silence and scaling the window, subtracting the training mean and dividing it by training standard deviation to see if the audio is in scope, and averages a few probabilities so that one noisy event won't trigger an alert to detect a noise. Librosa was used match the the device's sample rate to the one used for the model when training, and turning the window into a spectogram to supress steady background noise, like a boat. Soundfile was used to help read from the hydrophone, and deliver the recorded audio. Finally, Torch was used to score the likelihood (from 0 to 1) that the current window holds a whale call.

#### Testing and Results

#### Audio Detection Results

#### Development History

The first real step in our development getting the objectives to be more clearly defined after receiving some feedback on them ([#7](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/)). What this meant was adding on measurable goals for some of our objectives, and adding a story under Goal 1's epic for each of the five objectives associated with it. Sprint 1 was difficult for us, as we were still finding our footing with how to use GitHub in a new context. All of our proposal work had been accomplished in a Google Doc rather than a repository, unassigned issues being created after the sprint was over, and none of our stories having an owner assigned to them. So we moved the stories for Objectives 1.1 through 1.5 into Sprint 2, assigning owners, a priority, and story points. During Sprint 2, I had completed the wiring for the AI detector. However in my inexperience, I had only used a single branch (`feature/10-noise-detection`) to create all the files. I had first started by creating the conversion files, starting with the boat, and then the whales. I had then created the ai trainer to start getting the model built. After building the model, I created a file to help evaluate how well the ai was working, only to find it running somewhat poorly. The thing help the detector was the ambience converter, as it helped erase the empty noise from being seen as a part of the whale call. The creation of the detector was the first time I had delved into machine learning, so I had to learn how machines best interpret audio data. The only design change came, when it was time to train with multiple whales in mind. Originally, I had planned on using a single model for all three whales, but later realized during testing that this only harms the model from being able to accurately distinguish the data. So I had switched over to the multi-model format to keep its integrity. 

#### CPSC 491 Plan for Detector

| Work Item | Why | How it Will be Tested |
|---|---|---|
| Several Species Models Simultaneously | Current development has only been able to hold one model at a time | Replay single species recordings, with each model firing on its respective species. Measure cross firing, and total CPU load on edge device |
| Edge Speed and long run stability | Never run on a real device | real time factor under 1 (audio seconds processed per second); a 24-72 hour soak test watching memory, dropped audio buffers and disk use |
| Fault handling | Field systems can lose audio, disk space, and power | unplug interface mid run, fill the disk, power-cycle: must recover, log it, and flags gaps |
| Agree to clip sample rate | The locator and detector use varying kHz | Integration test that the clip rate equals the locator's expected rate, or is converted in one defined place |
| Real multi-hydrophone with known positions | proves the chain works | any dataset with known source positions |

### Planned activities — the work items

The goals and objectives live in §2 as epics and user stories. **This section
links every *other* work item: features, enhancements, bugs, tasks, and
sub-tasks** — the concrete activities that deliver those objectives. CI gate
G8 fails if such an issue exists that this section does not link.

| Issue | Type | Activity | Parent | Owner | Sprint |
|---|---|---|---|---|---|
| [task:#20](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/20) | task | Write the Sprint 1 review | — | Aylani | Sprint 1 |
| [task:#24](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/24) | task | Fix Goal 1 link formatting | [epic:#8](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/8) | Isabel | Sprint 1 |
| [task:#25](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/25) | task | Fix Goal 2 link formatting | [epic:#14](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/14) | Isabel | Sprint 1 |
| [task:#26](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/26) | task | Comparative analysis (§1.1) | — | Matt | Sprint 1 |
| [task:#33](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/33) | task | Merge main back into develop | — | Aylani | Sprint 1 |
| [task:#29](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/29) | task | Finish the Sprint 1 review | — | Aylani | Sprint 2 |
| [task:#31](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/31) | task | Fill meetings attended in the Sprint 1 review | — | Aylani | Sprint 2 |
| [task:#35](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/35) | task | Release 0.1 to main | — | Aylani | Sprint 2 |
| [task:#41](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/41) | task | Write the Goal 2 specification | [epic:#14](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/14) | Aylani | Sprint 2 |
| [task:#42](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/42) | task | Clean up prototype/ for a fresh-machine setup | [epic:#14](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/14) | Aylani | Sprint 2 |
| [task:#49](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/49) | task | Locator design doc | [epic:#14](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/14) | Aylani | Sprint 3 |
| [task:#50](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/50) | task | Locator works at the dataset's sample rate | [epic:#14](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/14) | Aylani | Sprint 3 |
| [task:#51](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/51) | task | Fix reference [1] in the prototype README | [epic:#14](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/14) | Aylani | Sprint 3 |
| [task:#52](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/52) | task | Sprint 3 review | — | Aylani | Sprint 3 |
| [task:#53](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/53) | task | List work items in proposal §4 | — | Aylani | Sprint 3 |
| [task:#75](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/75) | task | Make test scenarios for Objective 2.3 | [story:#17](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/17) | Max | Sprint 4 |
| [task:#76](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/76) | task | Run the locator through the test scenarios | [story:#17](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/17) | Max | Sprint 4 |
| [task:#77](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/77) | task | Build a demo of the direction detection logic | [story:#17](https://github.com/M-Kwatcher/CPSC490-G05-Fighting-Mongooses/issues/17) | Max | Sprint 4 |

## 5. Project Outcomes

> Describe the outcomes or deliverables, e.g., final project report, user
> manuals, source code, data or database files, etc.
>
> Note: the deliverables always include the team GitHub repository, which
> must already contain prototype v0 (a thin end-to-end proof-of-concept,
> however small, running when this proposal is submitted). Briefly describe
> what your v0 demonstrates and how to run it.

〈**One or two paragraphs** explaining the project outcome overall — what will
exist when the project is finished, and what it will let someone do. Keep it
prose, not a checklist; name the deliverables inside the paragraphs, and say
briefly what prototype v0 demonstrates today and how to run it.〉

## 6. Project Timeline

> Identifies tasks (project objectives) to be performed, milestones to be
> met, and the estimated number of hours for each task.

〈**This is the plan for CPSC 491 next semester — the implementation timeline,
not this semester's proposal work.** Identify the tasks (your objectives from
§2), the milestones, and the estimated hours for each, in the order they will
be built. State the assumptions it rests on (sponsor availability, data
access, hardware).〉

| Task (objective) | Milestone | Owner | Est. hours | Spring phase |
|---|---|---|---|---|
| 〈…〉 | 〈…〉 | 〈…〉 | 〈…〉 | 〈…〉 |
| 〈…〉 | 〈…〉 | 〈…〉 | 〈…〉 | 〈…〉 |

〈Do **not** put this fall's four proposal sprints here — those live on the
project board and in `docs/sprint-reviews/`. This section answers "how does
the system actually get built next semester?"〉

## 7. AI Usage

> Per the course AI policy (see the syllabus, Use of AI Tools), disclose the
> AI tools used in preparing this proposal and the prototype: which tools,
> for what tasks (e.g., code generation, test writing, debugging,
> diagramming), and approximately what fraction of each artifact was
> AI-assisted.
>
> Reminder: the prose of this proposal must be your own writing. You remain
> fully responsible for the correctness of all AI-assisted work, including
> the prototype code.

〈Your disclosure. Naming the tool is not disclosure — name what it drafted,
what fraction of each artifact was AI-assisted, and how you verified it.〉

**Matthew Brambila (Goal 1 AI Detector).** I used Claude from Sprint 2 to Sprint 4. As I was inexperienced with machine learning, I had Claude take the lead in developing the code, while trying to figure out why it built the detector the way it did. I learned that part of how it worked was reliant on the frequencies it would need to hear, so I made sure I did research on the three whale species in regards to their calls. This research included what frequencies they exist at and how long the length of each individual noise lasts for in that species. I also used Claude to write the test files for the created models to ensure they are passing the functional requirements. Claude also explained what would still need to be completed in CPSC 491 to get the project fully online. Sprint 2 saw the most use with about 70% being done by Claude. Sprint 3 saw the least, with Claude only being used for clarifications and never directly writing anything itself, about 5%. Finally Sprint 4 had Claude be used for about 30% of the work. 

## 8. References

[1] M. L. Garcia, I. Tolkova, S. Madhusudhana, A. Rahaman, C. S. Baker, C. A. Mayo, C. A. Hudak, and H. Klinck, "Acoustic abundance estimation for critically endangered North Atlantic right whales in Cape Cod Bay, Massachusetts, USA," *Endangered Species Research*, vol. 56, pp. 101–115, 2025, doi: 10.3354/esr01384.

[2] Marine Mammal Protection Act of 1972, 16 U.S.C. § 1361 et seq.
