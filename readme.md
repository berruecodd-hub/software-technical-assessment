# Bosch Software Technical Assessment

**Done by Dilan Daniel Sandoval Berrueco as part of the technical evaluation**

### Now live on https://danielberrueco-technical-assessment.onrender.com/

## Problem Description
A production line generates operating records. Build a program that processes
those records and reports production metrics.

## Solution Architecture
The project uses a modular, pipeline-style architecture that separates data ingestion, cleaning, analytics, and reporting into independent components which have made it possible for implementation of FastAPI and deployment on Render.

### Data Flow
`Raw CSV` → **`processing.py`** → *(Clean DataFrame + `deletedRows`)* → **`analytics.py`** → *(Metrics Dictionary)* → **PDF Report**

### Module Responsibilities
* **`main.py`** Loads the input dataset, passes data between modules and triggers report generation.
* **`processing.py` (Data Cleaning):** Implements a pure function, `dataProcessing(df)`, that standardizes casing, parses timestamps, imputes missing values according to business rules, drops unrecoverable rows, and flags row-level anomalies in a `Has Errors` column. Returns `(newDf, deletedRows)`.
* **`analytics.py` (Metrics):** Implements `analysis(df, deletedRows)` to compute the five core manufacturing KPIs (Key Performance Indicator) as a dictionary.
* **`app.py` (FastAPI):** python file that build the API routes for deployment on a free hosting service. It provides the landing html page and invokes `main.py`'s orchestrator function to generate the final report.
* **PDF Reporting (`reportlab`):** Takes the processed metrics dictionary to generate a comprehensive and readable pdf file as well as printing rows that had errors along with the originals for quick comparison.
* **Automated Tests (`pytest` / `pytest-mock`):** Validates cleaning rules, edge cases, and metric calculations independently of the entry point.

## Design Decisions
### Pure functions over global state:
Passing `df` and `deletedRows` explicitly prevents side effects and keeps the pipeline reusable for future API uploads.
### Error tracking before imputation:
The `Has Errors` boolean flag captures data quality issues *prior* to filling missing values so error rates reflect the raw input rather than the cleaned output.
### Managing missing and invalid values
After a complete analysis of the original data on what each datum represents and how each one correlates to one another the core decisions were:
* **Timestamp:** when standardizing this field it already deals with invalid and missing values by leaving them as nan for predicting the approximated date may lead to mistakes.
* **Machine ID:** missing values are replaced with 'UNKNOWN'
* **Product ID:** missing values are replaced with 'UNKNOWN'
* **Cycle Time:** missing and invalid values are replaced with a 0 if the Production Status is 'DOWNTIME', otherwise the average time is taken as the new value as to not disturb data.
* **Production Status:** missing and invalid values are replaced with 'DOWNTIME' if the Cycle Time is 0. In any other case it is left as nan as it is not possible to correctly assess if it has been rejected or completed.
* **Defect Count:** for missing and invalid values it is left as nan to avoid messing the total count.
* **Temperature:** missing and invalid values are replaced by the average temperature of the whole report.
* **Deleted rows:** deleting rows should be avoided as much as possible, however it was decided to only delete those rows which had missing or invalid values in cycle time and in production status as to not disturb the final metrics. However, these are still counted for the total rows with errors.

** (Process and more detailed findings can be found in this repository in the `exploration` folder)

### End to End Pipeline
![Analytics, Reporting, and FastAPI Serving Pipeline](src/static/assets/pipeline.png)

## Technologies Used
* **Language:** Python 3.14.3
* **Data Processing:** `pandas 3.1.2` (CSV ingestion, type coercion, null imputation, and aggregations)
* **PDF Reporting:** `reportlab 5.2.0` (automated generation of the summary analytics report)
* **Testing:** `pytest 9.2.0` (unit tests)
* **Frontend:** Template for a landing `HTML` page with `CSS` stylesheet.
* **Version Control** `git`
* **Free Hosting Platform:** used Render for live deployment, providing the following URL: https://danielberrueco-technical-assessment.onrender.com/

## Installation Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/berruecodd-hub/software-technical-assessment.git
   cd repo_folder
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   (On Windows use `.venv\Scripts\activate` instead.)
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
## Run Instructions
Place your csv file in `/data`, to not change anything within the functions name it 'SampleData1.csv'.
After that simply run the entry point `main.py` as it manages the full pipeline
```bash
python3 main.py
```
This will execute the pipeline previously described:
1. Loads and cleans the dataset returning a new dataset with missing and invalid values managed, as well as a counter for unrecoverable rows.
2. Computes the 5 productions metrics.
3. Generates the final pdf report with metrics and rows with errors.
### FastAPI Server (Local)
Start the API locally:
```bash
uvicorn src.app:app --reload
```
It will provide an open port to see the page with the next possible routes:
* **Landing page:** http://127.0.0.1:8000/

* **Inline PDF report:** http://127.0.0.1:8000/report

* **Interactive API docs:** http://127.0.0.1:8000/docs

## Sample Results
[View Sample PDF Report](SampleReport.pdf) or visit the web page https://danielberrueco-technical-assessment.onrender.com/


## Tests Performed
Run the automated test suite with:
```bash
python -m pytest
```
* **Text normalization & placeholders:** Uppercasing text fields and filling missing `Machine ID` and `Product ID` values with `'UNKNOWN'`.
* **Row dropping & tracking:** Removing rows missing both `Production Status` and `Cycle Time` and accurately incrementing `deletedRows`.
* **Imputation rules:** Setting `Cycle Time` to `0` for `'DOWNTIME'` records, imputing non-downtime `Cycle Time` and `Temperature` with rounded means, and replacing negative `Defect Count` values with `pd.NA`.
* **Error flagging & edge cases:** Recording `Has Errors` prior to cleaning, leaving invalid timestamps as `nan`, and preserving unrecoverable `Production Status` values as `NaN`.
* **Analytics calculations:** Verifying average cycle time, total defects, machine count dictionary, and error percentage.

## Known Limitations
* **Unrecoverable values:** Timestamp and missing Production Status remain as nan which may exclude rows from specific checks.
* **Average imputation values:** Cycle Time and Temperature are filled with the average value when missing, this however can be affected by extreme outliners in the original data.
* **Invalid or missing defect counts:** as from the current state of the code it cannot assess the correct number of defects or even an aproximate as there is not sufficient data for this.
## AI Tools Used And Purpose
* **Google Gemini:** used as a "rubber duck" to which the plan, ideas and process was explained to receive some feedback. From the start it was limited from providing code or direct solutions. Also used for creating the data frames used in testing and help with the pdf formatting.
