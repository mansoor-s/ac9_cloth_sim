# SPDX-License-Identifier: GPL-3.0-or-later
"""Bpy-free, single-flight acquisition. Cancellation never waits for a native spawn.

The worker owns every new session until take() transfers it. An invalidated
worker disposes its own late result, even after Blender timers are removed.
"""
import json
import os
from pathlib import Path
import sys
import threading
import time
from . import live_session
from . import job_workspace
from . import result_names as RN
from ..solver import preload_config
from ..solver.lifecycle_trace import mark


class GuardDenied(RuntimeError):
    """A prohibition, never permission to use a different launch path."""


def dispose(session):
    if session is None:
        return
    while True:
        try:
            try:
                session.close()
            finally:
                process = session.process
                if process is not None:
                    process.kill()
                    process.wait()
            if session.cleanup():return
        except (OSError, ValueError):
            pass  # retain ownership and retry; never abandon a late child
        time.sleep(.05)


class Acquisition:
    """One pending owner, with an atomic cancellation/ownership-transfer boundary."""
    def __init__(self, key, factory):
        self.key = key
        self.lock = threading.Lock()
        self.done = threading.Event()
        self.cancelled = False
        self.result = None
        self.error = None
        self.thread = threading.Thread(target=self._run, args=(factory,), daemon=True,
                                       name='AC9 session acquisition')

    def start(self):
        try:
            self.thread.start()
        except RuntimeError as exc:
            self.error = exc
            self.done.set()

    def _run(self, factory):
        result = None
        start = time.monotonic()
        mark('native_acquire_begin', request=id(self))
        try:
            result = factory()
            mark('native_acquire_ready', request=id(self), seconds=time.monotonic()-start)
            # Keep ownership in this worker until take(), including cancellation
            # after CreateProcess returned but before the UI next polls us.
            with self.lock:
                self.result = result
            while True:
                with self.lock:
                    if self.result is None:
                        result = None
                        break
                    if self.cancelled:
                        result, self.result = self.result, None
                        break
                self.done.set()
                time.sleep(.01)
            if self.cancelled and result and result.get('owned'):
                dispose(result.get('session'))
                mark('native_acquire_discard', request=id(self))
        except BaseException as exc:
            self.error = exc
        finally:
            mark('native_acquire_end', request=id(self), seconds=time.monotonic()-start,
                 error=str(self.error) if self.error else None)
            self.done.set()

    def cancel(self):
        with self.lock:
            self.cancelled = True

    def take(self):
        if not self.done.is_set():
            return None
        with self.lock:
            if self.cancelled:
                return None
            result, self.result = self.result, None
            return result

    def retired(self):
        return self.done.is_set() and not self.thread.is_alive()


def development_python(source):
    root = Path(source).resolve().parent.parent
    if sys.platform.startswith('linux'):
        from . import linux_backend
        return str(root / '.venv' / linux_backend.current().lower() / 'bin' / 'python')
    return str(root / 'sim_spike' / 'newton_env' / 'Scripts' / 'python.exe')


def warm_args(snapshot):
    """Resolve only immutable strings/flags captured by the Blender thread."""
    import importlib.util
    bundled=[]
    for name in snapshot['modules']:
        spec=importlib.util.find_spec(name)
        if spec is None or not spec.origin:
            bundled=None
            break
        folder=os.path.dirname(os.path.dirname(spec.origin))
        if folder not in bundled:bundled.append(folder)
    python = next((p for p in snapshot['pythons'] if p and os.path.exists(p)), None)
    if python is None:
        fallback = development_python(snapshot['source'])
        if os.path.exists(fallback):
            python = fallback
        elif bundled is not None and os.path.exists(snapshot['executable']):
            python = snapshot['executable']
    if python is None:
        return None
    job = None
    for candidate, source in snapshot['jobs']:
        if (Path(candidate, RN.INDEX).is_file() and
                (source == 'cache' or Path(candidate, RN.JOB).is_file())):
            job = candidate
            break
    previous, solver_env = {}, {}
    for _ in range(50):
        if not job:
            break
        try:
            info = json.loads(Path(job, RN.JOB).read_text(encoding='utf8'))
            if not isinstance(info, dict):
                break
            if str(info.get('kind', '')).startswith('pattern edit carried'):
                root = info.get('root')
                job = root if root and Path(root).is_dir() else info.get('from')
                continue
            cfg = Path(job, 's1', 'config.json')
            if cfg.exists():
                previous = json.loads(cfg.read_text(encoding='utf8'))
                solver_env = info.get('solver_env', {})
            break
        except (OSError, ValueError, TypeError):
            break
    cfg = preload_config.materialize(preload_config.choose(
        previous, snapshot['physical'], snapshot['native']))
    env = dict(snapshot['environment'], PYTHONIOENCODING='utf-8')
    env.pop('NEWTON_VBD_COMPRESSION_SCALE', None)
    env.update(solver_env)
    temp = job_workspace.work_root(snapshot['work_dir'], snapshot['temp']) / 'tmp'
    temp.mkdir(parents=True, exist_ok=True)
    env.update(TEMP=str(temp), TMP=str(temp), TMPDIR=str(temp), AC9_DRESS='1')
    if snapshot['resident']:
        env['AC9_RESIDENT'] = '1'
    else:
        env.pop('AC9_RESIDENT', None)
    if os.path.normcase(python) == os.path.normcase(snapshot['executable']):
        if bundled is None:return None
        env['PYTHONPATH'] = os.pathsep.join(bundled +
                                          [p for p in [env.get('PYTHONPATH')] if p])
    from .. import distribution
    env = distribution.apply_runtime_environment(python, env, snapshot['runtime'])
    return python, env, cfg


def acquire(args, existing, gpu_free, minimum):
    from ..solver.runtime_guard import before_launch
    if args is None:
        return dict(session=None, owned=False, state='waiting')
    try:before_launch(args[1])
    except RuntimeError as exc:raise GuardDenied(str(exc)) from exc
    if existing is not None:
        if not existing.compatible(*args):
            return dict(session=None, owned=False, state='incompatible')
        session, owned = existing, False
    else:
        free = gpu_free()
        if free is not None and free < minimum:
            return dict(session=None, owned=False, state='gpu_wait')
        try:session, owned = live_session.Session(*args), True
        except RuntimeError as exc:raise GuardDenied(str(exc)) from exc
    try:
        row = session.status() or {}
        state = 'failed' if row.get('phase') == 'poisoned' else (
            'ready' if row.get('phase') in ('idle', 'running') else 'loading')
        return dict(session=session, owned=owned, state=state, args=args,
                    phase=row.get('phase'),allow_prepared=(row.get('phase')=='idle' and
                    (gpu_free() is None or gpu_free()>=2*minimum)))
    except BaseException:
        if owned:
            dispose(session)
        raise
