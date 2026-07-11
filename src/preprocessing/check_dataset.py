from pathlib import Path

REQUIRES_FILES = {

      "hosp": [
        "patients.csv.gz",
        "admissions.csv.gz",
        "labevents.csv.gz",
        "diagnoses_icd.csv.gz",
        "prescriptions.csv.gz",
    ],
    "icu": [
        "icustays.csv.gz",
        "chartevents.csv.gz",
        "inputevents.csv.gz",
        "outputevents.csv.gz",
        "d_items.csv.gz",
    ],
    "note": [
        "discharge.csv.gz",
        "radiology.csv.gz",
    ],
}

