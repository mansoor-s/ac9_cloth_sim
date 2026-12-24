# SPDX-License-Identifier: GPL-3.0-or-later
"""Independent expectations for persisted messages and actual UI text boundaries."""
import ast
import contextlib
import inspect
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch


def install(g):
    bpy, I, JA = g['bpy'], g['I'], g['JA']
    from ac9_cloth_sim import messages as M, i18n_audit as AUD, toolbar as TB, dress as D
    from ac9_cloth_sim import button_ui as B, measure_tool as MT, notice, distribution, place_check
    from ac9_cloth_sim.core import presets, fast_live

    def original(fn):
        for _ in range(16):
            inner = getattr(fn, '__wrapped__', None)
            if inner is None:
                inner = inspect.getclosurevars(fn).nonlocals.get('fn')
            if inner is None:
                return fn
            fn = inner
        raise AssertionError('Unexpected operator wrapper depth')

    def count(test, n, scope):
        g['CHECK_COUNTS'][test._testMethodName] = {'count': n, 'scope': scope}

    def shown(log):
        return [g['_iface'](text, ctx) if translate else text for _kind, text, ctx, _src, translate in log]

    class Routes(unittest.TestCase):
        def test_dynamic_tooltip_exits(self):
            from ac9_cloth_sim.tests.dynamic_tooltip_cases import cases
            samples = list(cases(bpy, g['ROOT']))
            self.assertEqual(len({cls for cls, _data, _props in samples}), 13)
            view = bpy.context.preferences.view
            before = (view.language, view.use_translate_interface, view.use_translate_tooltips)
            misses = set(I.MISSES)
            total = 0
            try:
                view.language = 'en_US'
                view.use_translate_tooltips = False
                sources = [cls.description(bpy.context, props) for cls, _data, props in samples]
                for language in ('en_US', 'ja_JP'):
                    view.language = language
                    for interface in (False, True):
                        view.use_translate_interface = interface
                        for tooltips in (False, True):
                            view.use_translate_tooltips = tooltips
                            for (cls, data, props), source in zip(samples, sources):
                                text = cls.description(bpy.context, props)
                                if language == 'ja_JP' and tooltips and source:
                                    self.assertFalse(g['english_left'](text), (cls.__name__, data, text))
                                else:
                                    self.assertEqual(text, source, (cls.__name__, data))
                                total += 1
                view.language, view.use_translate_tooltips = 'ja_JP', True
                self.assertIn('配置から', D.AC9_OT_SimDress.description(bpy.context, NS(mode='LIVE')))
                self.assertIn('縫い合わせて', D.AC9_OT_SimDress.description(bpy.context, NS(mode='START')))
            finally:
                view.language, view.use_translate_interface, view.use_translate_tooltips = before
                I.MISSES.clear()
                I.MISSES.update(misses)
            count(self, total, '実登録13description・72入力の全列挙/真偽×日英×iface/tip独立4設定')

        def test_glossary_bindings(self):
            from ac9_cloth_sim.tests.glossary_bindings import violations
            checked, errors = violations({**JA.JA, **JA.JA_CTX})
            self.assertGreaterEqual(checked, 49)
            self.assertEqual(errors, [])
            count(self, checked, '形の確定用語/戻すボタン名を辞書の各説明文まで照合')

        def test_message_consumers(self):
            from ac9_cloth_sim.tests.message_usage import scan
            producers, errors = scan(g['ROOT'])
            self.assertEqual(errors, [])
            count(self, len(producers), 'Message生成元/返り値を推論し、文字列演算/比較/暗黙整形/非表示消費を拒否')

        def test_stop_sentence_and_expired_saved_source(self):
            import copy
            view = bpy.context.preferences.view
            settings = (view.language, view.use_translate_interface, view.use_translate_reports)
            p = bpy.context.scene.ac9_cloth_sim
            saved = M.capture_status(p)
            try:
                for language, expected in (('en_US', 'stopped at stage 1 frame 12 (shape kept)'),
                                           ('ja_JP', '段 1 フレーム 12 で停止（形は保持）')):
                    view.language, view.use_translate_interface = language, True
                    M.set_status(p, D.stopped_status((1, 12), shape_kept=True))
                    self.assertEqual(M.status(p), expected)
                # Execute the real poll's failure tail; no solver or geometry.
                tree = ast.parse((g['ROOT'] / 'dress.py').read_text('utf-8'))
                branch = next(n for n in ast.walk(tree) if isinstance(n, ast.If)
                              and isinstance(n.test, ast.Name) and n.test.id == 'err'
                              and any(isinstance(a, ast.Name) and a.id == 'by_user' for a in ast.walk(n)))
                stub = ast.parse('def check(self,context,err,stop):\n props=context.scene.ac9_cloth_sim\n pass').body[0]
                stub.body[-1] = copy.deepcopy(branch)
                env = dict(D.__dict__)
                exec(compile(ast.fix_missing_locations(ast.Module(body=[stub], type_ignores=[])), 'actual_poll_error_tail', 'exec'), env)
                for stop, kinds in (((1, 12), {'INFO'}), (None, {'ERROR'})):
                    reports, called = [], []
                    op = NS(stopped_by_user=True, mode='START', _dropped=3, ob=None,
                            _finish=lambda context, err, **kw: called.append(kw),
                            report=lambda level, text: reports.append((level, M.render(text, report=True))),
                            _standby_next=lambda: None,
                            _end=lambda context, result: result)
                    env['check'](op, bpy.context, M.message('stage {0}: {1}', 1, 'stopped at frame 12'), stop)
                    self.assertEqual(reports[0][0], kinds)
                    self.assertEqual(called, [{'stop': stop}])
                    if stop:
                        self.assertEqual(M.status(p), '段 1 フレーム 12 で停止（形は保持）')
                # A retired English source keeps its last Japanese snapshot.
                for handoff in (False,True):
                    reports=[]
                    def no_frame(*args,**kw):
                        raise D.NoFrame('No frame',undone=True)
                    op=NS(stopped_by_user=True,_esc=True,_handoff_failed=handoff,
                          _finish=no_frame,_standby_next=lambda:None,
                          report=lambda kinds,value:reports.append((kinds,M.render(value,report=True))))
                    reason=M.message('Newton preload ended during startup; try Sim again') if handoff else M.raw('stopped')
                    env['check'](op,bpy.context,reason,None if handoff else (1,0))
                    self.assertEqual(reports[-1][0],{'ERROR'} if handoff else {'INFO'})
                    if handoff:self.assertIn('Newton',M.status(p))
                # A retired English source keeps its last Japanese snapshot.
                with patch.object(I, 'tx', return_value='旧版の状態 RawName'):
                    M.set_status(p, M.message('retired source {0}', 'RawName'))
                self.assertEqual(M.status(p), '旧版の状態 RawName')
                for iface in (False,True):
                    for reports in (False,True):
                        view.use_translate_interface,view.use_translate_reports=iface,reports
                        value=M.current_message(p)
                        self.assertTrue(value)
                        self.assertEqual(M.render(value),'旧版の状態 RawName' if iface else 'retired source RawName')
                        self.assertEqual(M.render(value,report=True),'旧版の状態 RawName' if reports else 'retired source RawName')
                view.use_translate_interface=True
                for _ in range(30):
                    M.append_status(p,M.raw('; tail'))
                self.assertIsNotNone(M._record(p))
                self.assertEqual(M.status(p),'旧版の状態 RawName'+'; tail'*30)
                view.use_translate_interface=False
                self.assertEqual(M.status(p),'retired source RawName'+'; tail'*30)
            finally:
                view.language, view.use_translate_interface, view.use_translate_reports = settings
                M.restore_status(p, saved)
            count(self, 7, '停止文の独立全文・実pollのデータ分岐・旧ソース失効時snapshot/翻訳OFF')

        def test_product_report_literals_at_both_exits(self):
            from ac9_cloth_sim.tests.product_reports import check_sources,simple_product_keys
            keys=set(I.JA)|set(I.JA_CTX)
            self.assertEqual(check_sources(g['ROOT'],keys),[])
            products=simple_product_keys(g['ROOT'])
            self.assertIn('Ctrl+drag: no cloth under the mouse',products)
            self.assertIn('Click a piece of the pattern or the garment',products)
            view=bpy.context.preferences.view
            settings=(view.language,view.use_translate_interface,view.use_translate_reports)
            previous=list(notice.RING)
            tested=0
            try:
                for language in ('en_US','ja_JP'):
                    for iface in (False,True):
                        for reports in (False,True):
                            view.language=language
                            view.use_translate_interface,view.use_translate_reports=iface,reports
                            for key in products:
                                native,cursor=[],[]
                                op=NS(bl_idname='product_report_boundary')
                                def run(self,context):
                                    notice._report(self,{'WARNING'},M.message(key),lambda kinds,text:native.append(text))
                                    return {'CANCELLED'}
                                with patch.object(notice,'_at_cursor',side_effect=lambda context,text:cursor.append(text) or True):
                                    notice._run(run,op,bpy.context,None)
                                ja=I.JA_CTX.get(key,I.JA.get(key,key))
                                expected=ja if language=='ja_JP' and iface else key
                                self.assertEqual(notice.RING[-1]['text'],expected,key)
                                # Cursor notes show one trimmed line; the full report keeps its formatting.
                                self.assertEqual(cursor,[expected.strip().splitlines()[0].strip()],key)
                                self.assertEqual(native,[ja if language=='ja_JP' and reports else key],key)
                                tested+=1
                # The actual same boundary must not infer that a user name is a key.
                view.language='ja_JP'
                view.use_translate_interface=view.use_translate_reports=True
                rows=[]
                notice._report(NS(bl_idname='raw_user_name'),{'INFO'},M.product_text('Setup'),lambda kinds,text:rows.append(text))
                self.assertEqual(rows,['Setup'])
                self.assertEqual(notice.RING[-1]['text'],'Setup')
            finally:
                view.language,view.use_translate_interface,view.use_translate_reports=settings
                notice.RING.clear();notice.RING.extend(previous)
            count(self,tested,'固定製品原文の全候補×日英×iface/report4設定、実notice記録/カーソル/ネイティブ引数と利用者データ')

        def test_explicit_runtime_and_outside_refusals_keep_their_reason(self):
            from ac9_cloth_sim import distribution as DIST
            view=bpy.context.preferences.view
            settings=(view.language,view.use_translate_interface,view.use_translate_reports)
            try:
                view.language='ja_JP'
                for iface in (False,True):
                    for reports in (False,True):
                        view.use_translate_interface,view.use_translate_reports=iface,reports
                        rows=[]
                        op=NS(report=lambda kinds,value:rows.append(M.render(value,report=True)))
                        key='Split installation requires an extension repository'
                        DIST._report_failure(op,M.error(RuntimeError,key))
                        self.assertEqual(rows,[I.JA[key] if reports else key])
                        rows.clear()
                        DIST._report_failure(op,ValueError('unknown private diagnostic'))
                        generic='Runtime operation could not start; check add-on preferences'
                        self.assertEqual(rows,[I.JA[generic] if reports else generic])
            finally:
                view.language,view.use_translate_interface,view.use_translate_reports=settings
            count(self,8,'具体的なruntime拒否4設定・未知診断の汎用化維持')

        def test_message_save_reload(self):
            language = bpy.context.preferences.view.language
            created = []
            n = 0
            try:
                with tempfile.TemporaryDirectory(prefix='ac9_message_') as folder:
                    import subprocess
                    script = Path(__file__).with_name('i18n_roundtrip.py')
                    blend = Path(folder) / 'saved.blend'
                    output = Path(folder) / 'result.json'
                    for mode in ('write', 'read'):
                        command = [bpy.app.binary_path, '-b', '--factory-startup']
                        if mode == 'read':command += [str(blend)]
                        command += ['--python-exit-code', '1', '--python', str(script), '--', mode,
                                    str(g['ROOT'].parent), str(blend), str(output)]
                        with (Path(folder) / (mode + '.log')).open('w', encoding='utf-8') as stream:
                            result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT, timeout=90)
                        self.assertEqual(result.returncode, 0, (Path(folder) / (mode + '.log')).read_text('utf-8'))
                        self.assertTrue(json.loads(output.read_text('utf-8'))['ok'])
                    n = len(json.loads(output.read_text('utf-8'))['checked'])
                    full = M.concat(M.message('Pair: {0}', 'Pattern & 3D'), '; ',
                                    M.message('frames deleted ({0} files), the shape shown kept', 3))
                    for lang in ('en_US', 'ja_JP'):
                        bpy.context.preferences.view.language = lang
                        base = bpy.data.scenes.new('I18N_base')
                        created.append(base)
                        M.set_status(base.ac9_cloth_sim, full, brief=M.message('Done: {0:.0f} s, {1} frames', 2.5, 3))
                        saved = M.capture_status(base.ac9_cloth_sim)
                        other = bpy.data.scenes.new('I18N_other')
                        created.append(other)
                        M.set_status(other.ac9_cloth_sim, full)
                        self.assertIsNone(M.status(other.ac9_cloth_sim, brief=True))
                        M.restore_status(other.ac9_cloth_sim, saved)
                        self.assertEqual(M.capture_status(other.ac9_cloth_sim), saved)
                        for invalid in ('null', '[]', '{', '{"version":99}', '{"version":1,"full":null}'):
                            other.ac9_cloth_sim.dress_status_record = invalid
                            self.assertIsInstance(M.status(other.ac9_cloth_sim), str)
                        M.set_status(other.ac9_cloth_sim, M.message('Pair: {0}', 'Taper'))
                        other.ac9_cloth_sim.dress_status = 'external UnknownName'
                        self.assertEqual(M.status(other.ac9_cloth_sim), 'external UnknownName')
                        other.ac9_cloth_sim.dress_status_record = ''
                        other.ac9_cloth_sim.dress_status = 'frames deleted (3 files), the shape shown kept'
                        bpy.context.preferences.view.language = 'ja_JP'
                        self.assertEqual(M.status(other.ac9_cloth_sim), 'フレームを削除しました（3 ファイル）。表示中の形は残っています')
            finally:
                bpy.context.preferences.view.language = language
                for scene in created:
                    bpy.data.scenes.remove(scene)
            count(self, n, '日英2方向のScene保存/再読込・本文/短縮・数値/ユーザー名・破損/旧形式・Scene分離・Undo用全記録復元')

        def test_tool_registry_and_settings(self):
            from bl_ui.space_toolsystem_common import description_from_id
            expected = [c for c, _group in TB._pattern_tools() + TB._always_tools()]
            collected = [c for c in g['_classes']() if issubclass(c, bpy.types.WorkSpaceTool)]
            self.assertEqual(set(expected), set(collected))
            original_tools = list(TB._registered)
            tb_log = []
            try:
                TB._unregister_tools()
                TB._register_tools(True, True)
                self.assertEqual(set(TB._registered), set(expected))
                for cls in expected:
                    tip = description_from_id(bpy.context, 'VIEW_3D', cls.bl_idname)
                    self.assertEqual(tip, JA.JA.get(cls.bl_description, JA.JA_CTX.get(cls.bl_description)))
                    for method in ('THREE_POINTS', 'ONE_POINT'):
                        bpy.context.window_manager.ac9_tape_method = method
                        log = []
                        cls.draw_settings(g['Ctx'](bpy.context, 'VIEW_3D'), g['Rec'](log), None)
                        tb_log.extend(log)
                missing = [s for s in shown(tb_log) if g['english_left'](s)]
                self.assertEqual(missing, [])
            finally:
                TB._unregister_tools()
                TB._register_tools(any(c in original_tools for c, _ in TB._pattern_tools()),
                                   any(c.bl_idname == 'ac9_cloth_sim.add_button_tool' for c in original_tools))
            count(self, len(expected), '登録元と全ツール集合一致・実標準tooltip・ツール設定2条件（通常/試験中を含む）')

        def test_message_boundaries_regression(self):
            p = bpy.context.scene.ac9_cloth_sim
            before = M.capture_status(p)
            language = bpy.context.preferences.view.language
            try:
                msg = M.message('stage {0}: {1}', 1, 'external failure')
                # The actual _finish serialization statement must keep job.json writable.
                source = (g['ROOT'] / 'dress.py').read_text('utf-8')
                tree = ast.parse(source)
                assignment = next(n for n in ast.walk(tree) if isinstance(n, ast.Assign)
                                  and any(isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name)
                                          and t.value.id == 'res' and isinstance(t.slice, ast.Constant)
                                          and t.slice.value == 'error' for t in n.targets))
                env = {'res': {}, 'err': msg, 'MSG': M}
                exec(compile(ast.Module(body=[assignment], type_ignores=[]), 'job_error_boundary', 'exec'), env)
                self.assertEqual(json.loads(json.dumps(env['res']))['error'], '段 1: external failure')
                # Execute the real finish path with valid synthetic frame arrays. Only
                # geometry adoption is mocked; job.json/PC2/log writes and cleanup order run.
                import contextlib
                import time
                import numpy as np
                from ac9_cloth_sim import control_basis as CB
                with tempfile.TemporaryDirectory(prefix='ac9_i18n_finish_') as folder:
                    stage = Path(folder) / 's1'
                    stage.mkdir()
                    np.save(stage / 'frames.npy', np.zeros((3, 1, 3), dtype=np.float32))
                    (stage / 'config.json').write_text('{"watch":false}', 'utf-8')
                    class Operation:
                        _running_button = None
                    op = Operation()
                    op.info = {'dir': folder, 'stages': ['one']}
                    op.stage_dirs, op.mode, op.button = [str(stage)], 'LIVE', 'LIVE'
                    op.ob = NS(data=NS(vertices=[0]), modifiers=[], mode='OBJECT')
                    op.t_start, op.solver_s, op.failed, op.stopped_by_user = time.time(), [0.01], True, True
                    op._log_stages = lambda *args: None
                    reports=[]
                    op.report = lambda kinds,value: reports.append((kinds,M.render(value,report=True)))
                    with contextlib.ExitStack() as stack:
                        for obj, name in ((D, 'set_positions'), (D, 'attach_cache'), (D, 'drop_later_done'),
                                          (D.JA, 'accept_result'), (CB, 'adopt'), (D.BR, 'remember_run'),
                                          (D, 'refresh_thickness'), (D.BV, 'sync'), (D.ZV, 'sync'), (D, '_trace')):
                            stack.enter_context(patch.object(obj, name))
                        stack.enter_context(patch.object(D, 'mark_anomaly', return_value=None))
                        clean = stack.enter_context(patch.object(D.BR, 'auto_clean'))
                        drop = stack.enter_context(patch.object(D, 'drop_frames', return_value=3))
                        err = M.message('stage {0}: {1}', 1, 'stopped at frame 2')
                        D.AC9_OT_SimDress._finish(op, bpy.context, err, stop=(1, 2))
                        self.assertEqual(json.loads((Path(folder) / 'job.json').read_text('utf-8'))['error'],
                                         '段 1: stopped at frame 2')
                        clean.assert_called_once()
                        drop.assert_called_once()
                        self.assertEqual(reports,[]) # Normal stop has only the poll's final INFO.
                        clean.reset_mock();drop.reset_mock()
                        frames=np.zeros((3,1,3),dtype=np.float32)
                        frames[-1,0,0]=float('nan')
                        np.save(stage/'frames.npy',frames)
                        D.AC9_OT_SimDress._finish(op,bpy.context,err,stop=(1,2))
                        self.assertTrue(op._finish_failed)
                        self.assertIn('Invalid simulation frame',op._finish_reason.node['key'])
                        drop.assert_not_called()
                        clean.assert_called_once()
                        self.assertEqual(json.loads((Path(folder)/'job.json').read_text('utf-8'))['frames_cached'],2)
                # The actual mirror-report expression accepts commit diagnostics as Message values.
                tree = ast.parse((g['ROOT'] / 'placement.py').read_text('utf-8'))
                fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)
                          and any(isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)
                                  and c.func.attr == 'commit' for c in ast.walk(n))
                          and any(isinstance(c, ast.Name) and c.id == 'turned' for c in ast.walk(n)))
                report = next(n for n in ast.walk(fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                              and n.func.attr == 'report' and any(isinstance(v, ast.Name) and v.id == 'note' for v in ast.walk(n)))
                expression = compile(ast.Expression(report.args[1]), 'mirror_report_boundary', 'eval')
                self.assertIsInstance(eval(expression, {'MSG': M, 'rpt': I.rpt, 'msg': 'mirrored', 'r': [],
                                                       'note': M.message('Pair: {0}', 'RawName')}), M.Message)
                # External exceptions are raw even if they equal a valid product key.
                reports = []
                notice._report(NS(bl_idname='i18n_probe'), {'ERROR'}, M.exception_message(ValueError('Setup')),
                               lambda k, s: reports.append(s))
                self.assertEqual(reports, ['Setup'])
                self.assertEqual(notice.RING[-1]['text'], 'Setup')
                self.assertEqual(M.render(D.refusal(M.error(ValueError, 'The shown garment could not be read as a result'))),
                                 '表示中の服を結果として読めませんでした')
                # Corrupt schemas and argument types preserve the snapshot instead of breaking a draw.
                M.set_status(p, M.message('Pair: {0}', 'RawName'))
                record = json.loads(p.dress_status_record)
                record.pop('brief')
                p.dress_status_record = json.dumps(record)
                self.assertEqual(M.status(p), p.dress_status)
                M.set_status(p, M.message('Pair: {0}', 'RawName'))
                record = json.loads(p.dress_status_record)
                record['full'] = {'key': '{0:d}', 'args': [{'value': 'not-a-number'}]}
                p.dress_status_record = json.dumps(record)
                self.assertEqual(M.status(p), p.dress_status)
                # A deferred undo must never affect a scene selected after the original request.
                callbacks = []
                window = bpy.context.window
                origin = window.scene
                other = bpy.data.scenes.new('I18N_undo_other')
                try:
                    M.set_status(other.ac9_cloth_sim, M.raw('sentinel'))
                    with patch.object(bpy.app.timers, 'register', side_effect=lambda fn, **kw: callbacks.append(fn)), \
                            patch.object(D.UG, 'undone_later'):
                        D.undo_to_before(M.capture_status(p))
                    window.scene = other
                    with patch.object(D.UG, 'push') as push:
                        callbacks[0]()
                        push.assert_not_called()
                    self.assertEqual(other.ac9_cloth_sim.dress_status, 'sentinel')
                finally:
                    window.scene = origin
                    bpy.data.scenes.remove(other)
            finally:
                bpy.context.preferences.view.language = language
                M.restore_status(p, before)
            count(self, 8, '実finishのjob.json/PC2/log/後処理・配置ミラー式・製品拒否/外部原文・破損schema/型・遅延UndoのScene切替')

        def test_actual_refusal_sources(self):
            from ac9_cloth_sim import draft_tool as DT, shape_sync as SS, garment_view as GV
            from ac9_cloth_sim import mesh_correspondence as MC, display_state as DS, placement as PL
            p = bpy.context.scene.ac9_cloth_sim
            old = M.capture_status(p)
            view = bpy.context.preferences.view
            settings = (view.language, view.use_translate_interface, view.use_translate_reports)
            pending = p.sync_pending
            try:
                view.language = 'en_US'
                with patch.object(D.store, 'get', return_value=({}, {})), \
                        patch.object(DS, 'snapshot', return_value={'a': {'source': 'result', 'solid': True}}), \
                        patch.object(D, 'repair_job_reference'), patch.object(GV, 'ensure_fits', return_value=''), \
                        patch.object(D, 'job_of', return_value=None), patch.object(MC, 'material_index', return_value=None):
                    with self.assertRaises(ValueError) as caught:
                        D.job_or_from_mesh(bpy.context, {})
                self.assertIsInstance(caught.exception.product_message, M.Message)
                view.language = 'ja_JP'
                view.use_translate_interface = True
                self.assertNotIn('The shown garment', M.render(D.refusal(caught.exception)))
                view.language = 'en_US'
                key = '{0}: material coordinates or triangles are invalid; previous shape kept'
                exc = M.error(SS.SyncError, key, 'FrenchWeave')
                p.sync_pending = True
                with patch.object(DT.store, 'get', return_value=({'placement': {}}, {})), \
                        patch.object(D, 'preparation', return_value=contextlib.nullcontext(None)), \
                        patch.object(SS, 'refresh', side_effect=exc):
                    DT.sync_3d(bpy.context)
                view.language = 'ja_JP'
                self.assertIn('FrenchWeave', M.status(p))
                self.assertNotIn('material coordinates', M.status(p))
                view.use_translate_interface = False
                view.use_translate_reports = True
                key = '{0}: its pair changed after Part to Seam; undo the pair change or place it again'
                exc = M.error(ValueError, key, 'FrenchWeave')
                reports = []
                def report(kind, msg):
                    notice._report(NS(), kind, msg, lambda kinds, text: reports.append(text))
                spec = {'pieces': [{'name': 'FrenchWeave'}], 'placement': {'FrenchWeave': {}}}
                with patch.object(D.store, 'get', return_value=(spec, {})), \
                        patch.object(PL, 'sync', return_value=spec), patch.object(D.PLV, 'leave_edit'), \
                        patch.object(D, 'garment', return_value=None), patch.object(PL, 'with_pairs', return_value={'FrenchWeave'}), \
                        patch.object(D.PLV, 'restore_local_inputs', return_value=set()), patch.object(D.PLV, 'drop_sim_shapes'), \
                        patch.object(D.PLV, 'restore_before_seam', side_effect=exc):
                    self.assertEqual(D._reset_shapes(bpy.context, ['FrenchWeave'], False, report, [], None), {'CANCELLED'})
                self.assertEqual(reports, [M.render(exc.product_message, report=True)])
                self.assertNotIn('its pair changed', reports[0])
                self.assertIn('its pair changed', notice.RING[-1]['text'])
                # A nested refusal remains a product recipe too, including its exception argument.
                refused = M.error(ValueError, DT.pending_refused(exc))
                self.assertIsInstance(refused.product_message, M.Message)
                self.assertNotIn('its pair changed', M.render(M.exception_message(refused), report=True))
            finally:
                view.language, view.use_translate_interface, view.use_translate_reports = settings
                p.sync_pending = pending
                M.restore_status(p, old)
            count(self, 4, '実job_or_from_mesh発生元・sync_3dのen保存→ja・実resetコールバックの独立翻訳・入れ子拒否')

        def test_report_sources_preserve_identity(self):
            from ac9_cloth_sim.tests import i18n_source
            bad = []
            for path in g['ROOT'].glob('*.py'):
                if path.name in ('i18n.py', 'i18n_ja.py', 'messages.py'):
                    continue
                tree = ast.parse(path.read_text('utf-8'))
                bad.extend(f'{path.name}:{call.lineno}' for call in i18n_source.early_translations(tree))
                bad.extend(f'{path.name}:{call.lineno}' for call in i18n_source.lost_report_identity(tree))
                # UI-process modules already use the common message boundary.
                # A known product source must not escape as a plain exception.
                if 'messages as MSG' in path.read_text('utf-8'):
                    for node in ast.walk(tree):
                        if (isinstance(node, ast.Raise) and isinstance(node.exc, ast.Call)
                                and isinstance(node.exc.func, ast.Name)
                                and node.exc.func.id in ('ValueError', 'RuntimeError') and node.exc.args):
                            arg = node.exc.args[0]
                            if isinstance(arg, ast.Constant) and isinstance(arg.value, str) and arg.value in JA.JA:
                                bad.append(f'{path.name}:{node.lineno}: naked product error')
            self.assertEqual(bad, [])
            count(self, len(list(g['ROOT'].glob('*.py'))), 'reportとreportコールバックへ届く局所の製品文が早期翻訳されない')

        def test_modal_text_boundaries(self):
            outputs = []
            ctx = NS(scene=bpy.context.scene, area=NS(header_text_set=outputs.append),
                     workspace=NS(status_text_set=outputs.append),
                     window_manager=NS(modal_handler_add=lambda op: None))
            # Measure Pattern's next click is said at the view's upper left (say.next_step), translated there
            import importlib
            say = importlib.import_module(MT.__name__.rsplit('.', 1)[0] + '.say')
            with patch.object(say, 'next_step', lambda c, o, lines, **k: outputs.append(say._text(lines[0]))):
                original(MT.AC9_OT_MeasurePattern.invoke)(NS(), ctx, None)
            B._Click.invoke(NS(hint=B.AC9_OT_SimButtonAdd.hint), ctx, None)
            with patch.object(B.store, 'get', return_value=({'buttons': [{'id': 'B1'}]}, {})), \
                    patch.object(B, 'active_id', return_value='B1'):
                for which in ('BUTTON', 'HOLE'):
                    original(B.AC9_OT_SimButtonMove.invoke)(NS(which=which), ctx, None)
            expected = [
                '型紙を測る: 外周上の点をクリックし、次にもう1点をクリック。Esc: 終了',
                'ボタンを追加: 着装した服か型紙のピースをクリック   右クリック / Esc: 終了',
                'ボタン B1 を移動: 移動先をクリック   右クリック / Esc: 終了',
                'B1 の穴: 穴を付ける所をクリック   右クリック / Esc: 終了']
            self.assertEqual(outputs, expected)
            count(self, len(outputs), '採寸ヘッダー・ボタン追加/移動/穴の実invokeからAPIへの文字')

        def test_refusal_boundaries(self):
            p = bpy.context.preferences.view
            saved = (p.use_translate_interface, p.use_translate_reports)
            key = 'Set the Newton Python in the add-on preferences'
            expected_ja = 'アドオンの設定で Newton の Python を指定してください'
            actual = []
            base_get = notice._BASE_GET
            class TEST_I18N_OT_Inner(bpy.types.Operator):
                bl_idname = 'test_i18n.inner_dynamic'
                bl_label = 'I18N inner'
                def execute(self, context):
                    def body(op, ctx):
                        notice._report(op, {'WARNING'}, M.message('Pair: {0}', 'FrenchWeave'),
                                       notice._BASE_GET(op, 'report'))
                        return {'CANCELLED'}
                    return notice._run(body, self, context, None)
            class TEST_I18N_OT_Outer(bpy.types.Operator):
                bl_idname = 'test_i18n.outer_dynamic'
                bl_label = 'I18N outer'
                def execute(self, context):
                    def body(op, ctx):
                        bpy.ops.test_i18n.inner_dynamic()
                        return {'CANCELLED'}
                    return notice._run(body, self, context, None)
            registered = []
            try:
                for cls in (TEST_I18N_OT_Inner, TEST_I18N_OT_Outer):
                    bpy.utils.register_class(cls)
                    registered.append(cls)
                for iface, report in ((True, True), (False, True), (True, False), (False, False)):
                    p.use_translate_interface, p.use_translate_reports = iface, report
                    native = []
                    notice._report(NS(bl_idname='i18n_probe'), {'WARNING'}, M.message(key), lambda k, s: native.append(s))
                    self.assertEqual(native, [expected_ja if report else key])
                    self.assertEqual(notice.RING[-1]['text'], expected_ja if iface else key)
                    native, cursor = [], []
                    def capture(op, name):
                        fn = base_get(op, name)
                        if name != 'report':
                            return fn
                        def report_to_blender(kinds, text):
                            native.append(text)
                            return fn(kinds, text)
                        return report_to_blender
                    with patch.object(notice, '_BASE_GET', side_effect=capture), \
                            patch.object(notice, '_at_cursor', side_effect=lambda ctx, text: cursor.append(text) or True):
                        bpy.ops.test_i18n.outer_dynamic()
                    self.assertEqual(native, ['ペア: FrenchWeave' if report else 'Pair: FrenchWeave'] * 2)
                    self.assertEqual(cursor, ['ペア: FrenchWeave' if iface else 'Pair: FrenchWeave'])
                    actual.append((iface, report))
                p.use_translate_interface = p.use_translate_reports = True
                from ac9_cloth_sim.solver.fast_live_contract import ContractError
                with self.assertRaises(ContractError) as caught:
                    fast_live.preflight({'pieces': []}, {'layer': True})
                product = M.exception_message(caught.exception)
                self.assertEqual(M.render(product), 'AC9 Fast Live: プリセットにレイヤーの順序（layer / layer_all）が指定されています。指定のないプリセットを使うか、AC9 Fast Live をオフにしてください')
                self.assertEqual(M.render(M.exception_message(ValueError('external Taper detail'))), 'external Taper detail')
            finally:
                p.use_translate_interface, p.use_translate_reports = saved
                for cls in reversed(registered):
                    bpy.utils.unregister_class(cls)
            count(self, len(actual) * 2 + 2, '翻訳設定4組の静的/名前入り動的文・実Operator内外の再通知とカーソル・実FastLive拒否・外部原文')

        def test_detector_counterexamples(self):
            for text in ('Taper', 'Pattern & 3D', 'Piece Fabric'):
                self.assertTrue(g['english_left'](text), text)
            text = 'Enter: finish   Shift 15°'
            log = []
            g['Rec'](log).label(text=text)
            self.assertEqual(shown(log), ['Enter: 終える   Shift 15°'])
            self.assertFalse(g['english_left'](shown(log)[0]))
            count(self, 4, '既知英語3反例と非ASCII文字を含む実lookup')

        def test_mutations_are_rejected(self):
            key = 'Draw a rectangular piece: drag from corner to corner, or click two corners. Shift: square, Alt: from the center. The size: right-click > Numeric Input...'
            self.assertTrue(g['english_left'](key))
            log = []
            g['Rec'](log).label(text='Taper', translate=False)
            self.assertTrue(g['english_left'](shown(log)[0]))
            count(self, 2, 'ツール説明/翻訳無効表示を英語へ戻すと実表示判定が拒否')

        def test_status_writes_use_boundary(self):
            bad = []
            for path in g['ROOT'].glob('*.py'):
                if path.name == 'messages.py':
                    continue
                for node in ast.walk(ast.parse(path.read_text('utf-8'))):
                    if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                        if any(isinstance(t, ast.Attribute) and t.attr in ('dress_status', 'dress_status_record', 'dress_status_brief', 'dress_status_brief_of') for t in targets):
                            bad.append(f'{path.name}:{node.lineno}')
            self.assertEqual(bad, [])
            count(self, len(list(g['ROOT'].glob('*.py'))), '全製品モジュールで状態の直接書込なし（共通境界のみ）')

        def test_evidence_freshness(self):
            with tempfile.TemporaryDirectory(prefix='ac9_i18n_audit_') as folder:
                root = Path(folder)
                (root / 'a.py').write_text('a=1', 'utf-8')
                checks = {name: {'ok': True, 'count': 1} for _label, tests in AUD.ROUTES.values() for name in tests}
                good = AUD.evidence(root, run_id='test-run', release=True, checks=checks, ok=True, tests_run=len(checks))
                good['counts'] = dict.fromkeys(('draw_errors', 'drawn_missing', 'tx_missing', 'registered', 'source_fstrings', 'source_missing', 'buttons'), 0)
                good['counts']['states'] = 14
                rec = root / 'record.json'
                # Keep generated evidence outside the fingerprint's source tree.
                with tempfile.TemporaryDirectory(prefix='ac9_i18n_records_') as records:
                    rec = Path(records) / 'record.json'
                    AUD.update_record(rec, good, root, rec)
                    failure = {**good, 'ok': False, 'checked_at_jst': 'later', 'checks': {}}
                    data = AUD.update_record(rec, failure, root, rec)
                    self.assertEqual(data['last_success']['checked_at_jst'], good['checked_at_jst'])
                    self.assertEqual(data['latest_attempt']['checked_at_jst'], 'later')
                    progress = {**good, 'release': False, 'checked_at_jst': 'development',
                                'counts': {'source_missing': 1}, 'ledger_rows': 1}
                    data = AUD.update_record(rec, progress, root, rec)
                    self.assertEqual(data['last_success']['checked_at_jst'], good['checked_at_jst'])
                    self.assertEqual(data['latest_attempt']['checked_at_jst'], 'development')
                    self.assertTrue(data['last_success']['release'])
                    self.assertIn('通常（進捗確認）', rec.with_suffix('.md').read_text('utf-8'))
                    partial = {**good, 'checked_at_jst': 'partial', 'checks': {}}
                    data = AUD.update_record(rec, partial, root, rec)
                    self.assertEqual(data['route_attempts']['saved_status']['checked_at_jst'], 'development')
                    self.assertIn('development', rec.with_suffix('.md').read_text('utf-8'))
                    # Earlier strict coverage remains historical success when a
                    # newer inventory adds a test. Only its current validity expires.
                    historic = {**good, 'checked_at_jst': 'historic-17',
                                'registry_sha256': 'previous-route-inventory',
                                'checks': dict(list(checks.items())[:-1]), 'tests_run': len(checks) - 1}
                    rec.write_text(json.dumps({'last_success': historic}), 'utf-8')
                    data = AUD.update_record(rec, failure, root, rec)
                    self.assertEqual(data['last_success']['checked_at_jst'], 'historic-17')
                    self.assertFalse(AUD.current(data['last_success'], root))
                    self.assertIn('再検査が必要', rec.with_suffix('.md').read_text('utf-8'))
                self.assertTrue(AUD.current(good, root))
                (root / 'added.py').write_text('a=2', 'utf-8')
                self.assertFalse(AUD.current(good, root))
                (root / 'added.py').unlink()
                (root / 'a.py').write_text('a=3', 'utf-8')
                self.assertFalse(AUD.current(good, root))
            count(self, 4, '未追跡追加/変更で失効・失敗で前回成功日時を更新しない・今回結果を別保持')

    Routes.__module__ = g['__name__']
    g['Routes'] = Routes
