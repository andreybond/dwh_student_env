This is the student practice work project.

Your task is to:
1) Observe the PgSQL database
2) Design and implement the OLAP starschema database
3) Implement the ETL process using programming language of your choice (default is Python, but you can choose and add anything you want - granted it will be wrapped into Docker and I will be able to launch it and verify the results)
4) Implement Analytical queries for reports (CSV) generation - again have to be run from your chosen language and have to produce CSV files (they will be inspected for correctness by grading system)




# dwh_student_env

This project contains all resources required to initialize the OLTP source for the student environment. It includes:

- An OLTP schema SQL file (`services/db/init/oltp_schema.sql`) that defines the tables.
- Python scripts to generate clean CSV files for the OLTP data and an external CSV file that simulates third‑party data issues (missing values, malformed fields, duplicates).
- A bash script to copy these resources into a target folder, ready to be mounted into the PostgreSQL container of the student environment.

**Usage:**
1. Run the Python scripts in the `init_scripts/` folder to generate CSV files under `data/`.
2. Run the bash script `init_scripts/bash/copy_source_files.sh` to copy the SQL and CSV files into your target directory (this directory will later be mounted into the student environment's DB container).
