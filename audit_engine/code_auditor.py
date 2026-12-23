import ast
import os

def audit_python_file(file_path):

    audit_results = []

    with open(file_path, "r", encoding="utf-8") as file:
        code = file.read()

    print("\nPYTHON CODE AUDIT")
    print("--------------------")

    print("File:", file_path)

    try:
        tree = ast.parse(code)
        print("Syntax Check: Passed")

    except SyntaxError as error:
        print("Syntax Error:", error)

        audit_results.append({
            "type": "Syntax Error",
            "message": str(error),
            "severity": "Error"
        })

        return audit_results

    imported_names = {}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported_names[alias.asname or alias.name.split(".")[0]] = node.lineno

        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                imported_names[alias.asname or alias.name] = node.lineno

    used_names = {
        node.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Name)
    }

    for name, line in imported_names.items():
        if name not in used_names:
            print(f"WARNING: Unused import '{name}' at line {line}")

            audit_results.append({
                "type": "Unused Import",
                "name": name,
                "line": line,
                "severity": "Warning"
            })

    print("\nCODE AUDIT SUMMARY")
    print("--------------------")

    if audit_results:
              print("Total issues found:", len(audit_results))
    else:
               print("No issues found.")

    return audit_results

if __name__ == "__main__":

    results = audit_python_file("test_code.py")

    print("\nSAVED CODE AUDIT RESULTS:")
    print(results)