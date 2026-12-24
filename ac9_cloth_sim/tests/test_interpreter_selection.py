"""Interpreter selection must not probe remote files for an owned live worker."""
import ast,os,sys,unittest,types
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

# Also support standalone discovery from inside the add-on folder.
_pkg=types.ModuleType('ac9_cloth_sim');_pkg.__path__=[str(Path(__file__).resolve().parents[1])]
sys.modules.setdefault('ac9_cloth_sim',_pkg)
from ac9_cloth_sim.core import session_acquire

class Selection(unittest.TestCase):
    def setUp(self):
        source=Path(__file__).resolve().parents[1]/'dress.py'
        tree=ast.parse(source.read_text(encoding='utf8'))
        function=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='newton_python')
        self.path=os.path.abspath('owned-python.exe')
        self.prefs=NS(newton_python=self.path)
        self.session=NS(python=self.path,poisoned=False,process=NS(poll=lambda:None))
        # The distribution module registers Blender operators at import time.
        package = types.ModuleType('_selection_test')
        package.distribution = NS(worker_blocked=lambda:False)
        self.enterContext(patch.dict(sys.modules, {package.__name__:package}))
        self.g=dict(__package__=package.__name__,_session_acquire=session_acquire, os=os,sys=sys,__file__=str(source),addon_prefs=lambda c:self.prefs,
                    bpy=NS(path=NS(abspath=os.path.abspath)),solver_path=lambda:None,_LIVE_SESSION=self.session)
        exec(compile(ast.Module(body=[function],type_ignores=[]),str(source),'exec'),self.g)
        self.fn=self.g['newton_python']

    def test_development_interpreter_for_cold_and_warm_launch(self):
        self.prefs.newton_python=''
        source=self.g['__file__']
        root=Path(source).resolve().parent.parent
        with patch.object(os.path,'exists',return_value=True):
            for platform, backend, relative in [('linux','CUDA','.venv/cuda/bin/python'),('linux','HIP','.venv/hip/bin/python'),
                                                ('win32','CUDA','sim_spike/newton_env/Scripts/python.exe')]:
                with self.subTest(platform=platform, backend=backend), patch.object(sys,'platform',platform), \
                        patch.dict(os.environ, AC9_CLOTH_SIM_PYTHON='', AC9_LINUX_BACKEND=backend):
                    self.assertEqual(self.fn(None),str(root/relative))
                    self.assertEqual(session_acquire.development_python(source),str(root/relative))

    def test_live_exact_interpreter_does_not_probe_filesystem(self):
        with patch.object(os.path,'exists',side_effect=AssertionError('remote stat')),patch.object(os.path,'realpath',side_effect=AssertionError('junction lookup')):
            self.assertEqual(self.fn(None),self.path)

    def test_new_preference_is_not_replaced_by_old_worker(self):
        self.prefs.newton_python=os.path.abspath('new-python.exe')
        with patch.object(os.path,'exists',return_value=True) as check:
            self.assertEqual(self.fn(None),self.prefs.newton_python)
        check.assert_called_once_with(self.prefs.newton_python)

    def test_dead_or_poisoned_worker_does_not_bypass_selection(self):
        for poisoned,exitcode in ((True,None),(False,0)):
            self.session.poisoned=poisoned;self.session.process.poll=lambda:exitcode
            with patch.object(os.path,'exists',return_value=True) as check:
                self.assertEqual(self.fn(None),self.path)
            check.assert_called_once_with(self.path)

    def test_explicit_existing_path_does_not_resolve_development_junction(self):
        self.g['_LIVE_SESSION']=None
        with patch.object(os.path,'exists',return_value=True),patch.object(os.path,'realpath',side_effect=AssertionError('fallback')):
            self.assertEqual(self.fn(None),self.path)

if __name__=='__main__':unittest.main()
