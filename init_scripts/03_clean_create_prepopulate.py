import os
import subprocess


ROOT_FOLDER = "/workspace/init_scripts/bash/"

# List of bash scripts to execute in order.
bash_scripts = [
    os.path.join(ROOT_FOLDER, "00_full_pgsql_cleanup.sh"),
    os.path.join(ROOT_FOLDER, "01_create_db_and_schema.sh"),
    os.path.join(ROOT_FOLDER, "02_prepopulate_db.sh")
]

def run_script(script_path):
    print(f"Executing: {script_path}")
    try:
        result = subprocess.run(["bash", script_path],
                                check=True,
                                capture_output=True,
                                text=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error executing {script_path}:")
        print(e.stderr)
        # Stop execution if a script fails.
        raise

def main():
    for script in bash_scripts:
        run_script(script)

if __name__ == "__main__":
    main()
