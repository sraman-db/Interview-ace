"""
mlservice/run.py
==================
Entrypoint: starts the FastAPI server with uvicorn.

Usage:
    # Development (auto-reload)
    python run.py

    # Production (adjust workers to CPU count)
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 2

Environment variables:
    ML_PORT         Port to listen on (default: 8000)
    ML_HOST         Host to bind to (default: 0.0.0.0)
    ML_RELOAD       Enable hot-reload (default: false, set to 'true' for dev)
    ML_WORKERS      Number of uvicorn workers (default: 1)
    LOG_LEVEL       Logging verbosity (default: info)
"""

import os
import logging
import uvicorn
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("mlservice.run")


def main():
    host     = os.getenv("ML_HOST",    "0.0.0.0")
    port     = int(os.getenv("ML_PORT", "8000"))
    reload   = os.getenv("ML_RELOAD",  "false").lower() == "true"
    workers  = int(os.getenv("ML_WORKERS", "1"))
    log_lvl  = os.getenv("LOG_LEVEL",  "info").lower()

    logger.info(f"Starting InterviewAI ML Service on {host}:{port}")
    logger.info(f"Reload={reload} | Workers={workers} | LogLevel={log_lvl}")

    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=reload,
        workers=workers if not reload else 1,  # workers > 1 incompatible with reload
        log_level=log_lvl,
        access_log=True,
    )


if __name__ == "__main__":
    main()
