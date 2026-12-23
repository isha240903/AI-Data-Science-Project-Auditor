import nbformat
import ast

def audit_notebook(file_path):

    notebook = nbformat.read(file_path, as_version=4)

    print("\nJUPYTER NOTEBOOK AUDIT")
    print("--------------------")

    print("File:", file_path)

    print("Total cells:", len(notebook.cells))
    code_cells = 0
    markdown_cells = 0

    for cell in notebook.cells:

        if cell.cell_type == "code":
            code_cells += 1

        elif cell.cell_type == "markdown":
            markdown_cells += 1

    print("Code cells:", code_cells)
    print("Markdown cells:", markdown_cells)

    imported_names = {}
    used_names = set()
    syntax_errors = []

    for cell in notebook.cells:

        if cell.cell_type == "code":

            try:
                tree = ast.parse(cell.source)

                for node in ast.walk(tree):

                  if isinstance(node, ast.Import):
                     for alias in node.names:
                        imported_names[alias.asname or alias.name.split(".")[0]] = notebook.cells.index(cell) + 1

                  elif isinstance(node, ast.ImportFrom):
                     for alias in node.names:
                        imported_names[alias.asname or alias.name] = notebook.cells.index(cell) + 1

                  elif isinstance(node, ast.Name):
                     used_names.add(node.id)

            except SyntaxError as error:

                syntax_errors.append({
                     "cell_number": notebook.cells.index(cell) + 1,
                     "message": str(error),
                     "severity": "Error"
                })

    print("\nSYNTAX CHECK")
    print("--------------------")

    if syntax_errors:
        for error in syntax_errors:
            print("Syntax Error:", error["message"])

    else:
        print("No syntax errors found.")

    unused_imports = []

    for name, cell_number in imported_names.items():

        if name not in used_names:

            unused_imports.append({
                "type": "Unused Import",
                "name": name,
                "cell_number": cell_number,
                "severity": "Warning"
            })

    print("\nUNUSED IMPORT CHECK")
    print("--------------------")

    if unused_imports:
        for issue in unused_imports:
            print(issue)

    else:
        print("No unused imports found.")
    audit_results = syntax_errors + unused_imports

    print("\nNOTEBOOK AUDIT SUMMARY")
    print("--------------------")

    print("Total syntax errors:", len(syntax_errors))
    print("Total unused imports:", len(unused_imports))
    print("Total issues found:", len(audit_results))

    return audit_results


if __name__ == "__main__":

    results = audit_notebook("audit_engine/test_notebook.ipynb")

    print("\nSAVED NOTEBOOK AUDIT RESULTS:")
    print(results)    