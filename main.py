from audit_engine.dataset_profiler import load_dataset, profile_dataset
from audit_engine.code_auditor import audit_python_file
from audit_engine.notebook_auditor import audit_notebook
def run_dataset_audit(file_path):

    print("\nSTARTING DATASET AUDIT")

    df = load_dataset(file_path)

    results = profile_dataset(df)

    return results

def run_python_audit(file_path):

    print("\nSTARTING PYTHON CODE AUDIT")

    results = audit_python_file(file_path)

    return results

def run_notebook_audit(file_path):

    print("\nSTARTING NOTEBOOK AUDIT")

    results = audit_notebook(file_path)

    return results