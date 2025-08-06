import os
from pathlib import Path

def validate_environment():
    """Check environment variables."""
    required_vars = ["HF_TOKEN"]
    missing = [var for var in required_vars if not os.getenv(var)]

    if missing:
        print(f"⚠️  Missing environment variables: {missing}")
        print("Please check your .env file.")


def get_pdf_stats(pdf_folder: str) -> dict:
    """Return PDF statistics."""
    pdf_files = list(Path(pdf_folder).glob("*.pdf"))

    return {
        "total_files": len(pdf_files),
        "file_names": [f.name for f in pdf_files],
        "total_size_mb": sum(f.stat().st_size for f in pdf_files) / (1024 * 1024)
    }