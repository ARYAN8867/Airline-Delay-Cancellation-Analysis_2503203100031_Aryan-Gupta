import nbformat
from pathlib import Path

file = Path("notebook/Airline_Delay_Cancellation_Analysis.ipynb")
nb = nbformat.read(file, as_version=4)

for cell in nb.cells:
    if cell.cell_type == "code":
        cell.source = cell.source.replace(
            '"dataset/airline_flights_clean.csv"',
            'str(Path("../dataset/airline_flights_clean.csv"))'
        )
        cell.source = cell.source.replace(
            "'dataset/airline_flights_clean.csv'",
            'str(Path("../dataset/airline_flights_clean.csv"))'
        )

nbformat.write(nb, file)
print("Notebook path updated successfully.")
print("Notebook location:", file.resolve())
