import sys
from pathlib import Path

# Agrega la raíz del proyecto (Practicas python) al path para poder importar "data"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from data.countries_data import countries_data

print(len(countries_data))

