
try:
    import nbformat  # type: ignore[import-not-found]
except ModuleNotFoundError as exc:
    raise SystemExit(
        "Missing dependency 'nbformat'. Install it with: python -m pip install nbformat"
    ) from exc

try:
    from nbconvert import HTMLExporter  # type: ignore[import-not-found]
except ModuleNotFoundError as exc:
    raise SystemExit(
        "Missing dependency 'nbconvert'. Install it with: python -m pip install nbconvert"
    ) from exc

notebook_file = "Data_Visualization.ipynb"

with open(notebook_file, "r", encoding="utf-8") as file:
    notebook = nbformat.read(file, as_version=4)

exporter = HTMLExporter()

html_data, resources = exporter.from_notebook_node(notebook)

with open("Data_Visualization.html", "w", encoding="utf-8") as file:
    file.write(html_data)

print("HTML exported successfully!")
print("File: Data_Visualization.html")
