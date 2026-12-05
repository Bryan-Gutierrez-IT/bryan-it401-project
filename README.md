# BryghtCentral

**Student:** Bryan Gutierrez
**Course:** IT401 — Web Intelligence
**Assignment:** Final Web Intelligence System

---

# Project Overview

BryghtCentral is an IT operations intelligence application built with Flask. It integrates information acquisition, validation, persistence, retrieval, intelligent analysis, human-centered decision support, feedback, telemetry, reliability, and evaluation into one coherent system.

The application was developed incrementally across A1–A6:

- **A1 — Application Foundation:** Established the BryghtCentral Flask application, shared navigation, visual layout, and Asset Directory.
- **A2 — Information Acquisition:** Added external API integration and responsible web scraping.
- **A3 — Information Persistence:** Added cloud MySQL, SQLAlchemy models, Flask-Migrate, CRUD, validation, duplicate prevention, and provenance metadata.
- **A4 — Search and Information Retrieval:** Added keyword search, multi-field retrieval, filters, ranking, sorting, pagination, no-results behavior, and search telemetry.
- **A5 — Intelligence Generation:** Added retrieval-augmented lifecycle recommendations using Gemini, bounded context, structured output, validation, persistence, and intelligence history.
- **A6 — Human-Centered Decision Support:** Added explanations, alternatives, tradeoff comparison, confidence communication, human decisions, ratings, comments, and decision telemetry.
- **Final Project:** Integrates and refines A1–A6 as one reliable Web Intelligence System.

BryghtCentral is intended for IT support technicians, system administrators, and technical staff who need to understand software lifecycle status and make evidence-supported operational decisions.

---

# Problem Statement

IT staff often need to combine information from several sources before deciding whether software should remain in use, be upgraded, be replaced, or receive further investigation.

That information may include:

- Product lifecycle status
- End-of-life dates
- Maintenance status
- Vendor security releases
- Known exploited vulnerabilities
- Stored organizational records
- Intelligent recommendations
- Decision alternatives and tradeoffs

BryghtCentral reduces this fragmentation by combining those stages into one application.

---

# Intended Users

Primary users include:

- IT support technicians
- System administrators
- Technical support staff
- Staff responsible for software lifecycle decisions

BryghtCentral supports human judgment rather than replacing it.

---

# Required End-to-End Lifecycle

The final system demonstrates:

```text
Acquire
   ↓
Validate
   ↓
Persist
   ↓
Retrieve
   ↓
Generate Intelligence
   ↓
Support a Decision
   ↓
Capture Feedback
   ↓
Evaluate
```

---

# Current Features

BryghtCentral currently includes:

- Shared navigation and page layout
- Asset Directory
- Asset searching and filtering
- External lifecycle information acquisition
- Responsible Apple Security Releases web scraping
- RapidAPI CISA KEV security-context lookup
- Cloud MySQL persistence
- Flask-SQLAlchemy models
- Flask-Migrate database migrations
- CRUD operations
- Duplicate prevention
- Provenance metadata
- Stored-record browsing
- Keyword search
- Multi-field retrieval
- Product filtering
- Lifecycle-status filtering
- Relevance ranking
- Sorting
- Pagination
- Search-state preservation
- Helpful no-results behavior
- Search telemetry
- Search-history interface
- Retrieval-augmented intelligence generation
- Gemini Developer API integration
- Bounded model context
- Structured JSON output
- Pydantic validation
- Supporting-record ID validation
- Generated intelligence persistence
- Intelligence History
- Human-centered Decision Support
- Recommendation explanation
- Supporting evidence
- Two alternatives
- Benefits and tradeoffs
- Confidence and uncertainty communication
- Accept / reject / choose alternative
- 1–5 usefulness rating
- Optional comments
- Decision telemetry
- Branded 404 and 500 error pages
- Graceful handling of unavailable external sources

---

# External Information Sources

BryghtCentral uses three external information sources.

## 1. endoflife.date API

Lifecycle information is retrieved for products including:

- Apple macOS
- Google Chrome

The application processes fields such as:

- Product
- Version
- Codename
- Release date
- Maintenance status
- End-of-life status
- End-of-life date
- Latest version
- Latest release date

Lifecycle records are normalized and stored in MySQL.

## 2. Apple Security Releases

BryghtCentral responsibly scrapes Apple's public Security Releases webpage.

This information provides current vendor security-release context for Apple software.

The scraped data is processed for the Support Intelligence interface and is not treated as a replacement for the persisted lifecycle dataset.

## 3. RapidAPI — CISA Known Exploited Vulnerabilities

The final system adds a RapidAPI integration that searches the CISA Known Exploited Vulnerabilities catalog.

Implementation:

```text
services/rapidapi_security.py
```

Example query:

```text
Google Chrome
```

The application processes and displays up to five matching records containing:

- CVE identifier
- Vendor
- Product
- Vulnerability name
- Date added to the KEV catalog
- Remediation due date when available
- Required action when available
- Known ransomware campaign use when available

The interface clearly attributes the source as:

```text
RapidAPI • CISA KEV
```

RapidAPI security information supplements lifecycle analysis rather than replacing human review.

If RapidAPI is unavailable, the application continues to provide the existing lifecycle functionality.

---

# Information Persistence

BryghtCentral uses:

```text
Flask
  ↓
Flask-SQLAlchemy
  ↓
SQLAlchemy ORM
  ↓
PyMySQL
  ↓
Cloud MySQL / MariaDB-Compatible Database
```

Persisted information remains available across application sessions and can be accessed by multiple users of the shared application.

During local development, the remote database is accessed through an SSH tunnel.

```text
Local Flask Application
        ↓
127.0.0.1:3307
        ↓
SSH Tunnel
        ↓
CI Keys Server
        ↓
MySQL :3306
```

Credentials are stored in `.env` and are not committed to Git.

---

# Database Schema

The final system uses four primary SQLAlchemy models.

## LifecycleRecord

**Table:** `lifecycle_records`

Stores persisted software lifecycle information.

Important fields include:

- `id`
- `title`
- `description`
- `source`
- `source_url`
- `retrieved_date`
- `created_date`
- `product`
- `version`
- `codename`
- `release_date`
- `is_maintained`
- `is_eol`
- `eol_date`
- `latest_version`
- `latest_release_date`
- `external_id`

Duplicate prevention uses:

```text
source + external_id
```

## SearchEvent

**Table:** `search_events`

Stores search telemetry, including:

- Query
- Normalized query
- Product filter
- Status filter
- Sort option
- Result count
- No-result status
- Search timestamp

## IntelligenceResult

**Table:** `intelligence_results`

Stores successfully validated generated intelligence.

Fields include:

- User request
- Capability
- Summary
- Recommendation
- Confidence
- Rationale
- Supporting items
- Limitations
- Source record IDs
- Prompt version
- Model name
- Generation timestamp

## DecisionFeedback

**Table:** `decision_feedback`

Stores the human decision associated with generated intelligence.

Fields include:

- `intelligence_result_id`
- `recommendation_shown`
- `confidence_shown`
- `decision_action`
- `selected_option`
- `usefulness_rating`
- `feedback_text`
- `decided_at`

This relationship preserves the connection between generated intelligence and the human decision.

---

# Information Acquisition and Validation

External lifecycle records are processed before persistence.

The acquisition layer:

1. Retrieves information from the external source.
2. Normalizes external fields.
3. Validates required data.
4. Checks for existing records.
5. Creates or updates persisted information.
6. Records source provenance.

Duplicate-safe synchronization prevents repeated imports from creating duplicate lifecycle records.

Previously persisted information remains available even when an external source is unavailable.

---

# Search and Information Retrieval Design

Search operates over persisted `LifecycleRecord` information.

Searchable fields include:

```text
title
description
product
version
codename
```

The query is normalized before retrieval.

Example:

```text
Original:
   Chrome   153

Normalized:
chrome 153
```

## Filters

The application provides at least two structured filters:

- Product
- Lifecycle status

## Ranking

BryghtCentral uses a transparent rule-based relevance score.

Conceptual weighting includes:

```text
Exact title match        +10
Exact product match       +9
Exact codename match      +8
Exact version match       +7

Partial title match       +5
Partial product match     +4
Partial codename match    +4
Partial version match     +4
Description match         +1
```

A small boost is also given to currently maintained releases.

## Sorting

Supported sorting includes:

- Relevance
- Newest first
- Oldest first
- Alphabetical

## Pagination

Search results are paginated at:

```text
15 results per page
```

Pagination preserves:

- Query
- Product filter
- Status filter
- Sort selection

## No-Results Behavior

A zero-result search provides a helpful message instead of an empty page.

Example:

```text
No Results Found

No matching records were found.

Try a broader term or remove one of the filters.
```

---

# Search Telemetry

Completed searches are recorded in `search_events`.

Telemetry includes:

- Query
- Normalized query
- Filters
- Sort option
- Result count
- No-result status
- Timestamp

Pagination does not create duplicate telemetry events for the same search.

Search telemetry can help identify:

- Common search terms
- Frequent products
- Failed searches
- Poor-performing queries
- Opportunities for better ranking
- Future recommendation opportunities

---

# Intelligent Capability

A5 introduced a retrieval-augmented lifecycle recommendation capability.

Supported recommendation values are:

```text
KEEP
UPGRADE
REPLACE
INVESTIGATE
```

Supported confidence labels are:

```text
high
medium
low
```

The capability helps an IT professional interpret retrieved lifecycle evidence while still showing the underlying records, rationale, limitations, and provenance.

---

# Retrieval-Augmented Intelligence Workflow

```text
User Request
    ↓
Retrieve Relevant Records
    ↓
Build Bounded Context
    ↓
Generate Structured Intelligence
    ↓
Validate Output
    ↓
Persist Valid Result
    ↓
Display Recommendation
```

A maximum of five retrieved lifecycle records are supplied to the intelligence component.

If no records are retrieved, generation is blocked.

This prevents the model from generating an answer without application evidence.

---

# Prompt and Context Strategy

Prompt construction is isolated in:

```text
services/prompts.py
```

The prompt separates:

```text
SYSTEM INSTRUCTIONS
USER REQUEST
RETRIEVED LIFECYCLE CONTEXT
TASK
```

The system prompt requires Gemini to:

- Use only supplied lifecycle context
- Avoid outside knowledge
- Avoid inventing versions or dates
- Return a supported recommendation
- Return a supported confidence label
- Ground factual claims in retrieved records
- State limitations when evidence is incomplete
- Return structured output

The context builder excludes:

- Database credentials
- API keys
- `.env`
- SSH details
- Unrelated database records
- Unrelated telemetry
- Arbitrary external facts

---

# AI Component

BryghtCentral uses the Gemini Developer API through REST.

Configured model:

```text
gemini-3.6-flash
```

Environment variables:

```text
GEMINI_API_KEY=
GEMINI_MODEL=gemini-3.6-flash
```

The application requests structured JSON output and validates it before persistence.

---

# Intelligence Validation

Generated intelligence is validated with Pydantic and application-level checks.

Validation includes:

- Summary is present
- Recommendation is supported
- Confidence is supported
- Rationale contains usable strings
- Supporting items are present
- Supporting record IDs were actually included in retrieved context
- Required supporting fields are present
- Limitations use the expected structure

Unsupported or invalid output is rejected instead of being persisted.

---

# Generated Intelligence Example

Test request:

```text
Lifecycle search:
Chrome 154

Intelligence request:
Should an organization still using this release upgrade?
```

Retrieved evidence included:

```text
Google Chrome 154
Maintained: False
End of Life: True
EOL Date: 2026-10-06
```

Generated result:

```text
Recommendation: UPGRADE
Confidence: high
```

The generated result added value by converting retrieved lifecycle fields into a concise operational recommendation while preserving evidence and uncertainty.

---

# Human-Centered Decision Support

A6 transforms validated A5 intelligence into a decision-support experience.

The system presents:

- Primary recommendation
- Generated summary
- User request
- Rationale
- Supporting evidence
- Limitations
- Confidence explanation
- Two alternatives
- Benefits
- Risks and tradeoffs
- Comparison view
- Human decision controls

The system supports rather than replaces human judgment.

---

# Recommendation Explanation

Every recommendation is presented with evidence.

The user can answer:

```text
Why was this recommended?
Which retrieved information supports it?
Which factors influenced the result?
```

For the Chrome 154 example, the visible evidence includes:

- Chrome 154 reached End of Life.
- The release is not maintained.
- The supporting lifecycle record is shown.
- Missing or incomplete information is presented as a limitation.

---

# Alternatives and Tradeoff Comparison

For an `UPGRADE` recommendation, the decision-support layer presents:

```text
Primary:
UPGRADE

Alternative 1:
KEEP TEMPORARILY

Alternative 2:
INVESTIGATE
```

Comparison criteria include:

| Criterion | Purpose |
|---|---|
| Option | Action the user may choose |
| Fit | Relative fit with evidence |
| Benefit | Main advantage |
| Risk / Tradeoff | Important disadvantage |
| Evidence | Relationship to retrieved information |

Alternatives are deterministic decision options derived from the validated A5 recommendation rather than unsupported additional AI claims.

---

# Confidence and Uncertainty

Confidence uses:

```text
high
medium
low
```

The labels describe evidence quality rather than mathematical probability.

Interpretation:

```text
High
Clear and consistent supporting evidence.

Medium
Useful evidence exists, but gaps or limitations remain.

Low
Evidence is limited, incomplete, or requires additional review.
```

The application does not invent artificial probability percentages.

---

# Human Control

The user may:

- Accept the recommendation
- Reject the recommendation
- Select an alternative
- Rate usefulness from 1 to 5
- Provide an optional comment

The final operational action remains with the user.

---

# Decision Telemetry and Feedback

Decision telemetry is stored in:

```text
decision_feedback
```

Recorded information includes:

- Intelligence result
- Recommendation shown
- Confidence displayed
- User decision
- Selected option
- Usefulness rating
- Optional feedback
- Decision timestamp

This information could later support evaluation of:

- Frequently rejected recommendations
- Frequently selected alternatives
- Low usefulness ratings
- Confidence calibration
- Missing information reported by users

The current application records feedback but does not automatically retrain or modify Gemini from that feedback.

---

# Reliability and Error Handling

BryghtCentral handles common failures gracefully.

Examples include:

- Empty search query
- Invalid filters
- Invalid sorting
- Invalid pagination
- No search results
- Database failures
- Search telemetry failures
- Missing Gemini API key
- Gemini rate limits
- Gemini timeouts
- Gemini provider failures
- Empty AI retrieval context
- Invalid generated JSON
- Invalid structured output
- Unsupported supporting record IDs
- Missing Decision Support result
- Invalid human decision action
- Alternative selected without an option
- Invalid usefulness rating
- Feedback longer than 1000 characters
- Missing RapidAPI credentials
- RapidAPI timeout
- RapidAPI rate limit
- RapidAPI network failure
- Invalid RapidAPI response
- Unknown application route
- Internal application error

The application provides branded BryghtCentral error pages for HTTP 404 and HTTP 500 responses.

A controlled 404 test returned:

```text
Status: 404
Custom 404: True
```

A controlled 500 test returned:

```text
Status: 500
Custom 500 page present: True
BryghtCentral layout present: True
```

---

# Final System Evaluation

## Functional Testing

The primary system workflow was tested across:

```text
Acquire
→ Validate
→ Persist
→ Retrieve
→ Generate Intelligence
→ Support a Decision
→ Capture Feedback
```

Verified components included:

- External acquisition
- Responsible scraping
- RapidAPI lookup
- MySQL persistence
- Search
- Filtering
- Ranking
- Pagination
- Search telemetry
- Intelligence generation
- Structured validation
- Intelligence persistence
- Decision Support
- Alternatives
- Confidence
- Human decisions
- Decision telemetry
- 404 handling
- 500 handling

A final application audit confirmed that required A1–A6 routes, templates, services, and models were present.

## Search Evaluation

Representative queries included:

```text
Ventura
Chrome 153
Sequoia
macOS
Chrome
```

Specific queries returned highly relevant records with few or no obvious false positives.

Broader product searches returned the expected product collections.

The current search system remains primarily keyword-based.

Known limitations include:

- No semantic similarity
- No typo tolerance
- No automatic synonym expansion
- Rule-based relevance scoring

## Intelligence Evaluation

The lifecycle recommendation capability was evaluated for:

- Groundedness
- Accuracy
- Relevance
- Completeness
- Consistency
- Usefulness

Generated intelligence uses bounded application context.

Supporting record IDs are checked against retrieved context.

Invalid or unsupported generated output is rejected.

The Chrome 154 test produced a high-confidence `UPGRADE` recommendation grounded in stored lifecycle evidence.

## Decision-Support Evaluation

Decision Support was evaluated for:

- Explanation quality
- Alternative usefulness
- Tradeoff clarity
- Confidence communication
- User control
- Actionability

The application successfully supports:

```text
Recommendation
+ evidence
+ explanation
+ alternatives
+ tradeoffs
+ confidence
+ human decision
+ feedback
```

---

# User Evaluation

Two test users each completed one meaningful task.

No unnecessary personal information was collected.

## Test User 1 — Lifecycle Lookup to Decision Support

### Task Assigned

Search for Google Chrome 154, review stored lifecycle information, generate a recommendation, compare alternatives, and submit a final decision with a usefulness rating.

### Problems Observed

The core workflow worked cleanly from Search through Decision Support and feedback recording.

Moving from Search to Intelligence required manually selecting Intelligence from the main navigation.

### Feedback Received

The overall lifecycle workflow was understandable, but a direct transition from search results into intelligence analysis would make the system feel more connected.

### Improvement Made or Proposed

Add an:

```text
Analyze in Intelligence
```

button to search-result cards so users can carry the retrieved record directly into intelligence generation.

---

## Test User 2 — Security Context to Lifecycle Decision

### Task Assigned

Use Support Intelligence to analyze a product/version, run a RapidAPI CISA KEV Security Context search, and complete a lifecycle decision.

### Problems Observed

CISA KEV results loaded successfully alongside lifecycle information.

The Security Context search placeholder clearly communicated the expected query format.

The main friction was moving from the external security-context workflow into Intelligence and Decision Support.

### Feedback Received

The security context was clear and useful alongside lifecycle status, but a direct workflow handoff would reduce repeated entry and navigation.

### Improvement Made or Proposed

Add a one-click shortcut that carries the currently analyzed product into Intelligence and, when appropriate, Decision Support.

## User Evaluation Summary

Both users successfully completed their assigned task.

The main usability limitation observed was navigation friction among:

```text
Search
Support Intelligence
Intelligence
Decision Support
```

A future version should preserve current product or record context when moving among those stages.

---

# Security and Ethical Considerations

BryghtCentral avoids collecting unnecessary personal information.

Search telemetry stores retrieval activity rather than user identity.

Decision telemetry stores recommendation interaction rather than personal identity.

The two-user evaluation did not collect names, emails, ages, or other unnecessary personal data.

Gemini receives only bounded lifecycle context required for the current request.

RapidAPI receives only the security search term needed for the CISA KEV lookup.

Database credentials, API keys, SSH configuration, and secret keys are excluded from prompts and templates.

Repository security checks confirmed:

```text
.env is ignored by Git
.env is not tracked
No obvious committed API keys were detected
No obvious committed database connection strings were detected
```

Potential future privacy improvements include:

- Retention limits
- Consent notices
- Administrative access controls
- Telemetry deletion policies
- Authentication and authorization

---

# Known Limitations

Current limitations include:

- Search is primarily keyword-based.
- Synonyms are not automatically understood.
- Typographical errors are not automatically corrected.
- Ranking is rule-based.
- Semantic retrieval is not implemented.
- The lifecycle dataset is primarily macOS and Google Chrome.
- Alternatives are rule-based decision options.
- Alternatives do not retrieve separate upgrade candidates.
- Confidence is categorical rather than statistical.
- Decision feedback does not automatically change future recommendations.
- Long-term decision outcomes are not yet tracked.
- Decision telemetry is not associated with authenticated users.
- Search, Support Intelligence, Intelligence, and Decision Support require some manual navigation between stages.
- External services may temporarily be unavailable.

---

# Future Improvements

Potential improvements include:

- Add `Analyze in Intelligence` actions to search results.
- Preserve product/record context across the workflow.
- Add one-click handoff from Support Intelligence into Intelligence.
- Carry product context into Decision Support.
- Track whether selected recommendations were actually completed.
- Add aggregate decision telemetry dashboards.
- Add semantic search.
- Add typo tolerance.
- Add synonym expansion.
- Expand lifecycle information beyond macOS and Chrome.
- Add authenticated user roles.
- Improve confidence calibration.
- Add accessibility testing.
- Add additional usability testing.
- Add configurable organization-specific criteria such as compatibility, urgency, risk, and deployment cost.

---

# System Architecture

BryghtCentral separates major responsibilities across routes, services, models, templates, and static assets.

```text
Browser
   ↓
Flask Routes
   ↓
Services
   ↓
SQLAlchemy Models
   ↓
Cloud MySQL
   ↓
Templates
   ↓
Browser
```

External acquisition follows:

```text
External API / Web Page / RapidAPI
        ↓
Acquisition Service
        ↓
Validation / Processing
        ↓
Persistence or Live Context
        ↓
BryghtCentral Interface
```

Intelligence follows:

```text
User Request
   ↓
A4 Search Service
   ↓
Retrieved Lifecycle Records
   ↓
Context Builder
   ↓
Prompt Builder
   ↓
Gemini
   ↓
Structured JSON
   ↓
Pydantic + Application Validation
   ↓
IntelligenceResult
```

Decision Support follows:

```text
Validated Intelligence
   ↓
Explanation
   ↓
Evidence
   ↓
Alternatives
   ↓
Comparison
   ↓
Confidence
   ↓
Human Decision
   ↓
DecisionFeedback
```

---

# Application Organization

Important final-project files include:

```text
app.py

models/
    lifecycle.py
    search_event.py
    intelligence_result.py
    decision_feedback.py

routes/
    main.py
    lifecycle_records.py
    search.py
    intelligence.py
    decision_support.py

services/
    lifecycle_api.py
    apple_scraper.py
    rapidapi_security.py
    lifecycle_persistence.py
    search_service.py
    context_builder.py
    prompts.py
    intelligence_service.py
    intelligence_validator.py
    intelligence_persistence.py
    decision_support.py
    decision_feedback_service.py

templates/
    base.html
    index.html
    assets.html
    support_intelligence.html
    stored_releases.html
    lifecycle_form.html
    search.html
    search_history.html
    intelligence.html
    intelligence_history.html
    decision_support.html
    error.html

static/
    style.css
    screenshots/
```

Separating responsibilities was one of the most important architectural decisions in the project.

---

# Technology Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- Flask-Migrate
- Alembic
- PyMySQL
- MySQL / MariaDB
- python-dotenv
- Requests
- BeautifulSoup
- Pydantic
- HTML
- CSS
- Jinja
- Git
- GitHub
- CI Keys
- SSH tunneling
- Gemini Developer API
- Gemini REST `generateContent`
- RapidAPI
- CISA Known Exploited Vulnerabilities catalog

---

# Environment Variables

Create a local `.env` file.

Required variables include:

```text
DB_USERNAME=
DB_PASSWORD=
DB_HOST=127.0.0.1
DB_PORT=3307
DB_NAME=
SECRET_KEY=

GEMINI_API_KEY=
GEMINI_MODEL=gemini-3.6-flash

RAPIDAPI_KEY=
RAPIDAPI_HOST=oss-package-security-vulnerabilities-supply-chain-api.p.rapidapi.com
```

Actual credentials must never be committed to Git.

`.env.example` contains safe placeholders only.

---

# Installation

## 1. Clone the Repository

```bash
git clone <repository-url>
cd bryan-it401-project
```

Switch to the final branch:

```bash
git switch bryan-it401-final
```

## 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate on macOS / Linux:

```bash
source .venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Configure Environment Variables

Create:

```text
.env
```

using `.env.example` as a reference.

---

# Database Connection

When running locally, start the SSH tunnel first:

```bash
ssh -N -T \
-o IdentitiesOnly=yes \
-o ExitOnForwardFailure=yes \
-L 127.0.0.1:3307:127.0.0.1:3306 \
-i ~/.ssh/cikeys \
-p 22 \
YOUR_CPANEL_USERNAME@csuci.dooo.host.reclaimhosting.com
```

Keep that Terminal session open.

---

# Database Migrations

Apply all migrations:

```bash
flask db upgrade
```

Check the current revision:

```bash
flask db current
```

Check the migration head:

```bash
flask db heads
```

The A6 decision-feedback migration is:

```text
15fd1e3b8b4e_create_decision_feedback_table.py
```

---

# Running the Application

Start Flask:

```bash
flask run
```

Open:

```text
http://127.0.0.1:5000
```

Primary routes include:

```text
/
/assets
/support-intelligence
/stored-releases
/stored-releases/create
/search
/search-history
/intelligence
/intelligence-history
/decision-support
/decision-support/<int:result_id>
```

---

# Screenshots

The repository includes screenshot evidence from earlier assignments and A6.

A6 evidence includes:

```text
static/screenshots/a6-recommendation-interface.png
static/screenshots/a6-alternatives-comparison.png
static/screenshots/a6-feedback-interface.png
static/screenshots/a6-feedback-saved.png
static/screenshots/a6-decision-telemetry.png
```

Recommended final-project screenshots also include:

- Support Intelligence with lifecycle data
- RapidAPI CISA KEV Security Context results
- Search and ranking
- Generated Intelligence
- Decision Support comparison
- Saved feedback telemetry
- Branded 404 page

---

# System Evolution Reflection

## What foundation was created in A1?

A1 established BryghtCentral as a reusable Flask application with shared navigation, consistent page layout, an Asset Directory, and the basic project structure used throughout the semester.

The most important result was creating one application that later assignments could extend instead of building separate demonstrations.

## How did A2 expand the application's information sources?

A2 moved BryghtCentral beyond local application data by adding external information acquisition.

It added:

- API-based lifecycle information
- Responsible scraping of Apple's public Security Releases page
- Processing of external information
- Source attribution
- External-source error handling

The final system later added RapidAPI CISA KEV security context as an additional source.

## Why was persistence necessary in A3?

Persistence allowed acquired lifecycle information to remain available across sessions and to multiple users.

A3 introduced:

- Cloud MySQL
- SQLAlchemy models
- Flask-Migrate
- Validation
- Duplicate prevention
- Provenance metadata
- CRUD

Without persistence, Search and Intelligence would depend entirely on live external services.

## How did A4 improve access to stored information?

A4 converted the stored lifecycle database into a retrieval system.

It added:

- Keyword search
- Multi-field retrieval
- Filters
- Ranking
- Sorting
- Pagination
- Helpful no-results behavior
- Search telemetry

A4 also established the retrieval layer later reused by A5.

## What intelligence was added in A5?

A5 added retrieval-augmented lifecycle recommendations using Gemini.

The application retrieves relevant lifecycle records, builds bounded context, generates structured intelligence, validates the output, verifies supporting record IDs, and persists successful results.

Supported recommendations are:

```text
KEEP
UPGRADE
REPLACE
INVESTIGATE
```

## How did A6 make the intelligence more useful to a person?

A6 transformed the generated recommendation into a human-centered decision experience.

It added:

- Explanation
- Supporting evidence
- Alternatives
- Benefits
- Risks and tradeoffs
- Confidence
- Accept / reject / alternative controls
- Usefulness rating
- Optional comments
- Decision telemetry

This preserves human control over the final action.

## Which architectural decision had the greatest effect?

The most important architectural decision was separating responsibilities among:

```text
routes
services
models
templates
```

A5 reused the A4 retrieval service rather than creating another search implementation.

A6 reused validated A5 results rather than making another AI request.

This separation reduced duplicated logic and made final-system integration much easier.

## What was the most significant limitation?

The most significant remaining limitation is workflow continuity.

Search, Support Intelligence, Intelligence, and Decision Support all function correctly, but some transitions require users to manually navigate and re-enter context.

Both test users identified this as the clearest usability improvement.

The underlying lifecycle dataset is also currently concentrated on macOS and Google Chrome.

## What would A7 include if four additional weeks were available?

An A7 iteration would focus on improving integration and measurable outcomes rather than adding another unrelated feature.

Priorities would include:

- Direct `Analyze in Intelligence` actions from search results
- One-click Support Intelligence → Intelligence handoff
- Product/record context preserved across the workflow
- Outcome tracking after a decision
- Aggregate decision analytics
- Expanded lifecycle products
- Semantic retrieval
- Typo tolerance
- Authentication and roles
- Better confidence calibration
- Accessibility testing
- Larger user evaluation

The goal would be to make the existing workflow more continuous, measurable, and useful rather than simply increasing feature count.

---

# Assignment Progress

```text
A1 — Application Foundation                 Complete
A2 — Information Acquisition                Complete
A3 — Information Persistence                Complete
A4 — Search and Information Retrieval       Complete
A5 — Intelligence Generation                Complete
A6 — Intelligent Decision Support           Complete
Final — Integrated Web Intelligence System Complete
```

BryghtCentral now integrates the complete information lifecycle:

```text
Acquire
   ↓
Validate
   ↓
Persist
   ↓
Retrieve
   ↓
Generate Intelligence
   ↓
Support a Decision
   ↓
Capture Feedback
   ↓
Evaluate
```

The Final Web Intelligence System combines acquisition, persistence, retrieval, generated intelligence, human-centered decision support, feedback, telemetry, reliability, security, and evaluation into one BryghtCentral application.
