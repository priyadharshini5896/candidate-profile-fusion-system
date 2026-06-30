# Candidate Profile Fusion System

## Overview

The Candidate Profile Fusion System combines candidate information from multiple sources into a single standardized JSON profile. It reads structured data from CSV and JSON files, extracts information from an unstructured resume (PDF), normalizes the data, resolves conflicts, and generates a configurable JSON output.

## Features

- Read candidate information from:
  - CSV
  - JSON
  - Resume (PDF)
- Normalize email, phone number, and skills
- Merge data from multiple sources
- Conflict resolution using source priority:
  - JSON > CSV > Resume
- Runtime custom output configuration
- Confidence score generation
- Provenance tracking
- Generate final candidate profile in JSON format

## Project Structure

Candidate-Profile-Fusion/
│
├── input/
│   ├── candidates.csv
│   ├── candidates.json
│   ├── resume.pdf
│   └── config.json
│
├── output/
│   └── candidate_profile.json
│
├── utils.py
├── merger.py
├── runtime_config.py
├── main.py
├── requirements.txt
└── README.md

## Technologies Used

- Python
- Pandas
- PDFPlumber
- Phonenumbers
- JSON

## How to Run
Open CLI

1. Install dependencies
pip install -r requirements.txt

2. Execute
python main.py

3. Output
The generated profile is saved in:

output/candidate_profile.json

## Merge Strategy

When the same field exists in multiple sources, the following priority is applied:

JSON → CSV → Resume

Duplicate skills are merged, and the source of each selected field is recorded using provenance.

## Runtime Configuration

The output can be customized using `config.json`:

- Select output fields
- Rename fields
- Enable/disable confidence score
- Enable/disable provenance

## Sample Output

json
{
    "candidate_id": 101,
    "full_name": "Priyadharshini",
    "email": "priyadharshini@gmail.com",
    "phone": "+919876543210",
    "skills": [
        "Python",
        "Java",
        "SQL"
    ],
    "experience": "Software Intern",
    "confidence_score": 0.88,
    "provenance": {
        "name": "JSON",
        "email": "JSON",
        "phone": "CSV",
        "skills": ["JSON", "Resume"]
    }
}
