# TestForge

TestForge is a white-box testing framework for RESTful APIs. It utilizes genetic algorithms (via PyGAD) to automate the generation of fault-revealing test cases, improving validation efficiency and identifying critical edge-case failures.

## Features
- **Coverage-Guided Generation**: Employs genetic algorithms to evolve test payloads that target hidden edge cases.
- **REST API Validation**: Integrates with Flask applications and Python's `unittest` framework to execute testing workflows.
- **Automated Reporting**: Generates HTML and JSON code coverage reports to visualize test effectiveness.

## Tech Stack
- Python
- Flask
- PyGAD (Genetic Algorithm)
- `unittest`
- `coverage`

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com/pauljayakar30/TestForge.git
   cd TestForge
   ```

2. **Set up the virtual environment & install dependencies:**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   
   pip install -r requirements.txt
   ```

3. **Run the tests:**
   ```bash
   python run_tests.py
   ```
   This will start the target API, launch the TestForge GA Engine, discover vulnerabilities, and generate the coverage reports in `htmlcov/` and `coverage.json`.
