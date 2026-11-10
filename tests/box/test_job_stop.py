"""
box.job.install_stop: SIGTERM asks the job itself to stop cleanly, and kills a forked child of the job (a worker of
multiprocessing.Pool inherits the handler; a worker that only raised the flag would never die and Pool.terminate()
would wait for it for ever).
"""

import os
import sys
import time
import signal
import multiprocessing
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from box import job

WAIT = 20


@pytest.fixture
def stop_installed(monkeypatch):
    before = signal.getsignal(signal.SIGTERM)
    monkeypatch.setattr(job, "STOP_REQUESTED", False)
    job.install_stop()
    yield
    signal.signal(signal.SIGTERM, before)


def test_sigterm_asks_the_job_itself_to_stop(stop_installed):
    os.kill(os.getpid(), signal.SIGTERM)

    assert job.stop_requested()


def test_sigterm_kills_a_forked_child_of_the_job(stop_installed):
    child = os.fork()
    if child == 0:
        time.sleep(WAIT)
        os._exit(0)

    time.sleep(0.2)
    os.kill(child, signal.SIGTERM)
    _, status = os.waitpid(child, 0)

    assert os.WIFSIGNALED(status) and os.WTERMSIG(status) == signal.SIGTERM
    assert not job.stop_requested()


@pytest.mark.timeout(WAIT)
def test_a_pool_opened_by_the_job_can_be_terminated(stop_installed):
    with multiprocessing.Pool(2) as pool:
        assert pool.map(abs, [-1, 2]) == [1, 2]
        workers = list(pool._pool)

    assert all(not worker.is_alive() for worker in workers)
