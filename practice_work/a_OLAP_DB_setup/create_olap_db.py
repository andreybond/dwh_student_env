import os
import subprocess


ROOT_FOLDER = "/workspace/practice_work/01_OLAP_DB_setup"

# List of bash scripts to execute in order.
bash_scripts = [
    os.path.join(ROOT_FOLDER, "create_olap_db.sh")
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
