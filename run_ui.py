"""Starts the dashboard:  python run_ui.py   ->  http://127.0.0.1:8000"""
import argparse
import os
import sys
import threading
import webbrowser

import uvicorn

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)                     # main.py and the data/ + leads/ folders are relative to the project
sys.path.insert(0, ROOT)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Google Maps Lead Scraper dashboard")
    parser.add_argument("--host", default="127.0.0.1", help="127.0.0.1 = only this computer can open it")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-browser", action="store_true", help="don't open the browser automatically")
    args = parser.parse_args()

    if not args.no_browser:
        threading.Timer(1.5, lambda: webbrowser.open(f"http://127.0.0.1:{args.port}")).start()
    uvicorn.run("webapp.server:app", host=args.host, port=args.port, log_level="warning")
