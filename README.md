# Candidate Data Transformation Engine

## Overview

The Candidate Data Transformation Engine is a Python-based application that combines candidate information from multiple data sources into a single canonical profile.

The project reads structured and unstructured candidate data, normalizes the information, resolves duplicate values, assigns confidence scores, tracks data provenance, and exports the final profile as JSON.

---

## Features

- Read candidate information from multiple sources
  - Structured CSV file
  - Unstructured Resume (TXT)

- Parse resume information
  - Name
  - Email
  - Phone
  - Skills
  - Experience
  - Education

- Normalize data
  - Email addresses
  - Phone numbers
  - Skills

- Merge candidate information into a canonical schema

- Calculate confidence scores

- Track provenance (source of each field)

- Runtime configurable output using a JSON configuration file

- Export final profile as JSON

- Command Line Interface (CLI)

---

## Project Structure

```
CandidateTransformer/
│
├── config/
│   └── default.json
│
├── data/
│   ├── recruitment.csv
│   └── resume.txt
│
├── output/
│   └── profile.json
│
├── src/
│   ├── main.py
│   ├── csv_parser.py
│   ├── resume_parser.py
│   ├── merger.py
│   ├── normalizer.py
│   ├── confidence.py
│   └── projection.py
│
├── tests/
│   └── test_pipeline.py
│
└── README.md
```

---

## Technologies Used

- Python 3
- argparse
- csv
- json
- re (Regular Expressions)
- pytest

---

## Input Files

### CSV (Structured)

Example:

```csv
name,email,phone,current_company,title
John Smith,john@gmail.com,9876543210,Google,Software Engineer
```

### Resume (Unstructured)

Example:

```
John Smith

Software Engineer

Email: john@gmail.com

Phone: +91 9876543210

Experience: 5 years

Skills:
Python
Java
React

Education:
B.Tech in Computer Science
```

---

## Canonical Schema

The final candidate profile contains:

- candidate_id
- full_name
- emails
- phones
- location
- links
- headline
- years_experience
- skills
- experience
- education
- provenance
- overall_confidence

---

## Normalization Rules

### Email

Converts all email addresses to lowercase.

Example:

```
John@GMAIL.com
```

↓

```
john@gmail.com
```

---

### Phone

Removes spaces and special characters and converts phone numbers into a standard format.

Example:

```
9876543210
```

↓

```
+919876543210
```

---

### Skills

- Removes duplicate skills
- Converts skills to title case

Example:

```
python
Python
JAVA
```

↓

```
Python
Java
```

---

## Merge Strategy

The application combines information from multiple sources using the following rules:

- Resume data is preferred for personal details.
- CSV data is preferred for employment information.
- Duplicate values are removed.
- Missing values are represented as `null`.

---

## Confidence Strategy

Confidence scores are assigned using simple rules:

| Source Availability | Confidence |
|--------------------|------------|
| Resume + CSV | 1.0 |
| Resume only | 0.8 |
| CSV only | 0.7 |
| Missing | 0.0 |

---

## Provenance

Each field stores information about its source.

Example:

```json
{
    "field": "emails",
    "source": "resume,csv"
}
```

---

## Runtime Configuration

The output fields are controlled using a configuration file.

Example:

```json
{
    "fields": [
        "candidate_id",
        "full_name",
        "emails",
        "phones"
    ]
}
```

Changing the configuration changes the output without modifying the application code.

---

## Running the Project

Run the application using:

```bash
python src/main.py --csv data/recruitment.csv --resume data/resume.txt --config config/default.json
```

---

## Output

The generated profile is saved as:

```
output/profile.json
```

---

## Running Tests

Run all tests using:

```bash
pytest
```

---

## Future Improvements

- Support PDF and DOCX resume parsing
- LinkedIn integration
- GitHub profile integration
- Better resume parsing using NLP
- More advanced confidence calculation
- Support multiple candidate records
- REST API implementation

---

