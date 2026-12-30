import sys
import platform
import hashlib

from pathlib import Path
from importlib.metadata import version

project_root = Path(__file__).resolve().parents[1]

packages = [
    "numpy",
    "pandas",
    "matplotlib",
    "seaborn",
    "scikit-learn",
    "scipy",
    "joblib",
    "ipykernel"
]

lines = [
    f"Python: {sys.version.split()[0]}",
    f"Operating system: {platform.system()}",
    f"Architecture: {platform.machine()}",
    ""
]

for package in packages:
    lines.append(f"{package}: {version(package)}")

dataset = project_root / "data/raw/city_day.csv"

checksum = hashlib.sha256(
    dataset.read_bytes()
).hexdigest()

lines.extend([
    "",
    "Dataset: city_day.csv",
    f"SHA-256: {checksum}"
])

output = project_root / "research/software_versions.txt"

output.parent.mkdir(parents=True, exist_ok=True)
output.write_text("\n".join(lines) + "\n")

print(output.read_text())