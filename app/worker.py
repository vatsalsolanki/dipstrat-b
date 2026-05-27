import time
from datetime import datetime


def run_worker() -> None:
    while True:
        # Placeholder worker loop for strategy scheduling and monitoring.
        print(f"[worker] heartbeat {datetime.now().isoformat()}", flush=True)
        time.sleep(10)


if __name__ == "__main__":
    run_worker()
