from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__). resolve().parents[1]

DATA_RAW = BASE_DIR / 'data' / 'raw'
DATA_PROCESSED = BASE_DIR / 'data' / 'processed'
DATA_SUPPORT = BASE_DIR / 'data' / 'support'
OUTPUTS = BASE_DIR / 'outputs'
GRAFICOS = OUTPUTS / 'graficos'

for pasta in [DATA_RAW, DATA_PROCESSED, DATA_SUPPORT, OUTPUTS, GRAFICOS]:
    pasta.mkdir(parents=True, exist_ok=True)

load_dotenv(BASE_DIR / '.env', override=True)

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')