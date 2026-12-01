"""Sequential, threaded and asyncio execution of four independent jobs.

Each job simulates a two-second I/O wait and works only on the fixed
input snapshot, so no job depends on another job's result.
"""
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Callable, Dict, List

from constants import JOB_DELAY_SECONDS
from services import calculate_grade

# Fixed input snapshot shared by all jobs.
SNAPSHOT: Dict[str, Any] = {"id": 101, "name": "Sample Student", "mark": 88}

JOB_NAMES = ("save_record", "calculate_grade", "prepare_report", "send_notification")


def _result(job: str) -> Dict[str, Any]:
    """Local simulated output for each job (no network or database)."""
    s = SNAPSHOT
    outputs = {
        "save_record": f"Record saved for student #{s['id']} ({s['name']})",
        "calculate_grade": f"Mark {s['mark']} -> grade {calculate_grade(s['mark'])}",
        "prepare_report": f"Report prepared for {s['name']}: mark {s['mark']}",
        "send_notification": f"Notification sent to {s['name'].lower().replace(' ', '.')}@example.edu",
    }
    return {"job": job, "output": outputs[job]}


# ---- blocking jobs (sequential and threaded modes) -------------------------
def _blocking_job(job: str, delay: float = JOB_DELAY_SECONDS) -> Dict[str, Any]:
    time.sleep(delay)
    return _result(job)


def run_sequential(delay: float = JOB_DELAY_SECONDS) -> List[Dict[str, Any]]:
    """Run the four jobs one after another (about 4 x delay)."""
    return [_blocking_job(job, delay) for job in JOB_NAMES]


def run_threaded(delay: float = JOB_DELAY_SECONDS) -> List[Dict[str, Any]]:
    """Run the four jobs in a thread pool; wait for all (about 1 x delay)."""
    with ThreadPoolExecutor(max_workers=len(JOB_NAMES)) as pool:
        futures = [pool.submit(_blocking_job, job, delay) for job in JOB_NAMES]
        return [f.result() for f in futures]


# ---- asynchronous jobs (async mode) ---------------------------------------
async def _async_job(job: str, delay: float) -> Dict[str, Any]:
    await asyncio.sleep(delay)
    return _result(job)


async def _gather_jobs(delay: float) -> List[Dict[str, Any]]:
    return list(await asyncio.gather(*(_async_job(job, delay) for job in JOB_NAMES)))


def run_async(delay: float = JOB_DELAY_SECONDS) -> List[Dict[str, Any]]:
    """Run the four jobs as asyncio tasks; wait for all (about 1 x delay)."""
    return asyncio.run(_gather_jobs(delay))


RUNNERS: Dict[str, Callable[..., List[Dict[str, Any]]]] = {
    "sequential": run_sequential,
    "threaded": run_threaded,
    "async": run_async,
}


def process(mode: str, delay: float = JOB_DELAY_SECONDS) -> Dict[str, Any]:
    """Run the selected mode and return results with server-side elapsed time."""
    start = time.perf_counter()
    results = RUNNERS[mode](delay)
    elapsed = time.perf_counter() - start
    return {"mode": mode, "jobs": len(results), "elapsed_seconds": round(elapsed, 3), "results": results}
