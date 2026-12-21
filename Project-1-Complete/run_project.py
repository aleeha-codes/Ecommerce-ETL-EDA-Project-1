"""Start both local servers from one terminal, or run only the ETL pipeline."""
import argparse
import subprocess
import sys
import secrets
import time
from pathlib import Path
import requests
from settings import get_settings

BASE_DIR = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pipeline-only", action="store_true", help="Generate CSVs and saved EDA plots, then stop")
    args = parser.parse_args()
    env_file = BASE_DIR / ".env"
    if not env_file.exists():
        env_file.write_text(
            "ECOMMERCE_API_URL=http://127.0.0.1:5001/products\n"
            + "ECOMMERCE_API_KEY=" + secrets.token_hex(24) + "\n",
            encoding="utf-8",
        )
        print("Created local .env configuration. Keep it private.", flush=True)
    url, key = get_settings()
    api = subprocess.Popen([sys.executable, "product_api.py"], cwd=BASE_DIR)
    child = None
    try:
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            if api.poll() is not None:
                raise RuntimeError("Product API stopped. Check its error above (port 5001 may already be in use).")
            try:
                r = requests.get(url, params={"limit": 1}, headers={"X-API-Key": key}, timeout=1)
                if r.status_code == 200:
                    break
                if r.status_code == 401:
                    raise RuntimeError("API key rejected; check .env and stop old servers.")
            except requests.RequestException:
                pass
            time.sleep(0.3)
        else:
            raise RuntimeError("Product API did not become ready. Check .env and port 5001.")
        if args.pipeline_only:
            command = [sys.executable, "ecommerce_pipeline.py"]
        else:
            print("Dashboard: http://127.0.0.1:5000", flush=True)
            command = [sys.executable, "-m", "flask", "--app", "app", "run", "--port", "5000", "--no-reload"]
        child = subprocess.Popen(command, cwd=BASE_DIR)
        return child.wait()
    except KeyboardInterrupt:
        return 0
    finally:
        for process in (child, api):
            if process is not None and process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()

if __name__ == "__main__":
    sys.exit(main())
