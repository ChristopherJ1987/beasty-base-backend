![Beasty Base Banner](image.png)

# Beasty Base

*`Beasty Base`* is an open-source, multi-tenant backend database infrastructure built to power modern, lightweight web applications for mission-aligned animal welfare organizations. Developed under the *`Beyond Binary`* community initiative, it provides a centralized, secure, and highly scalable data engine tailored specifically with animal welfare in mind.

## About the Project

In the animal rescue ecosystem, organizations can struggle with fragmented data tools, cost-prohibitive software, or overly complicated platforms. *`Beasty Base`* solves this by offering a "Shared Engine, Isolated Views" architecture.

Using a single, highly optimized relational database schema, it allows multiple distinct client frontends to securely manage their data from a single hosted instance. This drastically minimizes development lifecycle overhead for new sites, eliminates data redundancy, and provides a pathway toward a unified community adoption network.

### Who It Is Made to Serve

- `Animal Rescue Groups:` Focused heavily on active intake pipelines, foster network tracking, application statuses, and community adoptions.
- `Animal Shelters:` Engineered to handle volume intake, physical location tracking, kennel assignments, and monitoring length of stay.
- `Veterinary Clinics:` Tailored for clinics doing community pro-bono work, taking in strays, or hosting internal foster programs while looking for forever homes.

## How It Works & User Interaction

Beasty Base separates the raw data engine from the visual design of each client website (Headless Architecture).

1. `Strict Multi-Tenancy ("Walled Off"):` Every organization owns an isolated profile. Utilizing a strict data isolation layer via unique organizational IDs, a user from *Rescue A* can dynamically create, read, update, and delete (CRUD) their records but remains completely walled off from accessing *Rescue B*.
2. `Global Data Standards:` To ensure rapid search optimization and data consistency across all platforms, universal datasets (such as specific species categories, stadardized species/breed registers, geographic city/state indices, and a shared malicious/banned adopter registry) are maintained globally.
3. `Decoupled File Storage:` High-resolution animal imagery, video files, and medical PDF records are offloaded directly to scalable cloud object storage. The core database strictly logs lightweight URLs, maintaining fast response queries.
4. `Flexible Interaction:` In the initial phases, data is populated programatically and via secure admin tools. Future phases will introduce custom administrative dashboards, giving each individual organization an intuitive, spreadsheet-easy web interface.

## Product & Development Roadmap

The development lifecycle of Beasty Base is divided into strategic milestones to build value incrementally while maintaining clean, manageable code.

**Phase 1: The Core Relational Engine**
- [X] Establish local monorepo directory tree and isolate child microservices.
- [X] Set up Python virtual environment and establish core Django framework modules.
- [X] Secure remote Git submodules and sync version control pipelines with GitHub.
- [X] Write explicit Django database models mapping out relational tables (Organizations, Animals, AnimalPhotos/Assets, Users).
- [ ] Connect the local engine to a local PostreSQL instance.
- [ ] Pre-populate globale database registers (standardized species and breeds).
- [ ] Populate initial client data manually using the robust, native Django Admin utility.

**Phase 2: Core Read-Only API Execution (V1 Launch)**
- [ ] Develop secure REST API endpoints to allow read-only data queries.
- [ ] Implement explicit *slug*-based URL filtering to ensure frontends pull *only* their specific animal rosters.
- [ ] Launch the first live client frontend website using Beasty Base as its remote data source.
- [ ] Integrate cloud object storage architecture (Amazon S3/BackBlaze B2) to host pet photos and medical records outside the main database tables.

**Phase 3: Administrative Dashboards & Full Write Access (V2)**
- [ ] Extend the Django authentication structure to associate unique `User` accounts with specific `Organization` IDs.
- [ ] Begin front-end design of a custom administrative dashboard from scratch.
- [ ] Expose safe write endpoints (POST, PUT, DELETE) protected by strict authorization parameters, allowing organizations to log in and add/edit their own pets securely.
- [ ] Introduce local analytic tracking triggers to record core performance metrics (e.g., total rescues saved, animals adopted, historical timelines).

**Phase 3: Advanced Aggregation & Ecosystem Scale (V3+)**
- [ ] Build out automated metrics calculation suites, focussing on "Average Length of Stay" metrics to highlight long-term residents.
- [ ] Launch a public, multi-tenant aggregator platform (similar to PetFinder) that strips away individual organizational filters to showcase all "Available" animals across the entire network in a single search interface.
- [ ] Explore automated external web integrations (e.g., microchip registry verification endpoints).

---

## Local Development Quickstart

### 1. Spin up the Database (macOS Homebrew)
# Start the Postgres service
brew services start postgresql@14
# Stop the Postgres service (when done for the night)
brew services stop postgresql@14

### 2. Activate the Backend Virtual Environment
# Navigate to backend
cd beasty-base-backend
# Activate virtual environment
source venv/bin/activate
# Deactivate virtual environment
deactivate

# Start Django local server
python manage.py runserver

## SuperUser Details:
username - christopherj
email - christopherbjones1987@gmail.com
password - christopher_j_developer_4

---

*The greatness of a nation and its moral progress can be judged by the way its animals are treated.*