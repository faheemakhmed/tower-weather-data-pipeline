# Simple Weather Data Pipeline

A simple ETL pipeline that extracts weather data and loads it into a PostgreSQL database. 

Built with **Python**, **Tower.dev** (Compute), and **Neon.tech** (Storage).

---

##  Architecture

[Open-Meteo API]  
      (JSON)  
[Tower.dev Runner] <--- (Python ETL Script)  
      (Clean Data)  
[Neon.tech Database] <--- (PostgreSQL)

---

##  Tech Stack

* **Language:** Python 3.9+
* **Infrastructure:** [Tower.dev](https://tower.dev) (Serverless Script Runner)
* **Database:** [Neon.tech](https://neon.tech) (Serverless Postgres)
* **Libraries:** Pandas, SQLAlchemy, Psycopg2, Requests

---

## How to Run

### 1. Prerequisites
* A **Tower.dev** account.
* A **Neon.tech** database project.
* The Tower CLI installed:
    ```bash
    pip install tower-cli
    ```

### 2. Setup
Clone the repository and login to Tower:
```bash
tower login
```

### 3. Configure Secrets
The pipeline needs your Neon Database URL to run in the cloud.
Go to your Neon Dashboard and copy the Connection String.
Set it as a secret in Tower:
```bash
tower secrets set DATABASE_URL="your neon database connection string"
```

### 4. Deploy & Run
Push the code to Tower's infrastructure:
```Bash
tower deploy
```
Trigger the pipeline manually:
```Bash
tower run
```
Watch the logs stream in real-time:
```Bash
tower logs -f
```

### 5. Project Structure
```bash
.
├── Towerfile        # Infrastructure config (Defines schedule & packages)
├── pipeline.py      # The ETL Logic (Extract -> Transform -> Load)
└── README.md        # This documentation
```
