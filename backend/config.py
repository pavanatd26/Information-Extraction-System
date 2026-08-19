from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
MODELS_DIR = BASE_DIR / "models"
DATASETS_DIR = BASE_DIR / "datasets"
OUTPUT_DIR = BASE_DIR / "outputs"

MODEL_NAME = "en_core_web_sm"
MAX_FILE_SIZE_MB = 10
SUPPORTED_EXTENSIONS = {".txt", ".pdf", ".docx"}

CONFIDENCE_THRESHOLD = 0.50

OUTPUT_DIRS = {
    "reports": OUTPUT_DIR / "reports",
    "csv": OUTPUT_DIR / "csv",
    "json": OUTPUT_DIR / "json",
    "graphs": OUTPUT_DIR / "graphs",
    "timelines": OUTPUT_DIR / "timelines",
}

for directory in OUTPUT_DIRS.values():
    directory.mkdir(parents=True, exist_ok=True)
