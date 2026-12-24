# 画面の文の管理表（自動で作る）

`tests/test_i18n_coverage.py` を回すたびに作り直す表。アドオンが画面に出す文を、訳の有無にかかわらず全部 1 行ずつ持つ
（本人決定 2026-12-01）。未訳だけの一覧は `translation_ledger.md`。

- **印**: 未訳／新規／英語変更（前の英語あり）／訳変更／場所変更／引き継ぎ（表を作る前からある行、まだ誰も確かめていない）。
  印が付くと確認日は空になる。
- **検査の外**: 辞書に訳があり、コードにも英語が残っているのに、試験のどの見方（登録・ソースの表示用の書き方・見本の状態での描画・
  実行時に引いた文）にも出てこなかった行。画面のどこかには出るが、試験が通っていない所（描画の手書き部分・ポップオーバー・
  見本で通らない分岐など）。表には載せるが「画面に出ることを試験で確かめていない」の意味。
- **確認日・メモ**は人（担当の AI）が書く。行が変わらない限り、作り直しても残る。ほかの列は手で書かない。
- どのコミットで確かめたかは、この表の git の履歴で確認日を書き込んだコミットをたどる（そのコミットに、確かめた機能のコードも入っている）。
- **最後に変わった日**: 英語か日本語が最後に変わった日（英語変更は前の英語から続く行として数える）。
- **初めて出た版・最後に変わった版**: 保存名の表と同じ決まり（`tests/table_versions.py`）。新しい行・変わった行は「未公開」、公開の版が
  決まるときに公開の道具が版番号に書き換える。列を足したとき（2026-12-01）は、公開済み 0.5.0 のソースにその英語があれば「0.5.0 以前」、
  無ければ「未公開」、0.5.0 から訳が変わった行は最後に変わった版を「未公開」にした。**次の版で確かめる行＝最後に変わった版が「未公開」の行。**
- **機能**は文が書かれているファイル、**使う場所**はクラス・プロパティ・ファイル。
- 表の外（この表に載らない文）: 状態で変わるツールチップ（`description()` の戻り値）のうち見本の状態で通らない分岐、
  Blender 自身の文、実行ログ（`log()`）と問題の記録（`mark()`、英語のまま）、ソルバーの別プロセスの文。
- **押せない理由**（種類）: ボタンがグレーのとき、ツールチップの下に Blender が「無効: 〈理由〉」と足して出す文（`poll_message_set`）。
  「無効:」は Blender 自身の文で表の外。どのボタンが理由を出す／出さないかは末尾の「部品の一覧」の列「押せない理由」。

全 2608 行・訳あり 2607・未訳 1・印あり 2139（引き継ぎ 1910・新規 116・英語変更 10・訳変更 25・場所変更 143）・確認済み 562・検査の外 431・最後に変わった版が未公開 9

| 印 | 機能 | 種類 | 英語 | 日本語 | 使う場所 | 初めて見た日 | 最後に変わった日 | 初めて出た版 | 最後に変わった版 | 確認日 | 前の英語 | メモ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 引き継ぎ | base_color.py | 実行時の文 | Assign a material first | 先にマテリアルを割り当ててください | base_color.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | base_color.py | 画面の文 | Shared by {0} pieces in this garment | この服の{0}ピースで共有しています | base_color.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | base_color.py / tool_tab.py | 項目名 | Base Color | ベースカラー | AC9_PT_ToolGarment / AC9_PT_ToolPiece / base_color.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | blend_ui.py | 画面の文 | cannot blend | ブレンドできません | blend_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | blend_ui.py | ツールチップ | Make the outline run on smoothly across the active seam's end: laid together along the seam, the two edges going on past it turn half the kink each, over their first 30 mm (twins too) | アクティブな縫い目の端で外周がなめらかにつながるようにします。縫い目に沿って合わせたとき、その先へ続く2つの辺が、最初の30 mmで折れ角を半分ずつ受け持ちます（ペアも同様） | AC9_OT_SimBlend | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | blend_ui.py | 報告 | {0} {1}: kink {2:.1f} -> {3:.1f} deg | {0} {1}: 折れ {2:.1f} → {3:.1f}° | blend_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | blend_ui.py | 画面の文 | {0}: kink {1:.1f} deg | {0}: 折れ {1:.1f}° | blend_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | blend_ui.py | 画面の文 | {0}: not on a corner | {0}: 角にありません | blend_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | blend_ui.py / messages.py | 報告 / 実行時の文 | cannot blend there | そこではブレンドできません | blend_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | blend_ui.py / messages.py | 報告 / 実行時の文 | Not blended: | ブレンドできませんでした: | blend_ui.py / messages.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | blend_ui.py / tool_tab.py | パネル名 / ボタン名 | Blend | ブレンド | AC9_OT_SimBlend / AC9_PT_ToolSeamBlend / blend_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | blend_ui.py / tool_tab.py / walk_ui.py | 画面の文 | Pick a seam in the list | リストで縫い目を選んでください | AC9_PT_ToolSeamWalk / blend_ui.py / walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | born.py | 画面の文 | {0}: left as it is (no longer over {1} in the pattern) | {0}: そのままにしました（型紙で {1} の上から外れています） | born.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | born.py | 画面の文 | {0}: left on its guide (its original's shape could not be read) | {0}: ガイドの上に置いたままです（元のピースの形を読めませんでした） | born.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | born.py | 報告 / 画面の文 | {0}: left on its guide ({1}) | {0}: ガイドの上に置いたままです（{1}） | born.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | born.py | 報告 / 画面の文 | {0}: not made again on its original ({1}) | {0}: 元のピースの上に作り直せませんでした（{1}） | born.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | born.py | 画面の文 | {0}: not shown in 3D while a simulation runs; it shows when the next run starts | {0}: シミュレーション中は3Dに出しません。次にシミュレーションを始めるときに出します | born.py | 2026-12-09 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | boundary_picker.py | 画面の文 | Choose a vertex to separate | 分離する頂点を選択 | boundary_picker.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | boundary_picker.py | 画面の文 | Click: choose Wheel: switch Esc: cancel | クリック: 選択 ホイール: 切替 Esc: キャンセル | boundary_picker.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | boundary_picker.py | ボタン名 | Separate Vertex and Move | 頂点を分離して移動 | AC9_OT_SimSeparateVertex | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | boundary_picker.py | 画面の文 | Vertex {0} | 頂点{0} | boundary_picker.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | button_tool.py | 報告 | , holes on {0} | 、穴のピース: {0} | button_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | button_tool.py | ボタン名 | Button Menu | ボタンのメニュー | AC9_OT_SimButtonContext | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | button_tool.py | ボタン名 | Buttons | ボタン | AC9_MT_SimButtonContext | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 | 2026-12-01 |  | 0.6.0 の紙 §4 で本人 OK |
| 引き継ぎ | button_tool.py | ツールチップ | Click a button or a hole to pick it (Shift: more; drag on nothing: box), drag to move it, X to delete, right-click to fasten or unfasten. On the pattern or the dressed garment | 型紙か着装した服のボタン・穴をクリックして選びます（Shift: 追加、何もない所からドラッグ: 範囲選択）。ドラッグで移動、X で削除、右クリックで留める・外す | AC9_WT_EditButtons | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | button_tool.py | ツールチップ | Click where a button goes (Line: an internal line or an edge, for a row), then click where its hole goes; on a mirrored or sewn piece the holes snap to the matching places. Enter: no hole | ボタンを付ける所をクリックし、続けて穴を付ける所をクリックします（並べるときは「線」で内部線か辺を選択）。ミラーまたは縫い合わせたピースでは対応する位置に穴がスナップします。Enter: 穴なし | AC9_WT_AddButtons | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | button_tool.py | 画面の文 | Click where the hole goes (Ctrl: no snapping) Enter: no hole (for show) right-click / Esc: cancel | 穴を付ける所をクリック（Ctrl: スナップなし） Enter: 穴なし（飾り） 右クリック / Esc: キャンセル | button_tool.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_tool.py | ツールチップ | Delete the button under the cursor (and its hole), only the hole under it (the button stays, for show), or the picked buttons | カーソルの下のボタンと穴、穴だけ（ボタンは飾りとして残す）、または選んだボタンを削除します | AC9_OT_SimButtonDeleteKey | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | button_tool.py | ボタン名 | Remove Hole | 穴を外す | AC9_MT_SimButtonContext / button_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py | ボタン名 | Fasten | 留める | AC9_MT_SimButtonContext / AC9_OT_SimButtonFasten / button_tool.py / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py | ボタン名 | Set Style | 種類を付ける | AC9_MT_SimButtonContext / AC9_OT_SimButtonSetStyle / button_tool.py / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py | ボタン名 | Unfasten | 外す | AC9_MT_SimButtonContext / button_tool.py / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py | 報告 | {0} button(s) on {1} | {1} にボタン {0} 個 | button_tool.py / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py | 報告 | {0} removed | {0} 個を消しました | button_tool.py / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py | 報告 | {0}: no hole (for show) | {0}: 穴なし（飾り） | button_tool.py / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | button_tool.py / button_ui.py / messages.py | 報告 / 実行時の文 | (for show: no hole) | （飾り: 穴なし） | button_tool.py / button_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py / properties.py | ツールチップ | Between buttons; 0: spread from the top to the bottom | ボタンどうしの間隔。0 なら上端から下端まで均等に | AC9_OT_SimButtonLineUp.spacing / Scene.ac9_button_spacing / button_tool.py / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py / properties.py | ツールチップ | The first button this far down the line | 最初のボタンを線の始まりからこの距離に置きます | AC9_OT_SimButtonLineUp.top / Scene.ac9_button_top / button_tool.py / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py / properties.py | ツールチップ | The last button this far above the line's end (Spacing 0) | 最後のボタンを線の終わりからこの距離に置きます（間隔 0 のとき） | AC9_OT_SimButtonLineUp.bottom / Scene.ac9_button_bottom / button_tool.py / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Add Buttons | ボタンを追加 | AC9_OT_SimButtonAdd / AC9_OT_SimButtonPlace / AC9_WT_AddButtons / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | button_tool.py / button_ui.py / ui.py | ボタン名 | Remove | 削除 | AC9_MT_SimButtonContext / button_tool.py / button_ui.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / draft_tool.py / measure_edit.py / tool_tab.py / ui.py | ボタン名 / 実行時の文 | Delete | 削除 | AC9_OT_SimButtonDeleteKey / AC9_OT_SimDeleteSelected / AC9_PT_ToolFabric / AC9_PT_ToolInterlining / AC9_PT_ToolMeasure / measure_edit.py / tool_tab.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | button_tool.py / messages.py | 報告 / 実行時の文 | A hole would be off the piece (or nearer its own button than allowed) | 穴がピースの外に出るか、対応するボタンとの距離が短すぎます | button_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | button_tool.py / messages.py | 報告 / 実行時の文 | Click a button first | 先にボタンをクリックしてください | button_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | button_tool.py / messages.py | 報告 / 実行時の文 | Click a piece for the hole (Enter: no hole) | 穴を付けるピースをクリックしてください（Enter: 穴なし） | button_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | button_tool.py / messages.py | 報告 / 実行時の文 | Click a piece of the pattern or the garment | 型紙か着装した服のピースをクリックしてください | button_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | button_tool.py / messages.py | 報告 / 実行時の文 | Line: click an internal line or an edge of a piece | 沿わせる線: ピースの内部線か外周の辺をクリックしてください | button_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | button_tool.py / messages.py | 報告 / 実行時の文 | Not moved: the place is off the pieces (or too near its own button) | 移動できません: ピースの外か、対応するボタンに近すぎます | button_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | button_tool.py / messages.py | 報告 / 実行時の文 | The row runs off the piece: a smaller inset or fewer buttons | 列がピースの外に出ます。「内側へ」の距離を小さくするか、ボタンの個数を減らしてください | button_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | button_tool.py / properties.py | ツールチップ / 画面の文 | Hole | 穴 | Scene.ac9_button_target / button_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_tool.py / properties.py | ツールチップ | On an edge: the row this far inside it | 辺に沿うとき: 辺からこの距離だけ内側に並べます | Scene.ac9_button_inset / button_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | button_tool.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Edit Buttons | ボタン編集 | AC9_OT_SimButtonEditPress / AC9_WT_EditButtons / ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | button_ui.py | 画面の文 | (by hand) | （クリックで置いた） | button_ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_ui.py | 報告 | , its hole on {0} | 、穴は {0} に | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | , {0} apart | 、間隔 {0} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | ; holes of {0} button(s) follow | 。ボタン {0} 個の穴が付いていきます | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | ; seams on again: {0} | 。オンに戻した縫い目: {0} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | ; {0} without a hole | 。うち {0} 個は穴なし | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 実行時の文 | Add buttons: click the garment or a pattern piece | ボタンを追加: 着装した服か型紙のピースをクリック | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | All buttons ({0}) | 全部のボタン（{0}） | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | Along an edge: this far inside it | 辺に沿うとき: 辺からこの距離だけ内側 | AC9_OT_SimButtonLineUp.inset / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 項目名 | Along Line | 沿わせる線 | AC9_OT_SimButtonLineUp.along | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | An edge id of the piece to line up along instead of the closure line | 合わせ線の代わりに沿わせるピースの辺の ID | AC9_OT_SimButtonLineUp.edge / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | An internal line of the piece to line up on (the one picked in Edit Pattern when Line Up is pressed) | 並べる基準にするピースの内部線（「並べる」を押したときに「ピース編集」で選んでいた線） | AC9_OT_SimButtonLineUp.along / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | Button {0} | ボタン {0} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ボタン名 | Clear Closes Onto | 相手を外す | AC9_OT_SimClosesOntoClear | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | Click another piece than {0} | {0} 以外のピースをクリックしてください | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | Click the dressed garment or a piece of the flat pattern: a button there, its hole on the piece it closes onto (the piece's Closes onto), fastened; without one, a button for show | 着装した服か平らな型紙のピースをクリックすると、そこにボタンを付けます。穴は合わせる相手のピース（ピースの「合わせる相手」）に付き、留めた状態になります。相手が無ければ飾りのボタンです | AC9_OT_SimButtonAdd | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | button_ui.py | ボタン名 / 画面の文 | Closes Onto | 合わせる相手 | AC9_OT_SimClosesOntoPick / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | Closes onto: click the piece the selected piece buttons onto (on the garment or the pattern). Its buttons get their holes there; two torso pieces are the front closure, closed last | 合わせる相手: 選んだピースをボタンで留める先のピースをクリックします（服か型紙）。ボタンの穴はそのピースに付きます。胴のピースどうしなら前の合わせで、最後に閉じます | AC9_OT_SimClosesOntoPick | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | Closes onto: click the piece {0} buttons onto | 合わせる相手: {0} をボタンで留める先のピースをクリック | button_ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | button_ui.py | 項目名 | Edge | 辺 | AC9_OT_SimButtonLineUp.edge | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | button_ui.py | ツールチップ | Fasten or unfasten the button (or the picked ones): Simulate then closes or opens the garment there | ボタン（または選んだボタン）を留める・外す。シミュレートすると、その位置で服が閉じます（外したときは開きます） | AC9_OT_SimButtonFasten | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_ui.py | ボタン名 | Fastened | 留めた | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | for show | 飾り（穴なし） | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ボタン名 | From BOM | BOM から | AC9_OT_SimButtonFromStitches / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | Front closure: closed last | 前の合わせ: 最後に閉じる | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | Give the current style (above) to the picked buttons | 今の種類（上）を選んだボタンに付けます | AC9_OT_SimButtonSetStyle | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | button_ui.py | ボタン名 | Hole from Closes Onto | 穴を自動に戻す | AC9_OT_SimButtonAutoHole | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_ui.py | 報告 | hole on {0} | 穴は {0} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | Hole: {0} | 穴: {0} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | button_ui.py | 画面の文 | Its buttons' holes only | ボタン穴の付け先のみ | button_ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_ui.py | 画面の文 | itself | 自分 | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ボタン名 | Line Up Buttons | ボタンを並べる | AC9_OT_SimButtonLineUp | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | Line up buttons on the active piece: along its closure line (where it is sewn to the piece it closes onto), else along an edge at an inset; each with its hole | アクティブなピースにボタンを並べます。合わせ線（合わせる相手と縫われている所）に沿って、無ければ辺から内側へ入った所に沿って並べ、それぞれに穴を付けます | AC9_OT_SimButtonLineUp | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ボタン名 | Move Button | ボタンを動かす | AC9_OT_SimButtonMove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 実行時の文 / 画面の文 | Move Button {0}: click its new place | ボタン {0} を移動: 移動先をクリック | button_ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | button_ui.py | ツールチップ | Move the active button, or put its hole where you click (the garment or the pattern; another piece, or its own piece 20 mm or more away for a cuff). A hole set by hand stays when Closes onto changes | アクティブなボタンを動かすか、クリックした所に穴を置きます（服か型紙。別のピース、またはカフスなら同じピースの 20 mm 以上離れた所）。クリックで置いた穴は「合わせる相手」を変えても残ります | AC9_OT_SimButtonMove | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_ui.py | 押せない理由 / 画面の文 | No buttons in the BOM (short seams between internal lines of two pieces): use Line Up or Add Button | BOMにボタンがありません（2枚のピースの内部線どうしの短い縫い目）。並べる か ボタンを足す を使ってください | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | button_ui.py | 押せない理由 / 画面の文 | No buttons yet: Pattern > Fasteners (Add Button, Line Up, From BOM). | ボタンはまだありません: Pattern › 留め具（ボタンを足す・並べる・BOM から） | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ボタン名 | No Hole | 穴なし | AC9_OT_SimButtonNoHole / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | On its own piece the hole goes {0} or more from the button | 同じピースに置く穴は、ボタンから {0} 以上離します | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | On: {0} | 付いている所: {0} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | own piece | 同じピース | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ボタン名 | Remove Button | ボタンを消す | AC9_OT_SimButtonRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | Remove the button (and its hole), or the picked ones | ボタン（と穴）、または選んだボタンを消します | AC9_OT_SimButtonRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | Remove the piece's buttons first | 先にピースのボタンを消します | AC9_OT_SimButtonLineUp.replace / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 項目名 | Replace | 置き換える | AC9_OT_SimButtonLineUp.replace | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | button_ui.py | 実行時の文 / 画面の文 | right click / Esc: done | 右クリック / Esc: 終了 | button_ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | button_ui.py | 押せない理由 / 画面の文 | Select a button first | 先にボタンを選んでください | button_ui.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ | button_ui.py | ボタン名 | Select Button | ボタンを選ぶ | AC9_OT_SimButtonSelect | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 実行時の文 / 画面の文 | Set Hole of {0}: click where its hole goes | {0} の穴: 穴を付ける所をクリック | button_ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | Style {0}: {1} | 種類 {0}: {1} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | Style: {0} | 種類: {0} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | The active button without a hole: sewn on for show, holding nothing (it stays so when Closes onto changes) | アクティブなボタンを穴なしにします。飾りとして付き、何も留めません（「合わせる相手」を変えてもそのまま） | AC9_OT_SimButtonNoHole | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | button_ui.py | ツールチップ | The active button's hole from its piece's Closes onto again (a hole set by hand, or none, given back to it) | アクティブなボタンの穴を、ピースの「合わせる相手」から決め直します（クリックで置いた穴や「穴なし」を自動に戻します） | AC9_OT_SimButtonAutoHole | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_ui.py | ツールチップ | The buttons a BOM wrote as short seams (each button sewn to its hole, between internal lines of two pieces): a button and its hole at each, those seams turned off, the two pieces' Closes onto set to each other | BOM が短い縫い目として書いたボタン（2 枚のピースの内部線どうしで、ボタンと穴を縫ったもの）を読み、それぞれにボタンと穴を置きます。その縫い目はオフにし、2 枚の「合わせる相手」を互いに設定します | AC9_OT_SimButtonFromStitches | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | button_ui.py | ツールチップ | The selected piece closes onto nothing (its buttons' holes from Closes onto go; holes set by hand stay) | 選んだピースの合わせる相手を無しにします（相手から決めた穴は消え、クリックで置いた穴は残ります） | AC9_OT_SimClosesOntoClear | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | button_ui.py | 押せない理由 / 画面の文 | This button has no hole | このボタンには穴がありません | button_ui.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ | button_ui.py | ボタン名 | Unfastened | 外した | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ボタン名 | Use Object as Style | オブジェクトを種類にする | AC9_OT_SimButtonStyleFromObject | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | Your own button: | 自前のボタン: | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | ツールチップ | Your own button: the active mesh object becomes a style (drawn as it is: its origin at the middle of its back, +Z out of the cloth, in meters) | 自前のボタン: アクティブなメッシュオブジェクトを種類にします（そのまま描きます。原点は裏の中央、+Z が布の外向き、単位はメートル） | AC9_OT_SimButtonStyleFromObject | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | button_ui.py | 報告 | {0} button(s) fastened: Simulate to close the garment there | ボタン {0} 個を留めました。シミュレートすると、その位置で服が閉じます | button_ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_ui.py | 報告 | {0} button(s) on {1}; seams off: {2} | {1} にボタン {0} 個。オフにした縫い目: {2} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | button_ui.py | 報告 | {0} button(s) unfastened: Simulate to open the garment there | ボタン {0} 個を外しました。シミュレートすると、その位置で服が開きます | button_ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_ui.py | 報告 | {0} button(s): {1} | ボタン {0} 個: {1} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | {0} buttons selected | ボタン {0} 個を選択中 | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | {0} closes onto nothing | {0} の合わせる相手を無しにしました | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | {0} closes onto {1} | {0} の合わせる相手を {1} にしました | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | {0} has no edge {1} | {0} には辺 {1} がありません | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | {0} is off: this button holds nothing now | {0} はオフです: 今はこのボタンで何も留めていません | button_ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | {0} on {1} | {1} に {0} | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | {0} unfastened: Simulate opens the garment there | {0} 個を外しています: シミュレートでそこが開きます | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 画面の文 | {0}, for show ({1}) | {0}、飾り（{1}） | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | {0}: button on {1} | {0}: {1} にボタン | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | {0}: hole on {1} | {0}: {1} に穴 | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py | 報告 | {0}: no button stitches | {0}: ボタンの縫い目がありません | button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | button_ui.py | 画面の文 | {0}: {1} / {2}, closed {3:.0f}% | {0}: {1} / {2}、閉じた割合 {3:.0f}% | button_ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | button_ui.py / diagnosis.py / tool_tab.py / ui.py | ボタン名 / 実行時の文 / 画面の文 | None | なし | button_ui.py / diagnosis.py / tool_tab.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 場所変更 | button_ui.py / draft_tool.py / dress.py / guide_edit.py / measure_tool.py / operators.py / piece_hide.py / pin_paint.py / placement.py / spread_ui.py / walk_ui.py | 押せない理由 / 画面の文 | No pattern yet: Import BOM, or draw a piece | 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | button_ui.py / draft_tool.py / dress.py / guide_edit.py / measure_tool.py / operators.py / piece_hide.py / pin_paint.py / placement.py / spread_ui.py / walk_ui.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | button_ui.py / draft_tool.py / tool_tab.py / ui.py | 画面の文 | Shift+click: add / take out | Shift+クリック: 追加／外す | AC9_PT_ToolEdges / button_ui.py / draft_tool.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | button_ui.py / messages.py | 報告 / 実行時の文 | Click a piece of the garment or the pattern | 服か型紙のピースをクリックしてください | button_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | button_ui.py / messages.py | 報告 / 実行時の文 | no hole (its piece closes onto nothing) | 穴なし（ピースに合わせる相手がありません） | button_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | button_ui.py / messages.py | 報告 / 実行時の文 | none | なし | button_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | button_ui.py / messages.py | 報告 / 実行時の文 | Select a pattern piece | 型紙のピースを選んでください | button_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py / properties.py | ツールチップ / 項目名 | Count | 個数 | AC9_OT_SimButtonLineUp.count / Scene.ac9_button_count | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py / properties.py | ツールチップ / 項目名 | From Bottom | 下端から | AC9_OT_SimButtonLineUp.bottom / Scene.ac9_button_bottom | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py / properties.py | ツールチップ / 項目名 | From Top | 上端から | AC9_OT_SimButtonLineUp.top / Scene.ac9_button_top | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py / properties.py | ツールチップ / 項目名 | Inset | 内側へ | AC9_OT_SimButtonLineUp.inset / Scene.ac9_button_inset | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py / properties.py | ツールチップ / 項目名 | Spacing | 間隔 | AC9_OT_SimButtonLineUp.spacing / Scene.ac9_button_spacing | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py / properties.py | ツールチップ | The style new buttons get | 新しいボタンに付く種類 | Scene.ac9_button_style / button_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | button_ui.py / ui.py / walk_ui.py | 画面の文 | ... {0} more | … ほか {0} | button_ui.py / ui.py / walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | copy_place.py | 次の一手 | Copy: click in the pattern view | 複製: 型紙ビューでクリック | copy_place.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | copy_place.py | 次の一手 / 画面の文 | Copy: click in the pattern view to place; Esc / right click: cancel | 複製: 型紙ビューでクリックして配置 Esc / 右クリック: キャンセル | copy_place.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | copy_place.py / messages.py | 報告 / 実行時の文 | Finish the current copy placement first | 先に複製の配置を完了してください | copy_place.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/blend.py | 報告 | the seam ends in the middle of an edge on {0}: no corner to blend across | 縫い目が {0} の辺の途中で終わっています。ブレンドする角がありません | core/blend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/blend.py | 報告 | the seam is on an internal line | 内部線上の縫い目です | core/blend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/bom_to_spec.py | 画面の文 | A renamed garment would be split or merged: {0} | 名前を変更した服が分割・統合されるため更新できません: {0} | core/bom_to_spec.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/bom_to_spec.py | 画面の文 | BOM pattern or piece identity changed: {0}; use Import BOM instead | {0}: BOMの型紙かピースの対応が変わっています。「BOM を新規読み込み」を使ってください | core/bom_to_spec.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/bom_to_spec.py | 画面の文 | BOM pieces changed; use Import BOM instead | BOMのピース構成が変わっています。「BOM を新規読み込み」を使ってください | core/bom_to_spec.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/bom_to_spec.py | 画面の文 | BOM seam references are incompatible: {0} | BOMの縫い目の参照が一致しません: {0} | core/bom_to_spec.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/bom_to_spec.py | 画面の文 | BOM units changed; use Import BOM instead | BOMの単位が変わっています。「BOM を新規読み込み」を使ってください | core/bom_to_spec.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | core/bom_to_spec.py | 画面の文 | BOM update would remove seams with settings or references: {0} | 設定や参照のある縫い目が消えるため更新できません: {0} | core/bom_to_spec.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | core/bom_to_spec.py | 画面の文 | Hand-made garment {0} ({1}) regrouped by the 3D drape | 自分で作った服のグループ {0}（{1}）を、着装の FBX のグループ分けに合わせて組み直しました | core/bom_to_spec.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | core/cut.py | 報告 | a saved interval crosses the cut and cannot retain its band; remove that setting before cutting | 帯（ゴム・縁取りなど）の範囲が切る線をまたいでいます。切る前にその設定を外してください | core/cut.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | core/cut.py | 報告 | a zipper crosses the cut; remove the zipper before cutting | ファスナーが切る線をまたいでいます。切る前にファスナーを外してください | core/cut.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/cut.py | 報告 | cut along an open line drawn from outline to outline, not a closed shape | 閉じた形ではなく、外周から外周へ引いた開いた線で切ってください | core/cut.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/cut.py | 報告 | internal line {0} crosses the cut line: cut it first or remove it | 内部線 {0} が切る線と交差しています。先にその内部線を切るか消してください | core/cut.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | core/cut.py | 報告 | the cut line has a saved setting; remove that setting before cutting | 切る線にゴムや帯などの設定が付いています。切る前に外してください | core/cut.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | core/cut.py | 報告 | the cut line has elastic; remove that setting before cutting | 切る線にゴムが付いています。切る前にその設定を外してください | core/cut.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/cut.py | 報告 | the cut line leaves the piece: draw it inside, from outline to outline | 切る線がピースの外へ出ています。ピースの内側で外周から外周へ引いてください | core/cut.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/cut.py | 報告 | the cut line runs outside the piece: draw it inside, from outline to outline | 切る線がピースの外へはみ出しています。ピースの内側で外周から外周へ引いてください | core/cut.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/cut.py | 報告 | the elastic band reaches across the cut; remove that setting before cutting | ゴムの帯が切る線をまたいでいます。切る前にその設定を外してください | core/cut.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/cut.py / core/internal_sync.py | 報告 | Cannot match internal line {0} to its mirror | 内部線 {0} のミラー像側を特定できません | core/cut.py / core/internal_sync.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/cut.py / core/spread.py | 報告 | the cut line's ends are on the same point of the outline | 切る線の両端が外周の同じ点にあります | core/cut.py / core/spread.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/cut.py / core/spread.py | 報告 | the line is sewn: cut along a line that is not part of a seam | この線は縫われています。縫い目に使っていない線で切ってください | core/cut.py / core/spread.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/dart.py | 報告 | nothing between the dart and the new place | ダーツと移動先の間に何もありません | core/dart.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/dart.py | 報告 | Shift slides the dart along its own line: pick a point either side of it (Pivot moves it elsewhere) | Shift はダーツを元の線に沿ってずらします。線のどちらか側の点を選んでください（別の場所へは「回す」で移動します） | core/dart.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | core/dart.py | 報告 | the dart's legs would be shorter than {0} (two mesh cells) | ダーツの脚が {0}（メッシュ 2 マス）より短くなります | core/dart.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | core/dart.py | 報告 | the dart's mouth ({0}) does not fit inside edge {1} ({2}) clear of its corners: narrower, or split the edge | ダーツの口（{0}）が辺 {1}（{2}）の角を避けて収まりません。口を狭めるか辺を分けてください | core/dart.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/dart.py | 報告 | the dart's mouth sits on a corner of the outline (folded, it bends {0:.0f} deg): nothing to true there | ダーツの口が外周の角にあります（折り閉じた角度 {0:.0f}°）。整える所がありません | core/dart.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/dart.py | 報告 | the new place is on the dart itself | 移動先がダーツ自体に重なっています | core/dart.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/dart.py | 報告 | the new place is too close to a corner | 移動先が角に近すぎます | core/dart.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/dart.py | 報告 | {0} is not a dart of {1} | {0} は {1} のダーツではありません | core/dart.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | a closed shape has no parallel line | 閉じた図形には平行な線を引けません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | a piece needs at least 3 corners | ピースには角が 3 つ以上必要です | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | a scale must be above 0 | 拡縮の倍率は 0 より大きくしてください | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | an ellipse needs a width and a height | 楕円には幅と高さが必要です | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | edge {0} is not curved | 辺 {0} は曲線ではありません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | edge {0} would be shorter than {1} | 辺 {0} が {1} より短くなります | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | core/draft.py | 報告 | lines of a piece edited symmetrically or in a pair cannot be joined yet | 左右対称に編集中のピースやペアのピースの線は、まだ結合できません | core/draft.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | no half of the outline lies on that side | その側に外周の半分がありません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | no line fits {0} from {1} | {1}から {0} の所に線を引けません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | notches are on outlines only | 合印は外周にだけ付けられます | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | core/draft.py | 報告 | pick two or more internal lines of one piece to join | 結合するには、同じピースの内部線を 2 本以上選んでください | core/draft.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | Select a pair before restoring symmetry | 対称に戻すペアを選んでください | core/draft.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | side {0} has no notches | {0} 側には合印がありません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | split point on a corner | 分ける点が角に重なっています | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | that edge | その辺 | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | the distance must be above 0 | 距離は 0 より大きくしてください | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | the outline crosses its center line {0} times: Symmetrize needs 2 (a shape that is one piece either side of the line) | 外周が中心線と {0} 回交差しています。「対称にそろえる」には 2 回必要です（線の両側がそれぞれ一続きの形） | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | The restored outline would leave an attachment outside the piece | ボタン・ボタン穴・仮留めの位置が型紙の外に出るため、対称にそろえられません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | The restored outline would leave an internal line outside the piece | 内部線が型紙の外に出るため、対称にそろえられません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | the target length is too short | 指定した長さが短すぎます | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | The zipper edges cannot be matched to the restored outline | ファスナーの辺を対称にそろえた後の外周に対応付けられないため、適用できません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | {0} bends too tightly for a line {1} away | {0}の曲がりが急すぎて、{1} 離れた線を引けません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | core/draft.py | 報告 | {0} does not meet {1} at one end | {0} は {1} と端でつながっていません | core/draft.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | core/draft.py | 報告 | {0} has a seam or a setting on it: remove it first | {0} に縫い目や設定が付いています。先に外してください | core/draft.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | core/draft.py | 報告 | {0} is not an open internal line | {0} は両端の開いた内部線ではありません | core/draft.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | {0}: no internal line {1} | {0}: 内部線 {1} がありません | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | {0}: {1} crosses itself | {0}: {1} が自己交差しています | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | {0}: {1} crosses the outline | {0}: {1} が外周と交差しています | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | core/draft.py | 報告 | {0}: {1} has a fold angle: set it to 0 first | {0}: {1} には折り角度があります。先に 0 にしてください | core/draft.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | core/draft.py | 報告 | {0}: {1} has an elastic: remove it first | {0}: {1} にはゴムがあります。先に外してください | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | {0}: {1} has fewer than 3 points | {0}: {1} の点が 3 つ未満です | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | {0}: {1} is not a closed shape (close it on its first point, or draw a Rectangle or Ellipse) | {0}: {1} は閉じた形ではありません（最初の点で閉じるか、「四角」か「楕円」で描いてください） | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | {0}: {1} overlaps the hole {2} | {0}: {1} が穴 {2} と重なっています | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py | 報告 | {0}: {1} touches the outline (a cut into the edge, not a hole) | {0}: {1} が外周に接しています（穴ではなく縁の切り欠きになります） | core/draft.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py / core/parallel_curve.py | 報告 | the edge is too short | 辺が短すぎます | core/draft.py / core/parallel_curve.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py / core/seam_edit.py | 報告 | the side is longer than the piece's whole outline | 縫い目の側がピースの外周全体より長くなっています | core/draft.py / core/seam_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/draft.py / core/seam_twin.py | 報告 | {0} has no twin | {0} にはペアがありません | core/draft.py / core/seam_twin.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | core/draft.py / draft_tool.py / messages.py | 報告 / 実行時の文 | Pick a closed internal shape first | 先に閉じた内部の図形を選んでください | core/draft.py / draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | core/draft.py / messages.py / placement.py | 報告 / 実行時の文 | A piece belongs to another pattern family | 別の型紙のグループに属しているため、先にその関係を解除してください | core/draft.py / messages.py / placement.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | core/draft.py / tool_tab.py | 報告 / 画面の文 | Pair links are paused by the garment symmetry setting | 衣服全体の対称設定でペアの連動を停止しています | core/draft.py / tool_tab.py | 2026-12-02 | 2026-12-02 | 0.6.0 | 0.6.0 | 2026-12-02 |  |  |
| 引き継ぎ | core/dxf_in.py | 報告 | no piece outline found (a closed polyline on layer 1 or 84) | ピースの外周が見つかりません（レイヤー 1 か 84 の閉じたポリライン） | core/dxf_in.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | Choose X axis or Y axis | X軸かY軸を選んでください | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | Connected mirrored edges require different directions: {0} | {0}: つながった対称辺の移動方向が一致しません | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | Enter a positive extension distance | 延長する距離を正の値で入力してください | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | Enter an extension in X or Y | XかYの移動量を入力してください | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | The mirrored edge cannot be found: {0} | 対応するミラー側の辺が見つかりません: {0} | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | The mirrored outline no longer matches: {0} | ミラー側の外周が一致しません: {0} | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | The outline has a segment too short to extend | 外周に短すぎる区間があるため延長できません | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | The outline turns back too tightly to extend | 外周の折り返しが強すぎるため、この幅では延長できません | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | The selected direction conflicts with mirrored editing: {0} | {0}: 指定方向と対称編集が両立しません | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | This width would erase or reverse an outline segment | この幅では外周の区間がつぶれるか逆向きになります。幅を小さくしてください | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | {0} / {1}: outward is undefined on this axis; choose another axis or X/Y displacement | {0} / {1}: この軸では外向きを決められません。別の軸かX・Y移動量を選んでください | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | core/extend.py | 報告 | {0}: the extended outline crosses itself ({1} marked) | {0}: 延長した外周が自分と交差します（印 {1} か所） | core/extend.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | core/extend.py | 報告 | {0}: the extended outline crosses itself ({1} marked): the edge next to it, {2}, is {3} long, no longer than the extension {4} | {0}: 延長した外周が自分と交差します（印 {1} か所）。隣の辺 {2} が {3} で、延長の {4} 以下です | core/extend.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | {0}: the extension overlaps or does not add fabric | {0}: 延長部分が重なるか、面積が増えません | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | {0}: the original boundary would leave the piece | {0}: 元の辺がピースの外に出ます | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | {0}: the retained line must lie inside the extended piece | {0}: 残す線が延長後のピースの内部に入りません | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py | 報告 | {0}: the whole outline cannot be retained inside its translated copy | {0}: 外周全体の移動では元の外周を内部に残せません | core/extend.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py / core/parallel_curve.py | 報告 | The curve cannot be checked at the saved precision | 保存精度で曲線の交差を判定できません | core/extend.py / core/parallel_curve.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/extend.py / draft_tool.py | 報告 | Select an outline edge to extend | 延長する外周辺を選択してください | core/extend.py / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/fabric.py | 報告 | the default fabric: make another one the default first | 既定の生地です。先に他の生地を既定にしてください | core/fabric.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 英語変更 | core/iline.py | 報告 | a line keeps at least 2 points: right-click the line and choose {0} to delete it | 線には点を 2 つ以上残します。線ごと消すには、線を右クリックして「{0}」を選んでください | core/iline.py | 2026-12-01 | 2026-12-08 | 0.7.0 | 0.7.0 |  | a line keeps at least 2 points: X on the line removes it |  |
| 引き継ぎ | core/iline.py | 報告 | a line keeps at least 3 points | 線には点を 3 つ以上残します | core/iline.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/iline.py | 報告 | that part of the line is straight: C curves it | その部分は直線です。C で曲線にできます | core/iline.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/iline.py | 報告 | this closed line has no points to edit: draw it again with the Ellipse or Rectangle tool | この閉じた線には編集できる点がありません。「楕円」か「四角」で描き直してください | core/iline.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/iline.py | 報告 | too close to a point of the line | 線の点に近すぎます | core/iline.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/material_frame.py | 報告 | {0}: the pattern and cloth have different material references | {0}: 型紙と布の対応情報が一致しません | core/material_frame.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | core/material_frame.py | 報告 | {0}: the pattern-to-cloth correspondence is unverified; previous shape kept. Back to Adjusted Shape, then Update 3D | {0}: 型紙と布の対応を確かめられないため、形は前のままにしました。「調整した形に戻す」→「3D を更新」の順に押してください | core/material_frame.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | core/material_frame.py | 報告 | {0}: the saved material reference cannot be verified; previous shape kept | {0}: 保存された型紙と布の対応を確認できません。以前の形を保持します | core/material_frame.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/material_frame.py | 報告 | {0}: the saved material reference is missing; previous shape kept | {0}: 保存された型紙と布の対応情報がありません。以前の形を保持します | core/material_frame.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/material_frame.py / placed_view.py | 報告 | {0}: invalid pattern-to-cloth correspondence | {0}: 型紙と布の対応情報が正しくありません | core/material_frame.py / placed_view.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/notch_import.py | 報告 | the pattern was not read from a BOM | この型紙は BOM から読み込まれていません | core/notch_import.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/parallel_curve.py | 報告 | no parallel line fits inside the outline | 外周の内側に収まる平行線を作れません | core/parallel_curve.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/parallel_curve.py | 報告 | that line bends too tightly for a parallel curve | 線の曲がりが急すぎるため、平行な曲線を作れません | core/parallel_curve.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/prepare_plan.py | 報告 | No placed pieces to simulate | シミュレーションする配置済みピースがありません | core/prepare_plan.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/seam_checks.py | 画面の文 | If that is meant (gathered or eased), switch it on | ギャザーやいせなど意図したものなら、オンにしてください | core/seam_checks.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/seam_checks.py | 画面の文 | If they are sewn (a pocket sitting off the body), switch it on | 縫われているもの（身頃から浮いたポケットなど）なら、オンにしてください | core/seam_checks.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/seam_checks.py | 画面の文 | Its two sides are {0:.1f} mm apart on the 3D drape, so it came in switched off | FBX の上で両側が {0:.1f} mm 離れていたので、オフで取り込みました | core/seam_checks.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/seam_checks.py | 画面の文 | Its two sides differ in length x{0:.2f}, so it came in switched off | 両側の長さが {0:.2f} 倍ちがうので、オフで取り込みました | core/seam_checks.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/seam_checks.py | 画面の文 | Not found on the 3D drape FBX: check that it is sewn | FBX の上で見つかりません。縫われているか確かめてください | core/seam_checks.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/seam_checks.py | 画面の文 | Other pieces use the same line number: check its partner | 同じ線の番号を別のピースも使っています。相手を確かめてください | core/seam_checks.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/seam_checks.py | 画面の文 | Read with the 3D drape FBX, the seams are decided by it, whatever their lengths | BOM と一緒に書き出した FBX を読めば、長さに関係なく FBX で決まります | core/seam_checks.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | core/seam_edit.py | 報告 | the side would run past the end of the line | 縫い目の側が線の端を越えてしまいます | core/seam_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/seam_edit.py | 報告 | {0}: its piece is off | {0}: ピースがオフです | core/seam_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/seam_edit.py | 報告 | {0}: past the end of the line | {0}: 線の端を越えています | core/seam_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/seam_edit.py | 報告 | {0}: the side would be shorter than {1} | {0}: 縫い目の側が {1} より短くなります | core/seam_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/seam_edit.py | 報告 | {0}: the side would go all the way round | {0}: 縫い目の側が一周してしまいます | core/seam_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規・訳変更 | core/spread.py | 報告 | A line across the center line cannot open as a flare on both sides alike: use gathers, or draw a line from the hem up on one side (its mirror opens with it) | 中心軸をまたぐ線では、フレアを左右同じに開けません。ギャザーにするか、片側に裾から上へ線を引いて開いてください（ミラー側も一緒に開きます） | core/spread.py | 2026-12-09 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | core/spread.py | 報告 | spread at least {0} | 切り開く幅は {0} 以上にしてください | core/spread.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/spread.py | 報告 | the cut line is too short | 切る線が短すぎます | core/spread.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/spread.py | 報告 | the cut line's end is {0} off the outline: draw it from outline to outline | 切る線の端が外周から {0} 離れています。外周から外周へ引いてください | core/spread.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/spread.py | 報告 | the spread is wider than the cut line is long | 切り開く幅が切る線の長さを超えています | core/spread.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/svg_in.py | 報告 | bad path data near: {0} | パスのデータが読めません: {0} | core/svg_in.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/svg_in.py | 報告 | no piece outline found (a closed line of at least 2 x 2 cm) | ピースの外周が見つかりません（2 × 2 cm 以上の閉じた線） | core/svg_in.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | core/svg_in.py | 報告 | not an SVG file: {0} | SVG ファイルではありません: {0} | core/svg_in.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | core/transfer.py | 報告 | {0}: material points changed by {1} mm during layout transfer | {0}: 型紙の配置を変えたときに布の位置が {1} mm ずれたため、形を前のままにしました | core/transfer.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | core/transfer.py | 報告 | {0}: the edit would lay cloth flat to nothing ({1} triangles) | {0}: この編集では布が潰れます（三角形 {1} 個） | core/transfer.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 報告 | ({0} mark(s) moved off its mouth) | （{0} 個の印を口から外しました） | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 画面の文 | , turn {0} | 、{0} を回す | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 報告 | , {0} internal line(s) with it | 、内部線 {0} 本も一緒に | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 報告 | ; length cut to {0} mm to fit the piece | 。ピースに収まるよう長さを {0} mm に縮めました | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ボタン名 | Add Dart | ダーツを追加 | AC9_OT_SimAddDart | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 選択肢 | After | 後 | AC9_OT_SimMoveDart.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 項目名 | Apex Follows | 先端も動かす | AC9_OT_SimMoveDart.apex_follows | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 選択肢 | Before | 前 | AC9_OT_SimMoveDart.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 画面の文 | cannot: {0} | できません: {0} | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dart_ui.py | 画面の文 | click the outline: move S: Pivot / Shift Tab: side to turn A: apex follows (Shift) Esc / right click: cancel | 外周をクリック: 移動 S: ピボット / Shift Tab: 回す側 A: 頂点も追従 (Shift) Esc / 右クリック: キャンセル | dart_ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dart_ui.py | 報告 | Dart moved ({0}) | ダーツを移動しました（{0}） | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 画面の文 | Dart {0:.1f} deg, legs {1} | ダーツ {0:.1f}°、脚 {1} | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 報告 | Dart {0} on {1} | ダーツ {0}（{1}） | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | From the middle of the mouth to the apex | ダーツの口の中央から先端まで | AC9_OT_SimAddDart.length / dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ボタン名 | Move Dart | ダーツを移動 | AC9_OT_SimMoveDart | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 画面の文 | Move dart {0} ({1} | ダーツ {0} を移動（{1} | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Move the active dart (pick it in the Seams list) to the point of its piece's outline you click. Pivot: the outline between turns about the apex (the dart closes there and opens here, same angle). Shift: slide it along its own line. The result shows under the cursor before you click | アクティブなダーツ（縫い目のリストで選択）を、クリックしたピースの外周上の位置へ移動します。回転: 間の外周が先端を中心に回ります（そこで閉じ、ここで開きます。角度は同じ）。Shift: ダーツ自身の線に沿ってスライドします。結果はクリック前にカーソル下で確認できます | AC9_OT_SimMoveDart | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 画面の文 | Move: right-click a leg, Edit Pieces | 移動: ピース編集で脚を右クリック | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 選択肢 | Pivot | ピボット | AC9_OT_SimMoveDart.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Put a dart on the outline under the cursor: its mouth along the outline, its apex straight inside, sewn leg to leg (the twin gets the mirror image) | カーソル下の外周にダーツを付けます。口は外周に沿い、先端は真っすぐ内側に向き、両脚どうしを縫い合わせます（ペアにはミラー像が付きます） | AC9_OT_SimAddDart | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Shape the outline across the mouth so that, sewn, it runs on smoothly | 縫い合わせたときになめらかにつながるよう、口をまたぐ外周を整えます | AC9_OT_SimAddDart.true_mouth / dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Shape the outline across the new mouth so that, sewn, it runs on smoothly | 縫い合わせたときになめらかにつながるよう、新しい口をまたぐ外周を整えます | AC9_OT_SimMoveDart.true_mouth / dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 選択肢 | Shift | ずらす | AC9_OT_SimMoveDart.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Shift: move the apex with the mouth (off: the apex stays, the dart leans) | Shift: 口と一緒に先端も動かします（オフ: 先端は動かず、ダーツが傾きます） | AC9_OT_SimMoveDart.apex_follows / dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 選択肢 | Shorter Side | 短い側 | AC9_OT_SimMoveDart.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Slide the dart along its own line (the outline does not turn) | ダーツを自身の線に沿ってスライドします（外周は回りません） | AC9_OT_SimMoveDart.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 報告 | Too long for the piece: {0} mm | ピースに収まらないため {0} mm に縮めます | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ボタン名 | True Mouth | ダーツ口を整える | AC9_OT_SimCloseDart | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 画面の文 | True Mouth ({0:.0f} deg) | ダーツ口を整える（{0:.0f}°） | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dart_ui.py | ツールチップ | True the active dart's mouth: shape the outline across it so that, sewn, the line runs on smoothly (the dart cap; the twin too) | アクティブなダーツの口を整えます。縫い合わせたときに線がなめらかにつながるよう、口をまたぐ外周を整えます（ダーツ山の形も。ペアも同様） | AC9_OT_SimCloseDart | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dart_ui.py | 項目名 | True the Mouth | ダーツ口を整える | AC9_OT_SimAddDart.true_mouth / AC9_OT_SimMoveDart.true_mouth | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dart_ui.py | 項目名 | Turn | 回す | AC9_OT_SimMoveDart.side | 2026-12-01 | 2026-12-15 | 0.5.0 以前 | 0.7.0 | 2026-12-15 |  | 0.6.0 の紙 §4 で本人 OK |
| 引き継ぎ | dart_ui.py | ツールチップ | Turn the outline after the dart | ダーツより後ろの外周を回します | AC9_OT_SimMoveDart.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Turn the outline before the dart | ダーツより前の外周を回します | AC9_OT_SimMoveDart.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Turn the outline between about the apex: the dart opens at the new place, same apex, same angle | 間の外周を先端を中心に回します。ダーツは新しい位置で開き、先端と角度は同じです | AC9_OT_SimMoveDart.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Turn the part without the placement anchor and the grain line (else the shorter) | 配置アンカーと地の目線のない側を回します（ない場合は短い側） | AC9_OT_SimMoveDart.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Turn the shorter part of the outline | 外周の短い側を回します | AC9_OT_SimMoveDart.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | ツールチップ | Width of the dart's mouth along the outline | 外周に沿ったダーツの口の幅 | AC9_OT_SimAddDart.width / dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py | 報告 | {0} side turned | {0} 側を回しました | dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dart_ui.py / draft_tool.py / messages.py | 報告 / 実行時の文 | the edge is gone | 辺がありません | dart_ui.py / draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dart_ui.py / draft_tool.py / properties.py | ツールチップ / 画面の文 / 選択肢 / 項目名 | Width | 幅 | AC9_OT_SimAddDart.width / AC9_OT_SimPatternScale.axis / AC9_OT_SimSetGap.width / Scene.ac9_guide_width / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py / draft_tool.py / spread_ui.py | 選択肢 | Auto | 自動 | AC9_OT_SimImportSVG.units / AC9_OT_SimMoveDart.side / AC9_OT_SimSpread.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py / dress.py | 項目名 | Mode | モード | AC9_OT_SimEditFrame.mode / AC9_OT_SimMoveDart.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dart_ui.py / messages.py | 報告 / 実行時の文 | cannot close | 閉じられません | dart_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dart_ui.py / messages.py | 報告 / 実行時の文 | cannot move there | そこへは動かせません | dart_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dart_ui.py / messages.py | 報告 / 実行時の文 | Point at a dart's leg or apex, or pick the dart in the Seams list | ダーツの脚か先端を指すか、縫い目のリストでダーツを選択してください | dart_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dart_ui.py / messages.py | 報告 / 実行時の文 | Point at an edge of the outline | 外周の辺を指してください | dart_ui.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dart_ui.py / messages.py / seam_edit_tool.py | 報告 / 実行時の文 | Not moved: | 移動できませんでした: | dart_ui.py / messages.py / seam_edit_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | dart_ui.py / messages.py / spread_ui.py | 報告 / 実行時の文 | Use it on the flat pattern in a 3D view | 3D ビューの平面の型紙の上で使います | dart_ui.py / messages.py / spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py / placement.py | ボタン名 / 項目名 | Move | 移動 | AC9_OT_SimSetPose.loc / dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py / properties.py | ツールチップ / ボタン名 | Fold | 折り | AC9_OT_SimFoldDart / Scene.ac9_iline_fold / Scene.ac9_seam_fold / dart_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dart_ui.py / properties.py | ツールチップ / 項目名 | Length | 長さ | AC9_OT_SimAddDart.length / Scene.ac9_guide_length / Scene.ac9_msel_main | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dart_ui.py / store.py | 画面の文 | (off) | （オフ） | dart_ui.py / store.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | diagnose.py | 画面の文 | Cloth crossing {0} faces | 交差{0}面 | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnose.py | 画面の文 | Crossing candidate {0} faces | 交差候補{0}面 | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnose.py | 画面の文 | Face Side: blue the face, red the back | 表裏: 青が表、赤が裏 | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | diagnose.py | 画面の文 | First run on this PC: building the compute programs for its GPU. | このパソコンで初めての実行: GPU 用の計算プログラムを作っています。 | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | diagnose.py | 画面の文 | inside the body {0}, through cloth {1} | ボディの中 {0}・布の交差 {1} | diagnose.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | diagnose.py | 画面の文 | Intrusion {0} vertices | ボディの中 {0} 点 | diagnose.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | diagnose.py | 画面の文 | Maximum stretch x{0}: {1} | 最大伸び {0}倍: {1} | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規 | diagnose.py | 画面の文 | Pattern creation and placement remain available. | 型紙作成・配置は続けられます | diagnose.py | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | diagnose.py | 画面の文 | Red on {0}: {1} | {0} が赤: {1} | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | diagnose.py | 画面の文 | Stretch: above x{0} yellow, x{1} to x{2} yellow to red; blue compressed | 伸び: {0}倍超から黄・{1}～{2}倍で黄→赤・圧縮は青 | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnose.py | 画面の文 | the garment | 衣服 | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnose.py | 画面の文 | This can take a few minutes, once. Later runs start quickly. | 数分かかることがありますが、最初の 1 回だけです。2 回目からはすぐ始まります。 | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | diagnose.py | 画面の文 | {0}: {1:.2f} median, {2:.2f} max | {0}: 中央 {1:.2f}、最大 {2:.2f} | diagnose.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | diagnose.py / dress.py | 報告 / 画面の文 | Preparing the simulation ({0:.0f} s elapsed) | シミュレーションを準備中（経過 {0:.0f} 秒） | diagnose.py / dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | diagnose.py / ui.py | 実行時の文 / 画面の文 | Initial preparation ({0:.0f} s elapsed) | 初回準備中（経過 {0:.0f} 秒） | diagnose.py / ui.py | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 |  |  |  |
|  | diagnosis.py | 実行時の文 / 画面の文 | 3D Stretch Map | 3D の伸びマップ | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | diagnosis.py | 画面の文 | Body/obstacles: no collision surfaces (not applicable) | ボディ・コリジョン: 対象なし（検査対象外） | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | diagnosis.py | 画面の文 | Body/obstacles: not checked (no readable collision surface) | ボディ・コリジョン: 未検査（形を取得できません） | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | diagnosis.py | 画面の文 | Changed since Diagnose: press it again | 診断の後に形が変わりました。もう一度「診断」を押してください | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | diagnosis.py | 画面の文 | Checked all {0} displayed pieces | 表示中の全{0}枚を診断 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Checked pieces only; stretch not checked: {0} pieces | 検査済みのみ・伸び未検査: {0}枚 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Checked {0} selected pieces (including linked pairs) | 選択と連動ペアの{0}枚を診断 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Checking whether the diagnosis is still current | 診断結果が現在の形に対応するか確認中 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Confirmed cloth intersections: {0} faces | 布交差（確認済み）: {0}面 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Crosses {0} | {0}と交差 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Crossing candidates: {0} faces (sewing unverified) | 交差候補: {0}面（縫合を未照合） | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | diagnosis.py | 画面の文 | Current displayed shape | 今表示している形 | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | diagnosis.py | 画面の文 | Degenerate faces not checked: {0} | 面積のない面は未検査: {0}面 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | diagnosis.py | 画面の文 | Diagnosis at {0}, frame {1} | 診断時刻 {0}・フレーム {1} | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | diagnosis.py | 実行時の文 / 画面の文 | Diagnosis Locations | 診断箇所 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 実行時の文 / 画面の文 | Face Side | 表裏 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | diagnosis.py | 画面の文 | Inside body or obstacles: {0} vertices | ボディ・コリジョンの内側: {0}頂点 | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | diagnosis.py | 画面の文 | Maximum stretch: x{0} ({1}) | 最大伸び: {0}倍（{1}） | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | diagnosis.py | 画面の文 | No displayed 3D shapes; not checked | 表示中の 3D の形がありません。未確認 | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | diagnosis.py | 画面の文 | No displayed shape, not checked: {0} | 表示中の形が無いため未確認: {0} | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | diagnosis.py | 画面の文 | Not checked: sewing correctness and coplanar contact | 検査対象外: 縫い目の接続の正誤・同一平面の接触 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 実行時の文 / 画面の文 | Not diagnosed yet | 未診断 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Other pieces with degenerate faces: {0} | 面積のない面がある相手: {0} | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Recorded vertices: {0} | 記録された頂点: {0} | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | diagnosis.py | 画面の文 | Selected scope: no displayed 3D shapes; not checked | 選んだ範囲に表示中の 3D の形がありません。未確認 | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | diagnosis.py | 画面の文 | Self crossing: {0} faces | 自己交差: {0}面 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Sewing unverified with: {0} | 縫合を照合できない相手: {0} | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | diagnosis.py | 画面の文 | Start-Shape Notes | 開始の形の注意 | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | diagnosis.py | 画面の文 | Start-shape warnings: {0}; see Start-Shape Notes | 開始の形の注意 {0} 件（下の「開始の形の注意」を参照） | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | diagnosis.py | 画面の文 | Stretch map: displayed cloth. Values and diamond: at diagnosis. | 色の分布は表示中の布、数値と◆は診断した時点のものです | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | diagnosis.py | 画面の文 | Stretch: median x{0}, maximum x{1} | 伸び: 中央値{0}倍・最大{1}倍 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Stretch: not checked | 伸び: 未検査 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | Stretch: not checked (pattern coordinates missing or degenerate) | 伸び: 未検査（型紙座標がないか、面が潰れています） | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 報告 | The displayed cloth cannot be read | 表示中の布の形を読み取れません | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | {0} more findings in Diagnosis Results | ほか{0}件（診断結果に表示） | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | {0}: crosses {1} | {0}: {1}と交差 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py | 画面の文 | {0}: crossing candidates {1} faces (sewing unverified) | {0}: 交差候補{1}面（縫合未照合） | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | diagnosis.py | 画面の文 | {0}: inside body or obstacles {1} | {0}: ボディ・コリジョンの内側 {1}頂点 | diagnosis.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | diagnosis.py | 画面の文 | {0}: self crossing {1} faces | {0}: 自己交差{1}面 | diagnosis.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | diagnosis.py / display_settings.py | 実行時の文 | Diagnosis Display | 診断の表示 | diagnosis.py / display_settings.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | diagnosis.py / garment_view.py / messages.py | 報告 / 実行時の文 / 画面の文 | No start-shape warnings found | 開始の形の注意はありません | diagnosis.py / garment_view.py / messages.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | display_settings.py | 実行時の文 | Pattern seams stay visible while sewing | 型紙の縫い目は編集・追加中は常に表示 | display_settings.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | display_settings.py | 実行時の文 | Placement & Silhouettes | 配置・シルエット | display_settings.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | display_settings.py | 実行時の文 | Shared across views of this scene | 同じシーンの各画面に適用 | display_settings.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | display_settings.py / measure_tool.py | パネル名 / 実行時の文 | Measure | 採寸 | AC9_PT_SimMeasure / display_settings.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | display_settings.py / silhouette.py | 実行時の文 / 押せない理由 / 画面の文 | Use the pattern view to move silhouettes | シルエットは型紙ビューで動かします | display_settings.py / silhouette.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | display_settings.py / ui.py | パネル名 / 実行時の文 / 項目名 | Pattern | 型紙 | AC9_PT_SimDraft / AC9_PT_SimOverlays / display_settings.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | display_settings.py / ui.py | 実行時の文 / 選択肢 | Pieces | ピース | AC9_PT_SimLists / display_settings.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | display_settings.py / ui.py | 実行時の文 / 選択肢 / 項目名 | Seams | 縫い目 | AC9_PT_SimLists / AC9_PT_SimOverlays / display_settings.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | distribution.py | 報告 | Allow Online Access in Blender Preferences to install the runtime | 物理エンジンの導入にはBlenderの設定でオンラインアクセスを許可してください | distribution.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | distribution.py | 報告 | Another extension operation is in progress | ほかの拡張機能の操作が終わるまでお待ちください | distribution.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | distribution.py | ボタン名 | Cancel Repair | 復旧を中止 | AC9_OT_RuntimeCancel | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | distribution.py | ツールチップ | Cancel runtime preparation before it replaces any live files | 使用中のファイルを変更せず、物理エンジンの準備を中止します | AC9_OT_RuntimeCancel | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | distribution.py | 実行時の文 | Checking runtime... | 物理エンジンを確認しています… | distribution.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規 | distribution.py | 実行時の文 / 画面の文 | Compute preparation is incomplete. It will run when you start simulation. | 計算の事前準備は未完了です。シミュレーション開始時に準備します。 | distribution.py | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 |  |  |  |
|  | distribution.py | 報告 | Finish simulation work before changing the runtime | 物理エンジンを入れ替える前にシミュレーションを終了してください | distribution.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規・場所変更 | distribution.py | 報告 | Initial compute preparation is running; you can continue creating patterns and placing pieces | 初回の計算準備中です。型紙作成・配置は続けられます。 | distribution.launch_error | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | distribution.py | ボタン名 | Install Runtime | 物理エンジンを入れる | AC9_OT_RuntimeInstall | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | distribution.py | ツールチップ | Install the simulation runtime using Blender's extension installer | Blender標準のインストーラで物理エンジンを導入します | AC9_OT_RuntimeInstall | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規 | distribution.py | 画面の文 | Preparing compute programs... | 計算プログラムを準備しています… | distribution.py | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | distribution.py | 画面の文 | Preparing runtime... | 物理エンジンを準備しています… | distribution.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | distribution.py | 報告 | Release the owned simulation workers before repairing the runtime | シミュレーションの終了を待ってから復旧してください | distribution.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | distribution.py | ボタン名 | Repair Runtime | 物理エンジンを復旧 | AC9_OT_RuntimeRepair | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | distribution.py | ツールチップ | Restore missing runtime files from the installed wheels without downloading | 導入済みのファイルから、通信せずに物理エンジンの欠けたファイルを復旧します | AC9_OT_RuntimeRepair | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | distribution.py | 実行時の文 | Runtime ready | 物理エンジンを利用できます | distribution.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | distribution.py | 報告 | Runtime repair is already in progress | 物理エンジンはすでに復旧中です | distribution.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | distribution.py | 報告 / 画面の文 | Runtime repair must be verified before starting simulation | 物理エンジンの復旧を確かめるまでシミュレーションを始められません。「物理エンジンを復旧」を押してください | distribution.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | distribution.py | 画面の文 | Runtime setup | 物理エンジンの導入 | distribution.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | distribution.py | 画面の文 | Simulation Runtime | 物理エンジン | distribution.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | distribution.py | 報告 | The extension repository is unavailable | 導入元のリポジトリが利用できません | distribution.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・訳変更 | distribution.py | 報告 | The installed runtime does not match this build | 物理エンジンのバージョンがこの本体と合っていません | distribution.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 新規 | distribution.py | 画面の文 | The physics engine files are missing; press Repair Runtime | 物理エンジンのファイルが見つかりません。「物理エンジンを復旧」を押してください | distribution.py | 2026-12-08 | 2026-12-08 | 0.6.1 | 0.6.1 |  |  |  |
| 引き継ぎ | distribution.py | 報告 | The runtime is disabled; enable it in Blender Preferences | 物理エンジンが無効です。Blenderの設定で有効にしてください | distribution.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・訳変更 | distribution.py | 報告 | This build does not use a separate runtime | このバージョンの物理エンジンは別配布ではありません | distribution.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 新規 | distribution.py | 実行時の文 / 画面の文 | You can close Preferences and start working. | プリファレンスを閉じて作業を始められます。 | distribution.py | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | distribution.py | 実行時の文 | You can create patterns and place pieces while preparation continues. | 準備中も型紙作成・配置は続けられます。 | distribution.py | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 |  |  |  |
| 新規・場所変更 | distribution.py / dress.py | 実行時の文 / 押せない理由 / 画面の文 | Simulation becomes available when preparation finishes. | 準備が終わるとシミュレーションできます。 | distribution.py / dress.py | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・場所変更 | distribution.py / messages.py | 報告 / 実行時の文 | Split installation requires an extension repository | 拡張機能のリポジトリから導入してください | distribution.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | ({0} items) | （{0} 個） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | ({0} lines) | （{0} 本） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | ({0} pieces, {1} lines) | （ピース {0}・線 {1}） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | 画面の文 | ({0} unpaired) | （{0} 個にペアがありません） | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 画面の文 | , {0} more seam(s) like it | 、同じような縫い目があと {0} 本 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | , {0} not mirrored | 、{0} はミラーしていません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | ... and {0} more | …ほか {0} 本 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | 1 unit = 1 mm | 1 単位 = 1 mm | AC9_OT_SimImportSVG.units | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | 1 unit = 1/72 inch | 1 単位 = 1/72 インチ | AC9_OT_SimImportSVG.units | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | 1 unit = 1/96 inch | 1 単位 = 1/96 インチ | AC9_OT_SimImportSVG.units | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | 報告 | 3D carried over in {0:.1f} s (Simulate to settle it) | 3D へ反映しました（{0:.1f} 秒）。シミュレートすると形が落ち着きます | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 画面の文 | 3D not updated | 3D は未更新 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | 3D not updated: {0} | 3D を更新していません: {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | 3D updated | 3D を更新しました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | ; 1 unit = {0:.4f} mm ({1}) | 。1 単位 = {0:.4f} mm（{1}） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | ; cut lines left out: {0} | 。読まなかった裁断線: {0} 本 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | ; not read: {0} | 。読めなかったもの: {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | ; not symmetric, left as they were: {0} | 。対称でないのでそのまま: {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | ; seam {0}'s two sides are now {1} / {2} (Match Length makes them equal) | 。縫い目 {0} の両側は {1} / {2} になりました（長さを合わせるで揃えられます） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | 報告 | ; skipped, twin already: {0} | 。ペアがあるため飛ばしました: {0} | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 画面の文 | A / B named apart on its mirror | ミラーの相手と A / B の名前が逆 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | A hole | 穴 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | AC9 | （英語のまま） | AC9_MT_SimContext | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | AC9 Context Menu | AC9 コンテキストメニュー | AC9_OT_SimContextMenu | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | AC9 Context Menu Item | AC9 コンテキストメニューの項目 | AC9_OT_SimContextDo | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | draft_tool.py | 実行時の文 | Add a corner on the edge under the cursor (seams stay where they are) | カーソル下の辺に角を追加します（縫い目の位置は変わりません） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Add fabric along selected outline edges and retain their original paths as internal lines | 選択した外周辺を延長し、元の辺を内部線として残します | AC9_OT_SimExtendOutline | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Add internal lines parallel to the outline edge or the internal line under the cursor (or the picked edges: edges next to each other give one line). The dialog asks how far and how many first | カーソルの下の外周の辺か内部線（または選んだ辺。隣り合う辺は 1 本の線になります）に平行な内部線を足します。先に小窓で距離と本数を聞きます | AC9_OT_SimParallelLine | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Added line {0} on {1} | {1} に線 {0} を追加しました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Added line {0} on {1}, {2} apart | {1} に線 {0} を足しました（{2} 間隔） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Added piece {0} | ピース {0} を追加しました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Added piece {0} from {1} on {2} | {2} の {1} からピース {0} を作りました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Added {0} mirrored ({1}), {2} seams | ミラーコピーを {0} 枚（{1}）、縫い目 {2} 本 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | along {0} | {0} 方向 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | and its seam(s) {0} | と縫い目 {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | ボタン名 | Apply / Cancel | 確定 / キャンセル | AC9_OT_EditParameterAction | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 項目名 | At | 変える所 | AC9_OT_SimMatchLength.end | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Axis | 軸 | AC9_OT_SimExtendOutline.axis | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | Both | 両方 | AC9_OT_SimPatternScale.axis | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Both Sides | 両側 | AC9_OT_SimParallelLine.both | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Cannot apply | 反映できません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Change | 変更 | AC9_OT_SimMatchLength.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Change side A to fit side B | A 側を B 側に合わせて変えます | AC9_OT_SimMatchLength.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Change side B to fit side A | B 側を A 側に合わせて変えます | AC9_OT_SimMatchLength.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Change the side at its end | その側を終点で変えます | AC9_OT_SimMatchLength.end | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Change the side at its start | その側を始点で変えます | AC9_OT_SimMatchLength.end | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 訳変更 | draft_tool.py | 画面の文 | click on a piece: point (snaps to the outline: a cut line for Slash & Spread) Enter: finish click the first point: close (a shape) Shift: 15 degree steps Ctrl: no snap type a length Backspace: undo point Esc / right click: cancel | ピースの上をクリック: 点（外周にスナップ: 切り開きの切り線） Enter: 完了 最初の点をクリック: 閉じる（図形） Shift: 15° 刻み Ctrl: スナップなし 長さを入力 Backspace: 点を消す Esc / 右クリック: キャンセル | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  | 日本語の総点検（12/10） |
| 訳変更 | draft_tool.py | 画面の文 | click: corner click the first corner / Enter: close Shift: 15 degree steps Ctrl: no snap type a length: side Backspace: undo corner Esc / right click: cancel | クリック: 角 最初の角をクリック / Enter: 閉じる Shift: 15° 刻み Ctrl: スナップなし 長さを入力: 辺 Backspace: 角を消す Esc / 右クリック: キャンセル | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | ボタン名 | Clone as Pattern | 型紙として複製 | AC9_OT_SimCloneShape | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | Connect corners | 角をつなぐ | AC9_OT_SimExtendOutline.join | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | Convert to Hole | 穴に変換 | AC9_OT_SimCutOut | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Copied {0} ({1}), {2} seams | {0} 枚を複製（{1}）、縫い目 {2} 本 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | ツールチップ | Copy selected pieces and their shared seams; click in the pattern view to place. Esc or right click cancels the copy. Copies are independent; a copy of a placed piece shows over it in 3D, moved outside it as Move Outside does | 選んだピースと、その間の縫い目を複製し、型紙ビューでクリックして配置します。Esc・右クリックでキャンセルします。コピーは独立します。配置済みのピースのコピーは、3Dで元のピースの上に出て、「外側へ重ねる」と同じように外側へずらします | AC9_OT_SimDuplicatePieces | 2026-12-01 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 | Copy selected pieces and their shared seams; click in the pattern view to place. Esc or right click cancels the copy. Copies are independent; a copy of a placed piece shows on it in 3D, just off its face | 日本語の総点検（12/10） |
|  | draft_tool.py | ツールチップ / 実行時の文 | Copy the closed internal shape as a pattern piece; move the pointer into the pattern view and click to place. Esc or right click cancels the copy. The source shape stays | 閉じた内部図形を型紙として複製します。マウスを型紙ビューへ移し、クリックして配置します。Esc・右クリックでキャンセルします。元の図形は残ります | AC9_OT_SimCloneShape / draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 項目名 | Corner treatment | 角の処理 | AC9_OT_SimExtendOutline.join | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 実行時の文 / 画面の文 | Corners: {0} | 角: {0} 個 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Could not read the DXF: {0} | DXF を読めませんでした: {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Could not read the SVG: {0} | SVG を読めませんでした: {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Cut the closed internal shape out of the piece as a hole (no cloth inside it), or fill the hole again. Its mirror on the twin and across the center line follow | 閉じた内部の図形をピースから穴としてくり抜きます（中に布は無くなります）。もう一度押すと穴を戻します。ペアと中心線の向こうのミラーの図形も同じになります | AC9_OT_SimCutOut | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | Delete Internal Line | 内部線を削除 | AC9_OT_SimDeleteInternal | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Delete the picked internal lines, with the seams sewn along them and their folds | 選択した内部線を、それに沿って縫った縫い目と折りとともに削除します（複数可） | AC9_OT_SimDeleteInternal | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Delete the selected pattern pieces, with their seams, placement and fold lines | 選択した型紙ピースを、縫い目・配置・折り線とともに削除します | AC9_OT_SimDeletePiece | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規・場所変更 | draft_tool.py | ツールチップ | Delete this internal line whole, with the seams sewn along it and its folds | この内部線を線ごと削除します（沿って縫った縫い目と折りも消えます） | AC9_OT_SimDeleteInternalLine | 2026-12-08 | 2026-12-08 | 0.7.0 | 0.7.0 |  |  |  |
|  | draft_tool.py | ボタン名 | Delete Whole Line | 線ごと削除 | AC9_OT_SimDeleteInternalLine | 2026-12-08 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 報告 | Deleted {0} piece(s) and {1} seam(s) | ピース {0} 枚と縫い目 {1} 本を削除しました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 実行時の文 / 画面の文 | Deselect All | 選択を解除 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Distance | 距離 | AC9_OT_SimExtendOutline.distance / AC9_OT_SimParallelLine.distance | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Double-click: select the whole piece under the cursor, whatever lies on it (internal lines, notches, seams). Shift: add it or take it out | ダブルクリック: カーソルの下のピースを、上に乗っている物（内部線・合印・縫い目）ごと選びます。Shift: 選択に足す・外す | AC9_OT_SimPickPieceUnder | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | ツールチップ | Drag a corner, an edge or a curve handle of a flat pattern piece (X / Y: axis, Shift: 0/45/90 deg, type a length, Ctrl: no snap) | 平面の型紙ピースの角・辺・カーブのハンドルをドラッグします（X / Y: 軸、Shift: 0/45/90°、長さを入力、Ctrl: スナップなし） | AC9_OT_SimPatternDrag | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | draft_tool.py | ツールチップ | Drag the corners, edges and curve handles of the flat pattern and internal lines (an end, a point or the whole line); drag inside a piece: box select corners and lines. G / R / S: move, rotate, scale what is picked. K: split an edge, X: remove a corner, an internal line or a notch, C: curve / straighten an edge, N: put a notch, double-click: select the whole piece. Right-click: everything for what is under the cursor (darts, slash and spread, cut, parallel line). Whole pieces: Whole Pieces | 型紙の角・辺・カーブのハンドルと内部線（端・点・線全体）をドラッグします。ピースの内側からドラッグすると角と線をボックス選択します。G / R / S: 選んだものを移動・回転・拡大縮小。K: 辺を分割、X: 角・内部線・合印を削除、C: 辺を曲線に / 直線に、N: 合印を付ける、ダブルクリック: ピース全体を選ぶ。右クリック: カーソルの下のものにできる操作の一覧（ダーツ・切り開き・切る・平行線）。ピースを丸ごと動かすときは「ピース全体」ツールで | AC9_WT_EditPattern | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 実行時の文 | Drag: box select G / R / S | ドラッグ: 範囲選択 G / R / S | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Draw a new pattern piece: click its corners, then click the first corner (or Enter) to close it | 新しい型紙ピースを描きます。角をクリックし、最初の角をクリック（または Enter）して閉じます | AC9_OT_SimDrawPiece | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Draw an internal line on a pattern piece (a dart leg, a pocket mark, a fold line): click its points on the piece, Enter to finish | 型紙ピースに内部線（ダーツの脚、ポケット位置、折り線など）を描きます。ピース上で点をクリックし、Enter で終了します | AC9_OT_SimDrawLine | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Draw Piece: {0} corner(s) | ピースを描く: 角 {0} 個 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Draw them on both sides of the line | 線の両側に引きます | AC9_OT_SimParallelLine.both / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Draw them on the line's other side | 線の反対側に引きます | AC9_OT_SimParallelLine.flip / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | Each edge | 辺ごと | AC9_OT_SimExtendOutline.join | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Ease-in | いせ | AC9_OT_SimMatchLength.ease | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Edges: {0} total {1} | 辺: {0} 本 合計 {1} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Edit the pattern under the cursor | カーソルの下の型紙を編集します | AC9_OT_SimPatternEdit | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Edit the selected piece symmetrically about its center line: a corner, edge or curve handle moved on one side moves on the other side as its mirror image (for a piece cut as one, symmetric left and right) | 選択したピースを中心線に対して左右対称に編集します。片側で動かした角・辺・カーブのハンドルは、反対側でミラー像として動きます（1枚で裁つ左右対称のピース向け） | AC9_OT_SimSymmetricEdit | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・訳変更 | draft_tool.py | 報告 | Editing tool changed | 使用中のツールが変わったためキャンセルしました | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Editing view is no longer available | 編集していたビューがなくなりました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Enter a width | 幅を入力してください | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Extend each edge separately, leaving corner gaps | 各辺から別々に帯を延長し、角の空きを埋めません | AC9_OT_SimExtendOutline.join | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Extend each selected outline outward by a perpendicular width | 軸を指定せず、選択した各辺から垂直に測る幅で外へ延長します | AC9_OT_SimExtendOutline.method | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Extend each separate selected run outward along X or Y | 離れた選択区間を、それぞれX軸かY軸に沿って外側へ延長します | AC9_OT_SimExtendOutline.method | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | ボタン名 | Extend Outline | 外周を延長 | AC9_OT_SimExtendOutline | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 項目名 | Extension method | 延長方法 | AC9_OT_SimExtendOutline.method | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Factor | 倍率 | AC9_OT_SimPatternScale.factor | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Gaps | 隙間 | AC9_OT_SimSetGap.gaps | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Give the dressed garment and the adjusted shapes the pattern edits made with 3D Follows Edits off (no simulation) | 「編集を 3D に写す」をオフにして直した型紙を、着装した服と調整した形に写します（シミュレーションはしません） | AC9_OT_SimSync3D | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Height only | 高さだけ | AC9_OT_SimPatternScale.axis | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | height only | 高さだけ | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Horizontal | 水平 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | How far from the edge or line (each next line as far again) | 辺・線からの距離（2 本目からは同じ間隔で） | AC9_OT_SimParallelLine.distance / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | How far to move it to the right (left: below 0) | 右へ動かす量（左へは 0 未満） | AC9_OT_SimSetGap.move_x / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | How far to move it up (down: below 0) | 上へ動かす量（下へは 0 未満） | AC9_OT_SimSetGap.move_y / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | How many lines, evenly spaced | 等間隔に何本引くか | AC9_OT_SimParallelLine.count / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | How much larger (1.1) or smaller (0.9) | どれだけ大きく（1.1）・小さく（0.9）するか | AC9_OT_SimPatternScale.factor / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | How much longer the changed side ends up than the other: the fullness eased in when the two are sewn (0 = the same length) | 変更した側が、もう片側よりどれだけ長くなるか。縫い合わせるときにいせ込むふくらみ分です（0 = 同じ長さ） | AC9_OT_SimMatchLength.ease / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | draft_tool.py | 押せない理由 / 画面の文 | In Whole Pieces, Shift+click two or more internal lines of one piece | 「ピース全体」で、同じピースの内部線を 2 本以上 Shift+クリックで選んでください | draft_tool.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Internal Line{0}: {1} point(s) | 内部線{0}: 点 {1} 個 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | it is not there any more | もうありません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Join extended edges at their intersections | 延長した辺同士の交点で角をつなぎます | AC9_OT_SimExtendOutline.join | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | draft_tool.py | ツールチップ | Join the picked internal lines of one piece that meet end to end into one line; the active line (the last one picked) keeps its name, direction and settings | 同じピースで端と端がつながった内部線を 1 本に結合します。アクティブな線（最後に選んだ線）の名前・向き・設定が残ります | AC9_OT_SimJoinInternal | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | draft_tool.py | 報告 | Joined {0} lines into {1} | {0} 本の線を {1} に結合しました | draft_tool.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Keep | 残す側 | AC9_OT_SimSymmetrize.keep | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Keep the chosen pattern and restore its pair as a mirror image, keeping the other piece's identity, internal lines and settings | 残す型紙を基準に相手を対称形へ戻します。相手のピースID・内部線・設定を保持します | AC9_OT_SimRestorePair | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Keep the left half, the right is made again | 左半分を残し、右を作り直します | AC9_OT_SimSymmetrize.keep | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Keep the right half, the left is made again | 右半分を残し、左を作り直します | AC9_OT_SimSymmetrize.keep | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | Left Half | 左半分 | AC9_OT_SimSymmetrize.keep | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Lines | 本数 | AC9_OT_SimParallelLine.count | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | tip / 実行時の文 | Make a new piece from the closed internal shape and sew its edges to the shape (a pocket sewn on where it was drawn). Where the piece is placed or worn, the new piece shows over it, moved outside it as Move Outside does | 閉じた内部図形から新しいピースを作り、その辺を図形に縫い付けます（描いた場所に縫い付けるポケットなど）。元のピースが配置済み・着装済みのときは、新しいピースを元のピースの上に出し、「外側へ重ねる」と同じように外側へずらします | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 | Make a new piece from the closed internal shape and sew its edges to the shape (a pocket sewn on where it was drawn). Where the piece is placed or worn, the new piece shows on it, just off its face | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | ツールチップ | Make Edit Pieces the active tool: drag corners, edges and curve handles of the flat pattern | ピース編集をアクティブなツールにします。平面の型紙の角・辺・カーブのハンドルをドラッグできます | AC9_OT_SimEditPatternTool | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | ツールチップ | Make linked mirrored copies with their seams; click in the pattern view to place. Esc or right click cancels the copy. Placed originals also get mirrored 3D copies | 縫い目とともに連動するミラーコピーを作り、型紙ビューでクリックして配置します。Esc・右クリックでキャンセルします。配置済みの元には3Dのミラー像も作ります | AC9_OT_SimMirrorCopy | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | ツールチップ | Make one side of the active seam as long as the other plus the ease: a corner at its end moves along the side, an end mid-edge slides (twins follow) | アクティブな縫い目の片側を、もう片側の長さにいせ分を足した長さにします。端が角なら辺に沿って動き、辺の途中なら端がスライドします（ペアも連動） | AC9_OT_SimMatchLength | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py | tip / 実行時の文 | Make the corner sharp again: each handle moves on its own | とがった角に戻します: ハンドルは片方ずつ動きます | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py | tip / 実行時の文 | Make the corner smooth: the curve handles either side of it stay on one line (their lengths free), so the outline does not kink there | 角をなめらかにします: 両側のカーブのハンドルが一直線のまま動き（長さは別々）、外周がそこで折れません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py | 実行時の文 | Make the edge under the cursor a curve with two handles, or straight again | カーソル下の辺を2つのハンドルを持つカーブにするか、直線に戻します | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py | tip / 実行時の文 | Make the point sharp again: each handle moves on its own | とがった点に戻します: ハンドルは片方ずつ動きます | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py | tip / 実行時の文 | Make the point smooth: the curve handles either side of it stay on one line (their lengths free), so the line does not kink there | 点をなめらかにします: 両側のカーブのハンドルが一直線のまま動き（長さは別々）、線がそこで折れません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Make the selected piece symmetric about its center line: the half you choose stays and the other is made again as its mirror image. Symmetric Edit is switched on | 選んだピースを中心線で対称にします。選んだ半分を残し、もう半分をそのミラー像で作り直します。対称編集はオンになります | AC9_OT_SimSymmetrize | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | Match Length | 長さを合わせる | AC9_OT_SimMatchLength | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | Millimeter | ミリメートル | AC9_OT_SimImportSVG.units | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | ツールチップ | Mirror front to back: the copy upside down beside the piece; in 3D a piece laid flat is mirrored about the garment's center (where it is, for the first pair), one on the body across the body's center (Y) | 前後にミラー。コピーは上下を逆にしてピースの横に並びます。3D では、平らに置いたピースは服の中心（最初のペアならその場）で、ボディの上のピースはボディの中心（Y）でミラーになります | AC9_OT_SimMirrorCopy.plane | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | draft_tool.py | ツールチップ | Mirror left to right: the copy beside the piece; in 3D a piece laid flat is mirrored about the garment's center, one on the body across the body's center (X) | 左右にミラー。コピーはピースの横に並びます。3D では、平らに置いたピースは服の中心で、ボディの上のピースはボディの中心（X）でミラーになります | AC9_OT_SimMirrorCopy.plane | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | draft_tool.py | ツールチップ | Move (G), rotate (R) or scale (S) what is picked about its middle: in Whole Pieces whole pieces and internal lines, in Edit Pieces corners, edges and internal lines (type a number, X / Y: one direction, Shift: angle, Ctrl: no snap) | 選んだものを中心を基準に移動（G）・回転（R）・拡大縮小（S）: 「ピース全体」ではピース全体と内部線、「ピース編集」では角・辺・内部線（数値を入力、X / Y: 一方向、Shift: 角度、Ctrl: スナップなし） | AC9_OT_SimPatternTransform | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | ツールチップ | Move all selected runs by the same X/Y displacement | 選択した全区間を同じX・Y移動量で延長します | AC9_OT_SimExtendOutline.method | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Move from where it is | 今の位置から動かす | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | Move Pattern | 型紙を移動 | AC9_OT_SimPatternDrag | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Move seams to new outline | 縫い目を新しい外周に移す | AC9_OT_SimExtendOutline.move_seams | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Move the picked edges, corners and internal lines by a number: how far along X and Y from where they are, or for one of them, the distance a gap should be (along that gap's arrow). A whole piece or a closed internal shape: its width and height too | 選んだ辺・角・内部線を数値で動かします。今の場所から X・Y にどれだけ動かすか、または 1 つだけ選んだときは間隔の矢印に沿った距離を指定します。ピース全体と閉じた内部図形では幅と高さも指定できます | AC9_OT_SimSetGap | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Move the {0} picked from where they are | 選んだ {0} 個を今の位置から動かす | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Move {0}, {1} | 移動 {0}, {1} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Move {0}, {1} ({2}) | 移動 {0}, {1}（{2}） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | No active seam | アクティブな縫い目がありません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | no notched seams on {0} | {0} に合印のある縫い目はありません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | draft_tool.py | 押せない理由 / 画面の文 | No pattern edits waiting for 3D | 3D に反映を待つ型紙の編集はありません | draft_tool.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Not simulated: {0} | シミュレートしていません: {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Nothing here | ここには何もありません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Nothing that way | その向きには何もありません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Off: keep sewing at the original material positions | オフ: 元の位置で縫い続け、新しい外周は縫いません | AC9_OT_SimExtendOutline.move_seams / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | パネル名 | Options | オプション | AC9_PT_EditParameters | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Or the distance to the outline / lines | または外周・線までの距離 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Other Side | 反対側 | AC9_OT_SimParallelLine.flip | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | Outward along axis | 軸に沿って外へ | AC9_OT_SimExtendOutline.method | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | 報告 | Pattern display was not restored: {0} | 型紙の表示を復元しませんでした: {0} | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | draft_tool.py | 画面の文 | pattern edits made after the garment was dressed carried to it ({0}) | 着装した後の型紙の変更を服に写しました（{0}） | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | ボタン名 | Pattern Hover | 型紙のホバー | AC9_OT_SimPatternHover | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Pattern saved; pattern objects not updated: {0} | 型紙は保存しました。型紙のオブジェクトは更新していません: {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Pattern saved; {0} not updated: {1} | 型紙は保存しました。{0} は更新していません: {1} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | draft_tool.py | ボタン名 | Pattern Shape | 型紙の形 | AC9_OT_SimPatternPairLink | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 | 2026-12-02 |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Pick whole pieces and internal lines (click, Shift adds, drag from nothing: box) and move, rotate or scale them together. G: move, R: rotate, S: scale about the middle of what is picked, Shift+D: copy pieces, F2: name a piece. Corners, edges and the points of a line: Edit Pieces | ピース全体と内部線を選び（クリック、Shift で追加、何もない所からドラッグで箱）、まとめて移動・回転・拡大縮小します。G: 移動、R: 回転、S: 選んだ物の真ん中で拡大縮小、Shift+D: ピースを複製、F2: ピースの名前。角・辺・線の点はピース編集で | AC9_WT_TransformPattern | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Pieces On Only | オンのピースだけ | AC9_OT_SimExportDXF.only_on | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | Pixel | ピクセル | AC9_OT_SimImportSVG.units | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | Point | ポイント | AC9_OT_SimImportSVG.units | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | ツールチップ | Points for a file a drawing app that works in points wrote, else px (1/96 inch) | ポイント単位で保存する描画アプリのファイルならポイント、それ以外は px（1/96 インチ） | AC9_OT_SimImportSVG.units | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 画面の文 | Points: {0} | 点: {0} 個 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Preload not started: {0} | 事前の準備を始められませんでした: {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規 | draft_tool.py | 実行時の文 | Put a notch (a matching mark) on the outline under the cursor; X removes it, a drag slides it | カーソル下の外周にノッチ（合印）を付けます。X で削除し、ドラッグで位置をずらします | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Read a DXF-AAMA pattern from a 2D pattern CAD as a new garment (outlines, corners, internal lines, notches, piece names). DXF has no seams: sew the pieces with Edit Seams | 2D型紙CADのDXF-AAMAの型紙を新しい服として読み込みます（外周・角・内部線・合印・ピース名）。DXFには縫い目がないので、縫い目編集でピースを縫い合わせてください | AC9_OT_SimImportDXF | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Read an SVG pattern from a drawing app or a pattern generator as a new garment (outlines, corners, internal lines, notches, piece names). Every closed line not inside another is a piece; a cut line round a sewing line is left out. SVG has no seams: sew the pieces with Edit Seams | 描画アプリや型紙ジェネレーターの SVG の型紙を新しい服として読み込みます（外周・角・内部線・合印・ピース名）。ほかの線の中にない閉じた線が 1 枚のピースです。仕上がり線を囲む裁断線（縫い代の線）は読みません。SVG には縫い目がないので、縫い目編集でピースを縫い合わせてください | AC9_OT_SimImportSVG | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | draft_tool.py | 画面の文 | Red: the shape it would make; dots: where it goes wrong | 赤: できる形、点: 問題の場所 | draft_tool.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | draft_tool.py | 実行時の文 | Remove the corner under the cursor: its two edges become one straight edge (seam ends keep their fraction of it) | カーソル下の角を削除し、両側の辺を1本の直線にします（縫い目の端は辺に対する割合を保ちます） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Removed line {0} | 線 {0} を消しました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Removed the line and its seam(s) {0} | 線と縫い目 {0} を消しました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Removed {0} internal lines | 内部線を {0} 本消しました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 新規 | draft_tool.py | 報告 | Removed {0} points | 点を {0} 個消しました | draft_tool.py | 2026-12-08 | 2026-12-08 | 0.7.0 | 0.7.0 |  |  |  |
|  | draft_tool.py | 画面の文 | Replace {0} with the mirrored pattern | {0} の形をミラー形状にそろえます | draft_tool.py | 2026-12-02 | 2026-12-02 | 0.6.0 | 0.6.0 | 2026-12-02 |  |  |
|  | draft_tool.py | ツールチップ | Restore the flat display from the pattern data. Keep duplicate objects in a hidden recovery collection. Undo returns to the previous display | 型紙データから平面の表示を復元します。重複したオブジェクトは非表示の復旧用コレクションへ移します。Undo で復元前に戻せます | AC9_OT_SimRestorePieces | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | draft_tool.py | 報告 | Restored {0} piece(s); kept {1} object(s) in recovery | ピース {0} 枚を復元し、オブジェクト {1} 個を復旧用に移しました | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 選択肢 | Right Half | 右半分 | AC9_OT_SimSymmetrize.keep | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | draft_tool.py | 報告 | Right-click the line and choose {0} to delete it whole | 線ごと消すには、線を右クリックして「{0}」を選んでください | draft_tool.py | 2026-12-08 | 2026-12-08 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | Rotate Piece | ピースを回転 | AC9_OT_SimPatternRotate | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Rotate the whole pattern piece about its center (type degrees, Shift: 15 degree steps); its direction follows in 3D | 型紙ピース全体を中心まわりに回転します（角度を入力、Shift: 15°刻み）。3Dの向きにも反映します | AC9_OT_SimPatternRotate | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Rotate {0:+.1f} deg | 回転 {0:+.1f}° | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Rotate {0}: {1:+.1f} deg | {0} を回転: {1:+.1f}° | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Run their ends on (or cut them back) to the outline; else as long as the line | 端を外周まで延ばし（はみ出す分は切り）ます。オフなら元の線と同じ長さ | AC9_OT_SimParallelLine.extend / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | Scale Piece | ピースを拡大・縮小 | AC9_OT_SimPatternScale | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Scale the pattern piece under the cursor about its center (move the mouse, or type a factor; X / Y: one direction); its seams stay on its edges, a dressed garment takes the new shape | カーソル下の型紙ピースを中心から拡大・縮小します（マウスを動かすか倍率を入力、X / Y: 片方向）。縫い目は辺に残り、着装した服は新しい形になります | AC9_OT_SimPatternScale | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Scale x{0:.3f} | 拡大縮小 ×{0:.3f} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Scale {0}: x{1:.3f} | {0} を拡大・縮小: x{1:.3f} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Scaled {0} x{1:.3f} | {0} を x{1:.3f} に拡大・縮小 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | seam {0}: {1} / {2} ({3}) | 縫い目 {0}: {1} / {2}（{3}） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Seams: {0} | 縫い目: {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 実行時の文 / 画面の文 | Select All | すべて選択 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | Select All Pieces | ピースをすべて選択 | AC9_OT_SimSelectAllPieces | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Select all the flat pattern's pieces, or none (the other objects are left as they are) | 平面の型紙のピースをすべて選ぶ、またはすべて外します（ほかのオブジェクトはそのまま） | AC9_OT_SimSelectAllPieces | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Select the pieces to copy | 複製するピースを選んでください | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 項目名 | Sew | 縫う | AC9_OT_SimCloneShape.sew | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Sew the new piece's edges to the shape (a pocket sewn on where it was drawn) | 新しいピースの辺を図形に縫い付けます（描いた場所に縫い付けるポケットなど） | AC9_OT_SimCloneShape.sew / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Sewing preview: pink | 縫う位置: ピンクの線 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | side {0} | 辺 {0} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | ツールチップ | Simulate in phases from the garment as it hangs now (pattern edits are carried onto it as you make them): the whole garment settles to the edited pattern, frozen pieces stay, new pieces are placed and sewn on. Dresses the first time | 今の服の形からシミュレートします（型紙の編集は直すたびに反映されます）。服全体が編集後の型紙に落ち着き、フリーズしたピースはそのままで、新しいピースは配置して縫い付けます。初回は着装から始めます | AC9_OT_SimUpdate3D | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 画面の文 | Size (about its middle) | 大きさ（中心を基準に） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Start a new garment with no pieces (draw them with Draw Piece) | ピースのない新しい服を始めます（ピースを描くで描きます） | AC9_OT_SimNewPattern | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Stops inside the piece: no A / B | ピースの中で止まる線: A / B なし | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | Symmetrize Pair | ペアを対称にする | AC9_OT_SimRestorePair | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Symmetrize: Keep {0} | 対称にする: {0} を残す | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | draft_tool.py | 実行時の文 / 画面の文 | Taper | 端で弱める | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・訳変更 | draft_tool.py | 報告 | The curve is up to {0} off the edge: split the edge first for a closer fit (Ctrl+Z to undo) | カーブが辺から最大 {0} ずれています。より近づけるには先に辺を分割してください（Ctrl+Z で元に戻す） | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | The curve is up to {0} off the line: K first for a closer fit (Ctrl+Z to undo) | カーブが線から最大 {0} ずれます: 先に K で点を足すと近くなります（Ctrl+Z で戻す） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | The distances cannot all be reached | 指定した距離を同時に満たせません | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | The height of its bounding box | 外接する箱の高さ | AC9_OT_SimSetGap.height / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | 報告 | The input window could not be drawn | 入力用の小窓を表示できませんでした | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 画面の文 | The original edges remain as internal lines | 元の辺を内部線として残します | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | The parallel line leaves the piece; enable Extend to Outline or reduce the distance | 平行線が型紙の外に出ます。「外周まで」をオンにするか、距離を小さくしてください | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | The parallel line leaves the piece; reduce the distance | 平行線が型紙の外に出ます。距離を小さくしてください | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | draft_tool.py | ツールチップ | The piece states, from the right-click menu of a placed or dressed piece: all four, the current one grayed | 配置済み・着装済みのピースの右クリックから選ぶピースの状態です。4 つすべてを出し、今の状態はグレーになります | AC9_MT_SimContextState | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | ツールチップ | The width of its bounding box | 外接する箱の幅 | AC9_OT_SimSetGap.width / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | 画面の文 | This run began with the line flat: it folds from the next run | 今回のシミュレーションは線が平らな状態で開始しました。次のシミュレーションから折り曲げます | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 項目名 | To the Outline | 外周まで | AC9_OT_SimParallelLine.extend | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | ツールチップ | Toggle pattern editing together; relinking keeps the selected pattern and replaces its partner's outline | 型紙の形の連動を切り替えます。再連動では選択側の型紙を残し、相手の外形をミラー形状にそろえます | AC9_OT_SimPatternPairLink | 2026-12-02 | 2026-12-02 | 0.6.0 | 0.6.0 | 2026-12-02 |  |  |
| 引き継ぎ | draft_tool.py | ボタン名 | Transform Picked | 選んだ物を変形 | AC9_OT_SimPatternTransform | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | type a factor X / Y: one direction click / Enter: done Esc / right click: cancel | 倍率を入力 X / Y: 片方向 クリック / Enter: 決定 Esc / 右クリック: キャンセル | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | 画面の文 | type a number X/Y: one direction Shift: angle Ctrl: no snap click / Enter: done Esc / right click: cancel | 数値を入力 X/Y: 一方向 Shift: 角度 Ctrl: スナップなし クリック / Enter: 確定 Esc / 右クリック: キャンセル | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 画面の文 | type degrees Shift: 15 deg steps click / Enter: done Esc / right click: cancel | 角度を入力 Shift: 15°刻み クリック / Enter: 確定 Esc / 右クリック: キャンセル | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | Vertical | 垂直 | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | What one unit is in a file whose size is in px or has no unit (a size in mm, cm, in or pt is read as written) | 大きさが px か単位なしのファイルで、1 単位を何とみなすか（mm・cm・in・pt で書かれた大きさは書かれたとおりに読みます） | AC9_OT_SimImportSVG.units / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Width and height | 幅と高さ | AC9_OT_SimPatternScale.axis | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | Width from outline | 外周からの幅 | AC9_OT_SimExtendOutline.method | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Width only | 幅だけ | AC9_OT_SimPatternScale.axis | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | width only | 幅だけ | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Write the pattern as DXF-AAMA for a 2D pattern CAD (outline, corners, internal lines, piece names; each piece and corner carries its AC9 id so a piece that comes back can be matched again). Seams are not in DXF: they stay in AC9 | 2D型紙CAD向けに、型紙をDXF-AAMAとして書き出します（外周・角・内部線・ピース名。各ピースと角に AC9 の ID を持たせるので、戻ってきたピースを再び対応づけられます）。縫い目はDXFに含まれず、AC9 に残ります | AC9_OT_SimExportDXF | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | ツールチップ | Write the pieces that are on (off: every piece) | オンのピースを書き出します（オフ: すべてのピース） | AC9_OT_SimExportDXF.only_on / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | Wrote {0} pieces, {1} corners, {2} internal lines to {3} | {0} 個のピース、{1} 個の角、{2} 本の内部線を {3} に書き出しました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | X axis | X軸 | AC9_OT_SimExtendOutline.axis | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 選択肢 | X/Y displacement | X・Y移動量 | AC9_OT_SimExtendOutline.method | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py | 画面の文 | X/Y: axis Shift: 0/45/90 deg type a length Ctrl: no snap Esc / right click: cancel | X/Y: 軸 Shift: 0/45/90° 長さを入力 Ctrl: スナップなし Esc / 右クリック: キャンセル | draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py | 選択肢 | Y axis | Y軸 | AC9_OT_SimExtendOutline.axis | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0} on {1}: cut out | {1} の {0} を穴にしました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0} on {1}: filled | {1} の {0} の穴を戻しました | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | {0} outline edges / {1} pieces | 外周{0}辺・{1}ピース | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | draft_tool.py | 報告 | {0} picked points could not be found again and were kept | 選んだ点のうち {0} 個は見つけ直せず、残しました | draft_tool.py | 2026-12-08 | 2026-12-08 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0} pieces, {1} internal lines, {2} notches; no seams | ピース {0} 個、内部線 {1} 本、合印 {2} 個。縫い目なし | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 画面の文 | {0} selected items are not outline edges | 選択中の{0}項目は外周辺ではないため対象外です | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0} side {1}: {2} -> {3} | {0} {1} 側: {2} → {3} | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0}: each has its mirrored twin already | {0}: どれもミラーのペアがもうある | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0}: each side edited on its own | {0}: 左右を別々に編集します | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0}: edited symmetrically about the center line | {0}: 中心線に対して左右対称に編集します | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0}: not symmetric about the center line (corners more than {1:g} mm off their mirror images): press Symmetrize | {0}: 中心線に対して対称ではありません（角がミラー像から {1:g} mm 以上ずれています）。「対称にそろえる」を押してください | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0}: symmetric, the left half kept | {0}: 対称にしました（左半分を残した） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py | 報告 | {0}: symmetric, the right half kept | {0}: 対称にしました（右半分を残した） | draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / dress.py | 報告 | Could not mesh: {0} | メッシュを作れませんでした: {0} | draft_tool.py / dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / dress.py / garment_view.py / messages.py | 報告 / 実行時の文 | The shown garment could not be read as a result | 表示中の服を結果として読めませんでした | draft_tool.py / dress.py / garment_view.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / dress.py / operators.py / place_check.py / place_lay.py / place_seam.py / place_settle.py / placement.py | 押せない理由 / 画面の文 | Not while a simulation runs | シミュレーション中はできません | draft_tool.py / dress.py / operators.py / place_check.py / place_lay.py / place_seam.py / place_settle.py / placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / dress.py / ui.py | ボタン名 | Phase Sim | フェーズシム | AC9_OT_SimDress / AC9_OT_SimUpdate3D / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / guide_edit.py | 選択肢 / 項目名 | Height | 高さ | AC9_OT_SimPatternScale.axis / AC9_OT_SimSetGap.height / guide_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / measure_tool.py / messages.py | 報告 / 実行時の文 / 押せない理由 / 画面の文 | Open the pattern view first | 先に型紙のビューを開いてください | draft_tool.py / measure_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | Delete the pieces and the internal lines separately | ピースと内部線は別々に削除してください | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・訳変更・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | Finish the current operation first | 現在の操作を確定またはキャンセルしてください | draft_tool.py / messages.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | Not applied: | 反映していません: | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / messages.py | 報告 / 実行時の文 | Not simulated: {0}{1}. Ctrl+Z takes the edit back. Or select the piece, press Reset, then Simulate: it is placed and sewn on again | シミュレートしていません: {0}{1}。Ctrl+Z で編集を取り消せます。または、ピースを選択してリセットを押し、シミュレートすると、配置して縫い付け直します | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | Nothing picked to delete | 削除するものが選ばれていません | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | Open this operation in a pattern 3D view | 型紙を表示している3Dビューから操作してください | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / messages.py | 報告 / 実行時の文 | Pattern edit: {0} | 型紙の編集: {0} | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | Point at an outline edge or an internal line, or pick one | 外周の辺か内部線にカーソルを置くか、選んでください | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | Select a piece or internal line first | ピースか内部線を先に選択してください | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | Start the line on a piece | 線はピースの上から始めてください | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | That corner is no longer there | その角はもうありません | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py | 報告 / 実行時の文 | That point is no longer there | その点はもうありません | draft_tool.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py / operators.py | 報告 / 実行時の文 / 押せない理由 / 画面の文 | Select pattern pieces first | 先に型紙のピースを選んでください | draft_tool.py / messages.py / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py / seam_edit_tool.py | 報告 / 実行時の文 | The pattern changed during this edit; start the edit again | 編集中に型紙が変わりました。編集をやり直してください | draft_tool.py / messages.py / seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / messages.py / shape_sync.py | 報告 / 実行時の文 | adjusted shape not updated: {0} | 調整した形は更新していません: {0} | draft_tool.py / messages.py / shape_sync.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / messages.py / spread_ui.py | 報告 / 実行時の文 | the line is gone | 線がありません | draft_tool.py / messages.py / spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / operators.py | ボタン名 | Select Piece | ピースを選ぶ | AC9_OT_SimPickPieceUnder / AC9_OT_SimSelectPiece | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py / operators.py / properties.py / tool_tab.py | ツールチップ / ボタン名 / 実行時の文 / 画面の文 / 項目名 | Fold Angle | 折り角度 | AC9_OT_SimSetFold / AC9_PT_ToolSeam / Scene.ac9_iline_fold_angle / Scene.ac9_seam_fold_angle / draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py / operators.py / ui.py | ボタン名 / 画面の文 / 項目名 | Units | 単位 | AC9_OT_SimImportSVG.units / AC9_OT_SimSetUnits / AC9_PT_SimMain / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / piece_hide.py / placement.py | 押せない理由 / 画面の文 | Select a piece first | 先にピースを選んでください | draft_tool.py / piece_hide.py / placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / placement.py | 選択肢 | Front / Back | 前後 | AC9_OT_SimMirrorCopy.plane / AC9_OT_SimPair.plane / AC9_OT_SimPairPlane.plane | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / placement.py | 選択肢 | Left / Right | 左右 | AC9_OT_SimMirrorCopy.plane / AC9_OT_SimPair.plane / AC9_OT_SimPairPlane.plane | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / placement.py | ボタン名 / 項目名 | Mirror Plane | ミラー面 | AC9_OT_SimMirrorCopy.plane / AC9_OT_SimPair.plane / AC9_OT_SimPairPlane / AC9_OT_SimPairPlane.plane | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / placement.py | 報告 / 画面の文 | placed object not made again ({0}): place the piece again | 配置済みオブジェクトを作り直せませんでした（{0}）: ピースを置き直してください | draft_tool.py / placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / properties.py | ツールチップ / 項目名 | Direction | 方向 | AC9_OT_SimPatternScale.axis / Scene.ac9_iline_fold_dir / Scene.ac9_seam_fold_dir / WindowManager.ac9_tape_plane | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py / properties.py | ツールチップ | Distance over which the fold angle fades to zero at an internal endpoint; 0 keeps a constant angle. Simulation only | ピースの内側で止まる線の端に向かって、折り角度を 0 まで弱めていく長さ。0 なら角度は一定。シミュレーションだけに効きます | Scene.ac9_iline_end_taper / draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py / properties.py | ツールチップ | Fold angle on the picked internal line: + mountain, - valley, seen from the pattern's face; 0 = no fold | 選択した内部線の折り角度: 布の表から見て + は山折り、- は谷折り、0 = 折りなし | Scene.ac9_iline_fold / draft_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py / properties.py | ツールチップ | How far the picked internal line folds, 0 = no fold (Mountain / Valley and the side that turns below it) | 選んだ内部線を折る角度。0 で折らない（山折り・谷折りと倒す側は下の欄で） | Scene.ac9_iline_fold_angle / draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | draft_tool.py / properties.py | ツールチップ | Rest length along the picked internal line (10 mm each side of it), as a share of the pattern's (75 = shortened to 75 %; 100 = not elastic) | 選んだ内部線に沿った長さ（線の両側 10 mm）を、型紙の何 % に縮めるか（75 = 75 % に縮む、100 = ゴムなし） | Scene.ac9_iline_elastic / draft_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | draft_tool.py / properties.py / tool_tab.py | ツールチップ / 実行時の文 / 画面の文 | Elastic | ゴム | Scene.ac9_iline_elastic / draft_tool.py / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / properties.py / tool_tab.py | ツールチップ / ボタン名 / 実行時の文 / 画面の文 | Symmetric Edit | 対称編集 | AC9_OT_SimSymmetricEdit / WindowManager.ac9_draw_symmetric / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / seam_edit_tool.py | 画面の文 | NOT ALLOWED: {0} | できません: {0} | draft_tool.py / seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / seam_edit_tool.py | ボタン名 | Pick Seam | 縫い目を選ぶ | AC9_OT_SimPickSeam / AC9_OT_SimSeamListPick | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / seam_tool.py | 画面の文 | length {0} | 長さ {0} | draft_tool.py / seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / spread_ui.py | 選択肢 | End | 終点 | AC9_OT_SimMatchLength.end / AC9_OT_SimSpread.hinge | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / spread_ui.py | 選択肢 | Start | 始点 | AC9_OT_SimMatchLength.end / AC9_OT_SimSpread.hinge | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / tool_tab.py | ボタン名 / 実行時の文 | Delete Piece | ピースを削除 | AC9_OT_SimDeletePiece / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / tool_tab.py | ボタン名 / 実行時の文 | Duplicate | 複製 | AC9_OT_SimDuplicatePieces / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | draft_tool.py / tool_tab.py | ボタン名 / 実行時の文 | Join Lines | 線を結合 | AC9_OT_SimJoinInternal / tool_tab.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
|  | draft_tool.py / tool_tab.py | 画面の文 | Keep {0} | {0} を残す | draft_tool.py / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 | 2026-12-02 |  |  |
| 引き継ぎ | draft_tool.py / tool_tab.py | ボタン名 / 実行時の文 | Mirror Copy | ミラーコピー | AC9_OT_SimMirrorCopy / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | draft_tool.py / tool_tab.py | ボタン名 / 実行時の文 | Numeric Input | 数値入力 | AC9_OT_SimSetGap / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / tool_tab.py | ボタン名 / 実行時の文 | Parallel Line | 平行な線 | AC9_OT_SimParallelLine / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / tool_tab.py | ボタン名 / 実行時の文 | Smooth Corner | 角をなめらかに | AC9_OT_SimCornerSmooth / AC9_OT_SimIPointSmooth / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / tool_tab.py | ボタン名 / 画面の文 | State | 状態 | AC9_MT_SimContextState / AC9_PT_ToolPiece / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / tool_tab.py | ボタン名 / 実行時の文 / 画面の文 | Symmetrize | 対称にそろえる | AC9_OT_SimSymmetrize / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / tool_tab.py | ボタン名 | Update 3D | 3D を更新 | AC9_OT_SimSync3D / AC9_PT_ToolRun | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / toolbar.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Draw Piece | ピースを描く | AC9_OT_SimDrawPiece / AC9_WT_DrawPiece / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / toolbar.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Internal Line | 内部線 | AC9_OT_SimDrawLine / AC9_WT_DrawLine / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Edit Pieces | ピース編集 | AC9_OT_SimEditPatternTool / AC9_OT_SimPatternEdit / AC9_PT_SimDraft / AC9_WT_EditPattern / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / ui.py | ボタン名 | Export DXF | DXF を書き出す | AC9_OT_SimExportDXF / AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / ui.py | 実行時の文 / 画面の文 | Flat | 折りなし | draft_tool.py / ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / ui.py | ボタン名 | Import DXF | DXF を読み込む | AC9_OT_SimImportDXF / AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / ui.py | ボタン名 | Import SVG | SVG を読み込む | AC9_OT_SimImportSVG / AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / ui.py | ボタン名 | New Garment | 衣服を新規作成 | AC9_OT_SimNewPattern / AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | draft_tool.py / ui.py | ボタン名 / 画面の文 | Restore Pieces | ピースを復元 | AC9_OT_SimRestorePieces / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | draft_tool.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Whole Pieces | ピース全体 | AC9_PT_SimDraft / AC9_WT_TransformPattern / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | draft_tool.py / walk_ui.py | 押せない理由 / 画面の文 | Select a seam first | 先に縫い目を選んでください | draft_tool.py / walk_ui.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | dress.py | 画面の文 | (stopped by you) | （途中で停止） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 画面の文 | (stopped once still) | （布が静止したので終了） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | (through the pattern) | （型紙を介して） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | ({0} modifier(s) of yours on again) | （付けてあったモディファイアー {0} 個をオンに戻しました） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 画面の文 | , mesh {0:.1f} mm | 、メッシュ {0:.1f} mm | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 画面の文 | , the screen updated {0} times | 、画面の更新 {0} 回 | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | , {0} on top | 、{0} が上 | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | ; not done: {0} | 。写さなかったもの: {0} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | ; on from frame {0} (stage {1} of the last Phase Sim) | 。フレーム {0} から続きをシミュレート（前回のフェーズシムの段 {1}） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | ; seams now apart: {0} (Simulate closes them; copy the pieces sewn to it with it to keep them) | 。離れた縫い目: {0}（シミュレートで閉じます。縫い合わせた相手も一緒に選ぶと離れません） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 画面の文 | ; still moving at the end: {0} vertices (red) | 、最後まで動いていた点 {0} 個（赤） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | ; the previous result is back | 。前の結果に戻しました | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | 報告 | ; {0} modifier(s) of yours off while it runs | 。付けてあったモディファイアー {0} 個をシミュレーション中だけオフにしました | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 押せない理由 / 画面の文 | A simulation is running | シミュレーション中です | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | ボタン名 | AC9 Simulation Log | AC9 シミュレーションのログ | AC9_OT_SimLog | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | Accurate (Experimental): frame {0} ({1:.0f} s). Ctrl+drag pulls the cloth (+Alt: through cloth, Ctrl+Shift: smooth), Esc or Stop keeps it | 精密（試験中）: フレーム {0}（{1:.0f} 秒）。Ctrl+ドラッグで布を引けます（+Alt: 布をすり抜け、Ctrl+Shift: ならす）。Esc または「停止」で今の形を残します | dress.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 0.6.0 の紙 §4 で本人 OK 日本語の総点検（12/10） |
|  | dress.py | ツールチップ | After a simulation: return to the adjusted shapes as they were when it started (Part to Seam, Band on Edge and hand moves kept). With no simulation: return to the prepared shapes before Part to Seam and Band on Edge, keeping hand moves, mesh edits and folds. Selected pieces only; nothing selected returns the whole garment. Back to Placed Shape also discards hand moves | シミュレーション後: シミュレーションを始めたときの調整した形に戻します（縫い目へ寄せた形・縁に載せた形・ビューで動かした位置は残します）。シミュレーション前: 縫い目へ寄せる・縁に載せる前の形に戻します。ビューで動かした位置・頂点の編集・折りは残します。選んだピースだけ、何も選んでいないときは服全体を戻します。「配置した形に戻す」はビューで動かした位置も消します | AC9_OT_SimReset | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 報告 | Back to adjusted shape: the next Simulate run dresses from the adjusted shapes | 調整した形に戻しました: 次のシミュレートは調整した形から着装します | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | ツールチップ | Delete the folders of the older Simulate runs of this file's garments (beside the .blend and in the temporary folders). The latest run of each garment is kept, and the garments' shapes and frames do not change. Deleted at once, not to the Recycle Bin | このファイルの服の、古いシミュレートの結果フォルダーを消します（.blend の隣と一時フォルダー）。服ごとに最新の 1 回は残し、服の形とフレームは変わりません。ごみ箱を通さずすぐ消します | AC9_OT_SimCleanUp | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | ツールチップ | Delete the frames of the last Simulate run and their files: the garment keeps the shape it shows, and Simulate still goes on from it. The frames cannot be brought back (Ctrl+Z gives the shape back, not the frames) | 前回のシミュレートのフレームとそのファイルを消します。服は表示中の形のままで、シミュレートはそこから続けられます。フレームは戻せません（Ctrl+Z で戻るのは形だけです） | AC9_OT_SimDeleteCache | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 画面の文 | Delete the Simulate frames. The garment keeps the shape shown | シミュレートのフレームを削除します。服は今見えている形のまま残ります | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 / 画面の文 | done: solver {0:.0f} s, total {1:.0f} s, the last shape kept | 完了: ソルバー {0:.0f} 秒、合計 {1:.0f} 秒、最後の形を残しました | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 画面の文 | done: solver {0:.0f} s, total {1:.0f} s, {2} frames on the timeline | 完了: ソルバー {0:.0f} 秒、合計 {1:.0f} 秒、タイムラインに {2} フレーム | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | done: solver {0:.0f} s, total {1:.0f} s, {2} frames on the timeline (every 2nd frame of the {3} the stages ran) | 完了: ソルバー {0:.0f} 秒、合計 {1:.0f} 秒、タイムラインに {2} フレーム（各段で回した {3} フレームから 1 フレームおき） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | done: solver {0:.0f} s; the adjusted shapes of {1} are the result (Phase Sim starts them from it) | 完了: ソルバー {0:.0f} 秒。{1} の調整した形が結果になりました（フェーズシムはそこから始めます） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | Done: {0:.0f} s, the last shape kept | 完了: {0:.0f} 秒、最後の形を残しました | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 選択肢 | Edit Mode | 編集モード | AC9_OT_SimEditFrame.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | 報告 | End Taper not used this run on {0}: the fold there is held another way | {0} の「端で弱める」は今回のシミュレーションでは使いません: その折りは別の仕組みで保っています | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | ツールチップ | Fix it vertex by vertex | 頂点ごとに直す | AC9_OT_SimEditFrame.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | ツールチップ | Fix it with the Sculpt brushes | スカルプトのブラシで直す | AC9_OT_SimEditFrame.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | ボタン名 | Fix This Frame | このフレームを直す | AC9_OT_SimEditFrame | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | frame {0} is now the garment's shape: fix it, then Simulate (Ctrl+Z puts the frames back) | フレーム {0} が服の形になりました。直してからシミュレートを押してください（Ctrl+Z でフレームを元に戻せます） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | ツールチップ | Give the selected pieces' dressed shape to the other side of their left / right pairs, mirrored (a side grabbed into shape in Simulate, given to the other side). Select the pieces sewn to it too, so their seams stay together. Where the two sides close over each other (an Over on their seam, or buttons between them), the top one lies outside. Nothing is simulated: Simulate goes on from it. Ctrl+Z puts it back | 選んだピースの着装した形を、左右ペアの反対側へミラーで渡します（シミュレート中につかんで整えた片側を、もう片側へ）。縫い目を保つため、縫い合わせたピースも一緒に選んでください。左右が重なって閉じる所（縫い目の Over や、間のボタン）では、上になる側が外に来ます。シミュレーションはしません。シミュレートで続けます。Ctrl+Z で戻せます | AC9_OT_SimMirrorResult | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | tip / 実行時の文 | Go on from the last result: frozen pieces stay where they are, the rest drapes again | 前の結果から続けます。フリーズしたピースはその場に残し、ほかのピースをもう一度ドレープさせます | dress.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | ツールチップ | Keep the folder of every run beside the .blend. Off: only the latest run of each garment is kept, the older runs' folders are deleted. The .blend holds the result either way; a deleted folder only takes its frames with it | .blendの隣にすべての結果のフォルダーを残します。オフ: 服ごとに最新の結果だけを残し、古い結果のフォルダーは消します。結果はどちらでも.blendの中にあり、消えるのはそのフォルダーの途中経過だけです | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 画面の文 | Layer has no effect on {0}: all {1} of its vertices are next to a seam joining it to another layer (there the usual contact holds) | {0} のレイヤーは効きません: {1} 点すべてが、別のレイヤーのピースとつなぐ縫い目の近くにあります（そこでは通常の衝突になります） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 画面の文 | Layer reaches {1} of {2} vertices of {0}: the rest are next to a seam joining it to another layer (there the usual contact holds) | {0} のレイヤーが効くのは {2} 点のうち {1} 点だけです: 残りは、別のレイヤーのピースとつなぐ縫い目の近くにあります（そこでは通常の衝突になります） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | Local Sim did not start: select the pieces to simulate first | ローカルシムを始めませんでした: 先にシミュレートするピースを選んでください | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | Local Sim: frame {0} ({1:.0f} s). Ctrl+drag pulls the cloth (+Alt: through cloth, Ctrl+Shift: smooth), Esc or Stop keeps it | ローカルシム: フレーム {0}（{1:.0f} 秒）。Ctrl+ドラッグで布を引けます（+Alt で布をすり抜け、Ctrl+Shift でならす）。Esc または停止で今の状態を残します | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | ツールチップ | Make the frame on screen the garment's shape and go into Sculpt Mode (or Edit Mode) to fix it by hand; Simulate then goes on from it. Ctrl+Z puts the frames back | 画面に出ているフレームを服の形にして、スカルプトモード（または編集モード）に入り、Blender のモデリング機能で直せるようにします。直した形からシミュレートで続けます。Ctrl+Z でフレームに戻ります | AC9_OT_SimEditFrame | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 画面の文 | Merge Fold: {0} {1} does not divide the piece, both layers simulated | 1 枚にまとめる: {0} の {1} はピースを分けないため、2 層でシミュレートします | dress.py | 2026-12-01 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 | one layer: {0} {1} does not divide the piece, both layers simulated | 名前の変更「1 枚にまとめる」（12/15 本人） |
|  | dress.py | 画面の文 | Merge Fold: {0} {1} overlaps another line set to Merge Fold, both layers simulated | 1 枚にまとめる: {0} の {1} は「1 枚にまとめる」にした別の線と重なるため、2 層でシミュレートします | dress.py | 2026-12-01 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 | one layer: {0} {1} overlaps another line set to one layer, both layers simulated | 名前の変更「1 枚にまとめる」（12/15 本人） |
|  | dress.py | 画面の文 | Merge Fold: {0} {1}: the seams closing the fold show {2:.0f} mm open at {3:g} degrees | 1 枚にまとめる: {0} の {1}: 折りを閉じる縫い目が {3:g}° で {2:.0f} mm 開いて見えます | dress.py | 2026-12-01 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 | one layer: {0} {1}: the seams closing the fold show {2:.0f} mm open at {3:g} degrees | 名前の変更「1 枚にまとめる」（12/15 本人） |
|  | dress.py | 画面の文 | Merge Fold: {0} {1}: the side taken out holds the fold of {2}, which follows it | 1 枚にまとめる: {0} の {1}: 外した側に {2} の折りがあり、それも付いていきます | dress.py | 2026-12-01 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 | one layer: {0} {1}: the side taken out holds the fold of {2}, which follows it | 名前の変更「1 枚にまとめる」（12/15 本人） |
|  | dress.py | 画面の文 | Merge Fold: {0} {1}: the side taken out is {2:.1f} mm wider than the side kept | 1 枚にまとめる: {0} の {1}: 外した側が残す側より {2:.1f} mm 広い | dress.py | 2026-12-01 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 | one layer: {0} {1}: the side taken out is {2:.1f} mm wider than the side kept | 名前の変更「1 枚にまとめる」（12/15 本人） |
|  | dress.py | 画面の文 | Merge Fold: {0} {1}: {2} stitch(es) of the side taken out move to the side kept | 1 枚にまとめる: {0} の {1}: 外した側の縫い目の目 {2} 個を残す側へ移します | dress.py | 2026-12-01 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 | one layer: {0} {1}: {2} stitch(es) of the side taken out move to the side kept | 名前の変更「1 枚にまとめる」（12/15 本人） |
|  | dress.py | ボタン名 | Mirror 3D to Pair | 形をペアへミラー | AC9_OT_SimMirrorResult | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | Mirrored {0}: Simulate goes on from it | {0} をミラーで写しました。シミュレートはここから続きます | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | 報告 | No frame was written | フレームが書き出されませんでした | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 押せない理由 / 画面の文 | No frames: Simulate with {0} on | フレームがありません: 「{0}」をオンにしてシミュレートしてください | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 画面の文 | No log yet (Simulate writes it) | ログはまだありません（シミュレートで書き込まれます） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | No new frame for {0:.0f} s after frame {1}: the solver may be stuck. Stop ends it | フレーム {1} のあと {0:.0f} 秒進んでいません。ソルバーが止まっている可能性があります。停止で終了できます | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | No NVIDIA GPU could be used: the NVIDIA driver is missing or too old for this add-on. Install or update the NVIDIA driver and try again (details: {0}) | NVIDIA の GPU を使えませんでした。NVIDIA ドライバーが入っていないか、このアドオンには古すぎます。NVIDIA ドライバーを入れるか更新してから、もう一度お試しください（詳細: {0}） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py | 押せない理由 | not simulated yet (or hidden / Off): a placed pair already follows as a mirror image, moving one moves the other. This copies a simulated side's shape to its pair | まだシミュレーションしていません（または隠す・Off）。調整した形のペアは自動でミラーになっていて、片側を動かすと反対側も動きます。このボタンは、シミュレーション後の片側の形を反対側へ写します | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | 押せない理由 / 画面の文 | Nothing to go back from: no simulated garment or placed piece | 戻す元がありません: シミュレートした服も置いたピースもありません | dress.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | dress.py | 報告 | Nothing to go on from: no dressed garment | 続ける元がありません: 着装した服がありません | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | Nothing to go on from: this garment has no finished result | 続ける元がありません: この服には完了した結果がありません | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | ツールチップ | On: every frame from the start of a Simulate run until you stop it stays on the timeline to play back (the longer it runs, the more disk it takes). Off: only the shape when it stops is kept. A run that fails keeps its frames either way, to show where it went wrong. For this computer, not per file | オン: シミュレートを始めてから止めるまでの全フレームをタイムラインに残し、再生できます（長く回すほどディスクを使います）。オフ: 止めたときの形だけを残します。失敗したシミュレーションは、どこで崩れたかを見るため、どちらでもフレームを残します。ファイルごとではなく、このパソコンの設定です | dress.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | ボタン名 | Open Timing Logs | 計測ログを開く | AC9_OT_OpenLatencyLogs | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | dress.py | ツールチップ | Path to the Python executable in the environment with Newton and Warp (CUDA: upstream warp-lang; HIP: AMD Warp). Empty: the checkout's .venv/cuda or .venv/hip | Newton と Warp が入った環境の Python 実行ファイルのパス（CUDA: 本家の warp-lang、HIP: AMD Warp）。空: チェックアウトの .venv/cuda か .venv/hip | dress.py | 2026-12-22 | 2026-12-22 | 未公開 | 未公開 |  |  |  |
|  | dress.py | 押せない理由 / 画面の文 | Pieces on the body's guides need the body and its guides (Body) | ボディのガイドに置いたピースには、ボディとそのガイドが要ります（ボディ） | dress.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ | dress.py | 報告 | prepared in {0} s ({1}, {2} verts) | 準備 {0} 秒（{1}、頂点 {2}） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | Prepared; display refresh failed: {0} | 準備はできました。表示の更新に失敗しました: {0} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | Prepared; result cleanup failed: {0} | 準備はできました。結果の片付けに失敗しました: {0} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | 報告 | Preparing has not moved for {0:.0f} s: the solver may be stuck. Stop ends it | 準備が {0:.0f} 秒進んでいません。ソルバーが止まっている可能性があります。停止で終了できます | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | Preparing the garment... | 服を準備しています... | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | ツールチップ | python.exe of an environment with newton and warp-lang (development setup; empty: the release's bundled ones in Blender's own Python) | newton と warp-lang が入った環境の python.exe（開発用の設定。空欄: Blender 自身の Python に同梱された配布版を使用） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | ツールチップ | Record local operation durations, stalls, 3D clicks and solver steps for troubleshooting; no automatic upload. Logs older than 7 days are deleted | 調査用に処理時間・応答停止・3D のクリック・ソルバーの計算経過をこの PC に記録します。自動送信はしません。7 日を過ぎたログは削除します | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | dress.py | 画面の文 | Run anomaly candidate: stage {0}, frame {1}: {2} {3} | シミュレーション中の異常候補: 段階{0}、フレーム{1}: {2} {3} | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 場所変更 | dress.py | 実行時の文 | Run anomaly recording: off | シミュレーション中の異常の記録: オフ | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | Saved simulation state resumed | 保存したシミュレーションの状態から再開しました | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 選択肢 | Sculpt | スカルプト | AC9_OT_SimEditFrame.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | 報告 | Seam fold on {0}: takes effect at the next run (this run began without it) | 縫い目 {0} の折り: 次のシミュレーションから効きます（今回のシミュレーションは折らずに始めたため） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 押せない理由 / 画面の文 | Select a piece of a left / right pair (both of a pair: click the side to copy last) | 左右ペアのピースを選んでください（両方を選ぶときは、写す元の側を最後にクリック） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 押せない理由 / 画面の文 | Select a simulated piece of a left / right pair | シミュレーション済みの左右ペアのピースを選んでください | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | tip / 実行時の文 | Sew and dress: mesh the pattern, lay the placed pieces round the avatar and run the Newton solver (Esc to stop) | 縫い合わせて着装します。型紙をメッシュにし、配置したピースをアバターのまわりに置いて Newton ソルバーで実行します（Esc で停止） | dress.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | ツールチップ | Sew and simulate: mesh the pattern, lay the placed pieces round the avatar and run the Newton solver (Esc to stop) | 縫ってシミュレートします。型紙をメッシュ化し、配置済みのピースをアバターのまわりに置いて、Newton ソルバーを実行します（Esc で停止） | AC9_OT_SimDress | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | Shape saved; Simulate restarts with new history | 形を保存しました。シミュレートは新しい履歴から始め直します | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | ツールチップ | Show the features still being tried: Phase Sim, how a seam is pulled, the pieces' Layer, the pieces' roles and the garment buttons | 試験中の機能を表示します: フェーズシム、縫い目の引き寄せ方、ピースのレイヤー、ピースの役割、服のボタン | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | ツールチップ | Show the how-to lines in the panels (what to press next) | パネルの操作の説明（次に押すもの）を表示します | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | ツールチップ | Show the simulation log of the last Simulate run: the mesh of each stage, a shape carried from another mesh, the stages and the result (also in the Text AC9_ClothSim_Log and the job's log.jsonl) | 前回のシミュレートのログを表示します。各段のメッシュ、別のメッシュから写した形、段と結果を確認できます（テキスト AC9_ClothSim_Log とジョブの log.jsonl にもあります） | AC9_OT_SimLog | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・訳変更・場所変更 | dress.py | tip / 実行時の文 | Simulate on from the shape on screen (before a first result: from the placement, gravity on, one stage) until Esc: Ctrl+drag pulls the cloth meanwhile (with Alt held it passes through other cloth, to pull back cloth that has gone through), Ctrl+Shift+drag smooths it (presses it down and carries it along), Esc or Simulate again stops and keeps the result | 画面の形から Esc までシミュレートを続けます（まだ結果が無ければ、配置から重力ありで 1 段）。その間 Ctrl+ドラッグで布を引けます（Alt を押したままだと他の布をすり抜けるので、布を貫いてしまった布を引き戻せます）。Ctrl+Shift+ドラッグで布をならします（押さえて運びます）。Esc かもう一度シミュレートで止め、結果を残します | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | tip / 実行時の文 | Simulate only the selected pieces until Esc, without gravity: the other pieces are left out (not moved, nothing touches them), only the seams among the selected pull and their folds act. From the dressed garment the result is the garment's; before one, the adjusted shapes'. Ctrl+drag pulls the cloth (Alt held: through other cloth), Ctrl+Shift+drag smooths it (presses it down and carries it along) | 選んだピースだけを、Esc を押すまで重力なしでシミュレートします。ほかのピースはシミュレーションから外します（動かさず、ほかの布も触れません）。選んだピースどうしの縫い目だけが引き、折りが効きます。着装した服から始めると結果は服に、着装の前なら調整した形に入ります。Ctrl+ドラッグで布を引けます（Alt を押したままだと他の布をすり抜けます）。Ctrl+Shift+ドラッグで布をならします（押さえて運びます） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 報告 | Simulate runs the usual calculation: pieces on a Layer above 0 ({0}) | レイヤーが 0 より上のピースがあるため（{0}）、通常の方式でシミュレートします | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 報告 | Simulate runs the usual calculation: {0} | 通常の方式でシミュレートします: {0} | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | Simulation frames could not be read: {0} | シミュレーションのフレームを読めませんでした: {0} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | Simulation state was not saved; the shape was kept | シミュレーションの状態は保存していません。形は残しています | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | stage {0} failed (see {1}) | 段 {0} が失敗しました（{1} を見てください） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | stage {0} failed: {1} (details: {2}) | 段 {0} が失敗しました: {1}（詳細: {2}） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 画面の文 | stage {0} note: {1} seam hinges left out (the two sides started turned over 120 degrees against each other) | 段 {0} の注記: 縫い目 {1} か所の曲げを省きました（開始時に両側が 120° 以上反対を向いていたため） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 画面の文 | stage {0}/{1} ended: {2} frames in {3:.0f} s | 段 {0}/{1} 終了: {2} フレーム、{3:.0f} 秒 | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 画面の文 | stage {0}/{1}: {2} | 段 {0}/{1}: {2} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | stage {0}/{1}: {2}, frame {3} of at most {4} ({5:.0f} s). On the timeline every 2nd frame | 段 {0}/{1}: {2}、フレーム {3} / 最大 {4}（{5:.0f} 秒）。タイムラインには 1 フレームおきに入ります | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | ツールチップ | Start the simulation sooner: the solver is started ahead and waits, keeps the garment of the last Simulate run, and after a pattern edit builds the next Simulate run in the background. Uses more GPU memory, and Blender may pause briefly after an edit. Off: every run starts the solver anew (for a GPU short of memory) | シミュレーションを早く始めます。ソルバーを先に起動して待たせ、前の シミュレート の服を持っておき、型紙を直した後は次の シミュレート を裏で組んでおきます。GPU のメモリを多めに使い、編集の後に Blender が少し止まることがあります。オフ: シミュレーションのたびにソルバーを起動し直します（GPU のメモリが足りないとき） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | stopped at {0} | {0} で停止 | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | stopped before the solver started | ソルバーが始まる前に停止しました | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | stopped, but the frames were not loaded: {0} | 停止しましたが、フレームを読み込めませんでした: {0} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 / 実行時の文 / 画面の文 | stopped: {0} | 停止: {0} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | stopping... | 停止中… | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | Temporary backup cleanup failed: {0} | 一時バックアップの片付けに失敗しました: {0} | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | the garment's mesh is its shape: fix it, then Simulate | 服のメッシュがそのまま服の形です。直してから、シミュレートを押してください | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | The GPU could not prepare the simulation. This is a problem in the add-on, not in your PC: please send the folder {0} to the developers (details: {1}) | GPU でシミュレーションの準備ができませんでした。お使いの PC ではなくアドオン側の不具合です。フォルダー {0} を開発元へお送りください（詳細: {1}） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 報告 | The GPU could not prepare the simulation: the compiled-program folder {1} has characters other than English letters and digits in its path, which the NVIDIA compiler cannot open. Set the environment variable WARP_CACHE_PATH to a folder whose path has only English letters and digits, restart Blender and try again (details: {0}) | GPU でシミュレーションの準備ができませんでした。コンパイル結果の保存フォルダー {1} のパスに英数字以外の文字が含まれていて、NVIDIA のコンパイラーが開けません。環境変数 WARP_CACHE_PATH を英数字だけのパスのフォルダーにして、Blender を再起動してからもう一度お試しください（詳細: {0}） | dress.py | 2026-12-07 | 2026-12-10 | 0.6.1 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 報告 | The GPU could not prepare the simulation: the folder where Blender keeps its add-ons has characters other than English letters and digits in its path, which the NVIDIA compiler cannot open. Put a portable Blender (a folder named portable next to blender.exe) in a folder whose path has only English letters and digits, and install the add-on there (details: {0}) | GPU でシミュレーションの準備ができませんでした。Blender がアドオンを置くフォルダーのパスに英数字以外の文字が含まれていて、NVIDIA のコンパイラーが開けません。英数字だけのパスのフォルダーにポータブル版の Blender（blender.exe の隣に portable という名前のフォルダーを作る）を置き、そこへアドオンを入れてください（詳細: {0}） | dress.py | 2026-12-07 | 2026-12-10 | 0.6.1 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | The GPU could not prepare the simulation: the NVIDIA driver (CUDA {0}) is older than the CUDA {1} this add-on uses. Update the NVIDIA driver and try again (details: {2}) | GPU でシミュレーションの準備ができませんでした。NVIDIA ドライバー（CUDA {0} 相当）が、このアドオンの使う CUDA {1} より古いためです。NVIDIA ドライバーを更新してから、もう一度お試しください（詳細: {2}） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | The GPU could not prepare the simulation: the temporary folder has characters other than English letters and digits in its path, which the NVIDIA compiler cannot open. Set {1} in the add-on's Preferences to a folder whose path has only English letters and digits, and try again (details: {0}) | GPU でシミュレーションの準備ができませんでした。一時フォルダーのパスに英数字以外の文字が含まれていて、NVIDIA のコンパイラーが開けません。アドオンの設定の「{1}」を英数字だけのパスのフォルダーにして、もう一度お試しください（詳細: {0}） | dress.py | 2026-12-07 | 2026-12-10 | 0.6.1 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | The GPU ran out of memory. Close other programs that use the GPU, or turn off {1} in the add-on's Preferences, or make Particle Distance larger, and try again (details: {0}) | GPU のメモリが足りなくなりました。GPU を使うほかのソフトを閉じるか、アドオンの設定で「{1}」を切るか、粒子間隔を大きくして、もう一度押してください（詳細: {0}） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | The result could not be saved: {0} | 結果を保存できませんでした: {0} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | The solver process ended abnormally (code 0x{0:08X}) in stage {1}. Press again: it may run the second time. If it keeps happening, please send the folder {2} to the developers (details: {3}) | 段 {1} の途中でソルバーのプロセスが異常終了しました（コード 0x{0:08X}）。もう一度押してください。2 回目は通ることがあります。何度も起きるときは、フォルダー {2} を開発者に送ってください（詳細: {3}） | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | the start of {0} has triangles squashed flat, which the solver cannot take: put it back with Back to Placed Shape (a simulated piece: Back to Adjusted Shape first) and place it again | {0} の開始の形に、つぶれた三角形があります（ソルバーが受け取れません）。「配置した形に戻す」で戻して置き直してください（シミュレーション済みのピースは先に「調整した形に戻す」） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | 報告 | the start of {0}, carried from the last result onto the new mesh, has triangles squashed flat, which the solver cannot take: set Particle Distance back, or Reset the piece and run again | 前の結果から新しいメッシュへ写した {0} の開始の形に、つぶれた三角形があります（ソルバーが受け取れません）。粒子間隔を元に戻すか、そのピースをリセットしてからもう一度回してください | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | ツールチップ | The unit a new garment starts in, when the scene still has the default units. Pressing a unit in Setup sets it | シーンの単位が初期設定のままのとき、新しい服に使う単位です。セットアップで単位を押すと設定されます | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | Too many points for Simulate: {0} (up to {1}). Make Particle Distance coarser | シミュレートに使える点の数を超えています: {0}（上限 {1}）。粒子間隔を大きくしてください | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | ツールチップ | Use the selected objects (a garment already simulated, an accessory) as static collision objects for the next simulation, or stop using them | 選んだオブジェクト（シミュレート済みの服、付属品）を、次のシミュレーションで動かないコリジョンとして使います。または使用をやめます | AC9_OT_SimCollider | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | Waiting for the previous Newton process to end | 前のNewtonプロセスの終了を待っています | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | ツールチップ | When an action in the 3D view or the pattern view cannot be done, show why next to the cursor as well as in the status bar | 3D ビューまたは型紙ビューで操作を実行できなかった場合、その理由をステータスバーに加えてマウスカーソル付近にも表示します | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0} (frames not loaded: {1}) | {0}（フレームを読み込めませんでした: {1}） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0} did not start as shown on screen: see the log | {0} が画面の形から始まりませんでした。ログを見てください | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0} did not start: {1} | {0} を始められませんでした: {1} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | {0} follows its pair {1}: select that side | {0} はペアの {1} に付いて動きます: そちらを選んでください | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | dress.py | 報告 | {0} is frozen until the piece is sewn on: Ctrl+drag does not move it | {0} はピースが縫い付くまでフリーズしています: Ctrl+ドラッグでは動きません | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | {0} is frozen: Ctrl+drag does not move it | {0} はフリーズ中です: Ctrl+ドラッグでは動きません | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0} is frozen: Ctrl+drag does not move it (set it Active to pull it) | {0} はフリーズ中です: Ctrl+ドラッグでは動きません（引くにはアクティブにします） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0} is not in this Local Sim: Ctrl+drag does not move it | {0} はこのローカルシムに入っていません: Ctrl+ドラッグでは動きません | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0} is not touched by the cloth: Ctrl+drag does not move it | {0} は布との接触が無効です: Ctrl+ドラッグでは動きません | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0} object(s) {1} collision objects for Simulate | {0} 個のオブジェクトを、シミュレートのコリジョンとして{1} | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0} old run(s) deleted, {1:.0f} MB freed | 古い結果を {0} 件消し、{1:.0f} MB 空けました | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | dress.py | 報告 | {0}: frame {1} ({2:.0f} s). Ctrl+drag pulls the cloth (+Alt: through cloth, Ctrl+Shift: smooth), Esc or Stop keeps it | {0}: フレーム {1}（{2:.0f} 秒）。Ctrl+ドラッグで布を引けます（+Alt で布をすり抜け、Ctrl+Shift でならす）。Esc または停止で今の状態を残します | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規 | dress.py | 報告 | {0}: frame {1} ({2:.0f} s). Ctrl+drag pulls the cloth (Ctrl+Shift: smooth), Esc or Stop keeps it | {0}: フレーム {1}（{2:.0f} 秒）。Ctrl+ドラッグで布を引けます（Ctrl+Shift でならす）。Esc または停止で今の状態を残します | dress.py | 2026-12-23 | 2026-12-23 | 未公開 | 未公開 |  |  |  |
|  | dress.py | 報告 | {0}: its partners ({1}) are back where they were placed, its seams {2} apart; Part to Seam again if needed | {0}: 縫い合わせる相手（{1}）が調整した形に戻ったため、縫い目が {2} 離れています。必要なら、もう一度「縫い目へ寄せる」を押してください | dress.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | {0}: its placed object's vertices were edited, not written | {0}: 置いたオブジェクトの頂点が編集されているため、書き込みませんでした | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0}: kept as it is (its pattern changed after Part to Seam) | {0}: 今の形のままにしました（縫い目へ寄せた後に型紙が変わったため） | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py | 報告 | {0}: material points changed by {1} mm during resume | {0}: 再開時に布の位置が {1} mm ずれたため、形を前のままにしました | dress.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py | 報告 | {0}; temporary resource cleanup failed: {1} | {0}。一時データの片付けに失敗しました: {1} | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0}; the frames are kept because the run failed ({1} if not needed) | {0}。失敗したのでフレームを残しました（不要なら「{1}」） | dress.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py | 報告 | {0}{1} back to the adjusted shape (Place or G / R moves them); the next Simulate run sews {2} piece(s) on, the rest goes on | {0}{1} を調整した形に戻しました（配置または G / R で動かせます）。次のシミュレートで {2} 個のピースを縫い付け、残りは続行します | dress.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | Ctrl+drag: no cloth under the mouse | Ctrl+ドラッグ: マウスの下に布がありません | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | Ctrl+Shift+drag (smooth) needs the usual solver: AC9 Fast Live leaves it out | Ctrl+Shift+ドラッグ（ならす）は通常のシミュレートだけで使えます: AC9 Fast Live では使えません | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | Ctrl+Shift+drag: no cloth under the mouse | Ctrl+Shift+ドラッグ: マウスの下に布がありません | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py / messages.py | 報告 / 実行時の文 | Done: {0:.0f} s, {1} frames | 完了: {0:.0f} 秒、{1} フレーム | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py / messages.py | 報告 / 実行時の文 | frames deleted ({0} files), the shape shown kept | フレームを削除しました（{0} ファイル）。表示中の形は残っています | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | Invalid simulation frame rejected; the preceding valid frames are kept | 正しくないフレームを捨てました。その前の正しいフレームは残しています | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | Newton preload ended during startup; try Sim again | 開始中にNewtonの先読みが終了しました。もう一度Simを開始してください | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | No old runs to delete | 消す古い結果はありません | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | Nothing deleted | 何も消していません | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py / messages.py | 報告 / 実行時の文 | Select a piece of a left / right pair | 左右ペアのピースを選んでください | dress.py / messages.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | dress.py / messages.py | 報告 / 実行時の文 | Set the Newton Python in the add-on preferences | アドオンの設定で Newton の Python を指定してください | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | dress.py / messages.py | 報告 / 実行時の文 | stage {0} frame {1} | 段 {0} フレーム {1} | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py / messages.py | 報告 / 実行時の文 | stage {0}: {1} | 段 {0}: {1} | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | Stop the simulation (Esc) before undo | 元に戻す前にシミュレーションを止めてください（Esc） | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | stopped at {0} (shape kept) | {0} で停止（形は保持） | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | stopped before the first frame: everything is as before the press | 最初のフレームの前に停止しました: 押す前の状態に戻しました | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | The garment's mesh is not its result's: Simulate again first | 服のメッシュが結果と合いません。先にシミュレートをやり直してください | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py / messages.py | 報告 / 実行時の文 | The result's job folder is not readable: Simulate again first | 結果のフォルダーが読めません。先にシミュレートをやり直してください | dress.py / messages.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | The shape was kept, but simulation state could not be saved | 形は残しましたが、シミュレーションの状態を保存できませんでした | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / messages.py | 報告 / 実行時の文 | {0} before its first frame: everything is as before the press | {0}（最初のフレームの前）: 押す前の状態に戻しました | dress.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | dress.py / placement.py / tool_tab.py | 押せない理由 / 画面の文 | No placed shape yet (Place it) | 配置した形がまだありません（「配置」で置いてください） | dress.py / placement.py / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | dress.py / tool_tab.py | ボタン名 / 実行時の文 | Back to Adjusted Shape | 調整した形に戻す | AC9_OT_SimReset / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 | 2026-12-15 |  | Tool タブと右クリックへ（N の 3D 配置パネルから移した、DECISIONS cloth-sim-panel-roles-2026-12-11） |
| 引き継ぎ | dress.py / tool_tab.py | ボタン名 | Delete Frames | フレームを削除 | AC9_OT_SimDeleteCache / AC9_PT_ToolRun | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | dress.py / ui.py | ボタン名 / 選択肢 | Collision | コリジョン | AC9_OT_SimCollider / AC9_PT_SimLists | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | dress.py / ui.py | ボタン名 / 実行時の文 | Delete Old Runs | 古い結果を削除 | AC9_OT_SimCleanUp / ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | edit_window.py | 画面の文 | Apply | 適用 | edit_window.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | edit_window.py | 画面の文 | Cancel | キャンセル | edit_window.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | edit_window.py | 画面の文 | Invalid value | 有効な数値を入力してください | edit_window.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | export_retopo.py | ツールチップ | Make an AC9 Cloth Retopo Guide from the dressed garment (seams closed exactly, flat ShapeKey added, set as the Guide if Cloth Retopo is on) | 着装した服から AC9 Cloth Retopo のガイドを作ります（縫い目は正確に閉じ、平面のシェイプキーを追加。Cloth Retopo がオンならガイドに設定） | AC9_OT_SimExportRetopo | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | export_retopo.py | 報告 | {0}: {1} verts; seams closed (were up to {2} apart) | {0}: 頂点 {1} 個。縫い目を閉じました（最大 {2} 離れていました） | export_retopo.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | export_retopo.py / measure_tool.py | 押せない理由 / 画面の文 | Simulate the garment first | 先に服をシミュレートしてください | export_retopo.py / measure_tool.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ・場所変更 | export_retopo.py / messages.py | 報告 / 実行時の文 | ; set as the Cloth Retopo Guide | 。Cloth Retopo の Guide に設定しました | export_retopo.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | export_retopo.py / ui.py | ボタン名 | To AC9 Cloth Retopo | AC9 Cloth Retopo へ渡す | AC9_OT_SimExportRetopo / AC9_PT_SimMain / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | garment_view.py | ボタン名 | Check Start Shapes | 開始の形を点検 | AC9_OT_CheckShapes | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | garment_view.py | ツールチップ | Compare unowned garment results with their saved patterns again; only a unique verified match is linked | どの型紙のものか分からない着装の結果を、保存時の型紙と照合し、1 つに確かめられたものだけ結び付けます | AC9_OT_RecheckGarmentOwner | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | garment_view.py | 報告 | Garment ownership checked; {0} result(s) linked | 照合しました。着装の結果 {0} 件を型紙に結び付けました | garment_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | garment_view.py | ツールチップ | Make the garment as shown the start of the next run: its saved run folder describes another shape (the file was saved while a run was going) | 表示中の服を次のシミュレーションの始まりにします。保存された結果のフォルダーが別の形を指しています（シミュレーション中にファイルを保存したとき） | AC9_OT_UseShownGarment | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | garment_view.py | 報告 | Ownership is still unclear for {0} garment result(s) | 着装の結果 {0} 件は、どの型紙のものか分かりません | garment_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | garment_view.py | ボタン名 | Recheck Garment Ownership | 着装した服と型紙を照合 | AC9_OT_RecheckGarmentOwner | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | garment_view.py | 画面の文 | The saved run does not match the garment shown | 保存された結果が表示中の服と合いません | garment_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | garment_view.py | ボタン名 | Use the Shown Garment | 表示中の服を使う | AC9_OT_UseShownGarment | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | garment_view.py / messages.py | 報告 / 実行時の文 / 画面の文 | The next run starts from the garment as shown | 次のシミュレーションは表示中の服から始まります | garment_view.py / messages.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | guide_add.py | ツールチップ | Add a guide along the bones selected on the Body's armature (one side: the other side is found by name or place). Each connected run of bones gives one cylinder, as thick as the Body round it | ボディのアーマチュアで選んだボーンに沿ってガイドを追加します（片側だけ選びます。反対側は名前か位置で見つけます）。つながったボーンの並び 1 つが円柱 1 本になり、太さはその周りのボディから測ります | AC9_OT_SimAddGuideBones | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | ツールチップ | Add a guide between two points clicked on the Body (a shoulder and a wrist): it goes through the Body's middle there, as thick as the Body round it, and on the other side too. It follows the Body when it is posed: Detect measures it again | ボディの上でクリックした 2 点（肩と手首など）の間にガイドを追加します。その間のボディの真ん中を通り、太さは周りのボディから測ります。反対側にも作ります。ボディのポーズを変えたら「検出」で測り直します | AC9_OT_SimAddGuidePoints | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | guide_add.py | ボタン名 | Add from 2 Points | 2 点で追加 | AC9_OT_SimAddGuidePoints | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | guide_add.py | 次の一手 | Add from 2 Points: click on the Body in the 3D view | 2 点で追加: 3D ビューでボディをクリック | guide_add.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | guide_add.py | 次の一手 | Add from 2 Points: click on the Body where the guide starts (a shoulder) Esc / right-click: cancel | 2 点で追加: ボディの上のガイドの始まり（肩など）をクリック Esc / 右クリック: キャンセル | guide_add.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 | Add from 2 Points: click where the guide starts on the Body (a shoulder) Esc / right-click: cancel | 日本語の総点検（12/10） |
|  | guide_add.py | 次の一手 | Add from 2 Points: now click where it ends (a wrist) Backspace: back Esc / right-click: cancel | 2 点で追加: 次に終わり（手首など）をクリック Backspace: 1 つ戻す Esc / 右クリック: キャンセル | guide_add.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 | Add from 2 Points: click where it ends (a wrist) Backspace: back Esc / right-click: cancel | 日本語の総点検（12/10） |
|  | guide_add.py | ボタン名 | Add from Bones | ボーンから追加 | AC9_OT_SimAddGuideBones | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 項目名 | All Guides | すべてのガイド | AC9_OT_SimRemoveGuide.every | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_add.py | 報告 | Click two points on the Body | ボディの上で 2 点をクリックしてください | guide_add.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | guide_add.py | 項目名 | Guide | ガイド | AC9_OT_SimRemoveGuide.guide | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 | Guide {0} added at the 3D cursor: Edit Guides to move it | ガイド {0} を 3D カーソルの位置に追加しました。「ガイドを編集」で移動できます | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 | Guides added: {0} | ガイドを追加しました: {0} | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | ツールチップ | Make a new guide: an upright cylinder standing on the 3D cursor, to move and scale with Edit Guides. It does not belong to the Body, so pieces can be placed round it with no body (a bag) | 新しいガイドを作ります。3D カーソルの上に立つ縦向きの円柱で、「ガイドを編集」で移動・拡大縮小できます。ボディには属さないので、ボディが無くてもピースを周りに配置できます（バッグなど） | AC9_OT_SimAddGuideCursor | 2026-12-09 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 | Add a guide at the 3D cursor: an upright cylinder to move and scale with Edit Guides. It does not belong to the Body, so pieces can be placed round it with no body (a bag) |  |
|  | guide_add.py | ボタン名 | New Guide | ガイドを作成 | AC9_OT_SimAddGuideCursor | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_add.py | 報告 | No part of the Body goes round between these points | この 2 点の間にボディがありません | guide_add.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | guide_add.py | 報告 | Pieces are placed round {0}: {1}. Unplace them or place them round another guide first | {0} の周りにピースが配置されています: {1}。先に未配置に戻すか、別のガイドに配置してください | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | ツールチップ | Remove a guide and its left / right partner, the six found on the Body too (Rebuild Auto Guides makes those again). Not while pieces are placed round them | ガイドを左右のペアごと削除します。ボディで見つけた 6 本も削除できます（自動のガイドを作り直すと戻ります）。周りにピースが配置されている間は削除できません | AC9_OT_SimRemoveGuide | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_add.py | ツールチップ | Remove every guide (those pieces are placed round stay) | すべてのガイドを削除します（ピースが配置されているガイドは残ります） | AC9_OT_SimRemoveGuide.every / guide_add.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_add.py | 報告 / 押せない理由 / 画面の文 | Select the bones of one side in Pose Mode first | 先にポーズモードで片側のボーンを選んでください | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 / 押せない理由 / 画面の文 | Set the Body first | 先にボディを設定してください | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 | The Body goes round only part of the way between the points | 2 点の間の一部にしかボディがありません | guide_add.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | guide_add.py | 報告 | The body has more than one Armature modifier | ボディにアーマチュアモディファイアーが 2 つ以上あります | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 | The body has no armature | ボディにアーマチュアがありません | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 | The other side of the Body is not there; one guide made | 反対側にボディが無いため、片側だけ作りました | guide_add.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | guide_add.py | 報告 | {0} is a name the add-on uses; another was given | {0} はアドオンが使う名前のため、別の名前にしました | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 | {0}: bent {1} degrees; one straight guide lies off it. Choose one bone at a time for short pieces, or straighten the pose before placing a long one | {0}: {1} 度曲がっているため、まっすぐなガイド 1 本ではずれます。短いピースにはボーンを 1 本ずつ選ぶか、長いピースは姿勢をまっすぐにしてから配置してください | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 | {0}: no part of the Body goes round these bones (a separate mesh?) | {0}: このボーンの周りにボディがありません（別のメッシュですか？） | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 | {0}: the Body goes round only part of these bones | {0}: このボーンの一部にしかボディがありません | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_add.py | 報告 | {0}: the other side was not found; one guide made | {0}: 反対側が見つからないため、片側だけ作りました | guide_add.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
| 場所変更 | guide_add.py / guide_edit.py | 報告 | Guide {0} removed | ガイド {0} を削除しました | guide_add.py / guide_edit.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 |  |  |  |
|  | guide_add.py / guide_edit.py | 報告 | No guide {0} | ガイド {0} はありません | guide_add.py / guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 場所変更 | guide_add.py / guide_edit.py | ボタン名 | Remove Guide | ガイドを削除 | AC9_OT_SimGuideRemovePicked / AC9_OT_SimRemoveGuide | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 |  |  |  |
|  | guide_add.py / messages.py | 報告 / 実行時の文 | No guide made | ガイドを作れませんでした | guide_add.py / messages.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
|  | guide_edit.py | ツールチップ | Add a copy of the picked guide (a left / right pair: of both) in front of it, to move into place | 選んだガイドの写しを前に足します（左右のペアはペアごと）。そこから動かして使います | AC9_OT_SimGuideDuplicate | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | ツールチップ | Add the picked guide's mirror image on the other side of the body as its partner (named _L / _R); the two then move together with L/R together on | 選んだガイドのミラー像をボディの反対側に足し、ペアにします（名前に _L・_R が付きます）。左右の連動がオンなら一緒に動きます | AC9_OT_SimGuideMakePair | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | ボタン名 | Box | 箱 | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | ボタン名 | Cylinder | 円柱 | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | ボタン名 | Duplicate Guide | ガイドを複製 | AC9_OT_SimGuideDuplicate | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | ツールチップ | Edit the placement guides by hand: click a cylinder to pick it (orange), move and turn it with the gizmo, set its thickness and length in the Tool tab. With Mirror on, a left / right pair follows as its mirror image (light orange). Done puts the adjusted shapes back on the new guides | 配置ガイドを手で直します。円柱をクリックすると選ばれ（オレンジ）、ギズモで移動・回転できます。太さと長さは Tool タブで入力します。ミラーがオンなら、左右のペアがミラー像として付いて来ます（薄いオレンジ）。完了で、調整した形を新しいガイドの上に作り直します | AC9_OT_SimEditGuides | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | ボタン名 | Guide Shape | ガイドの形 | AC9_OT_SimGuideSetShape | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 報告 | Guide {0} duplicated: {1} | ガイド {0} を複製しました: {1} | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | ボタン名 | Make a Pair | ペアを作る | AC9_OT_SimGuideMakePair | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | ツールチップ | Make the picked guide (and its partner) a cylinder, which pieces wrap round, or a box, each of whose faces is a floor a piece is laid flat on (its face out; with Inside, in) | 選んだガイド（とペア）を円柱か箱にします。円柱にはピースを巻き付けます。箱は各面が床で、ピースを平らに置きます（表は外向き。内側がオンなら内向き） | AC9_OT_SimGuideSetShape | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 | Make the picked guide (and its partner) a cylinder, which pieces wrap round, or a box, each of whose faces is a floor a piece is laid flat on (the walls face out, the bottom up) |  |
|  | guide_edit.py | 報告 | Pair made: {0} | ペアを作りました: {0} | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 報告 | Pieces are wrapped round {0}: {1}. A box is not wrapped round: place them elsewhere first | {0} にピースが巻き付けてあります: {1}。箱には巻き付けられないため、先に別の場所へ配置してください | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | ツールチップ | Remove the picked guide and its left / right partner (the six found on the Body too: Rebuild Auto Guides makes those again). Not while pieces are placed round them | 選んだガイドを左右のペアごと削除します（ボディで見つけた 6 本も。自動のガイドを作り直すと戻ります）。周りにピースが配置されている間は削除できません | AC9_OT_SimGuideRemovePicked | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 画面の文 | Shape | 形 | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 報告 | The six found on the Body keep their names | ボディで見つけた 6 本の名前は変えられません | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 報告 | The six found on the Body stay cylinders | ボディで見つけた 6 本は円柱のままです | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 画面の文 | {0} (found on the Body) | {0}（ボディで見つけたもの） | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 報告 | {0} already has a partner | {0} にはもうペアがあります | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 報告 | {0} cannot be a guide's name ({1}) | {0} はガイドの名前にできません（{1}） | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 画面の文 | {0} guides picked | ガイド {0} 本を選択中 | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py | 報告 | {0} guides: click one to pick it, move it with the gizmo, then Done | ガイド {0} 本: クリックで選び、ギズモで動かし、最後に完了 | guide_edit.py | 2026-12-01 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 | {0} guides to move: G / R / S, then Done |  |
|  | guide_edit.py | 報告 | {0} lies on the center: its mirror image is itself | {0} は中心の上にあるため、ミラー像は自分自身です | guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ・訳変更・場所変更 | guide_edit.py / messages.py | 報告 / 実行時の文 | ; adjusted shapes made again on them | 。調整した形をその上に作り直しました | guide_edit.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | guide_edit.py / messages.py | 報告 / 実行時の文 | Guides written | ガイドを書き込みました | guide_edit.py / messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | guide_edit.py / properties.py | ツールチップ | How long the guide is, from its root (a pair) or its middle (the others) | ガイドの長さ。左右のペアは付け根から、ほかは真ん中から伸び縮みします | Scene.ac9_guide_length / guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py / properties.py | ツールチップ | How thick the guide is: its radius | ガイドの太さ（半径） | Scene.ac9_guide_radius / guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py / properties.py | ツールチップ | The box's depth (along its own y) | 箱の奥行き（箱自身の Y 方向） | Scene.ac9_guide_depth / guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py / properties.py | ツールチップ | The box's width (along its own x) | 箱の幅（箱自身の X 方向） | Scene.ac9_guide_width / guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py / properties.py | ツールチップ | The guide's name (a left / right pair: the name both share, _L and _R added) | ガイドの名前（左右のペアは共通の名前に _L・_R が付きます） | Scene.ac9_guide_name / guide_edit.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | guide_edit.py / ui.py | ボタン名 | Edit Guides | ガイドを編集 | AC9_OT_SimEditGuides / AC9_PT_SimBody | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 | 2026-12-10 |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Canvas | キャンバス | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Chiffon | シフォン | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Cotton Jersey | 綿天竺 | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Cotton Poplin | 綿ポプリン | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Denim | デニム | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | French Terry | 裏毛（スウェット） | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Leather | 革 | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Nylon Taffeta | ナイロンタフタ | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Rib Knit | リブニット | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Satin | サテン | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Synthetic Leather | 合成皮革 | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | i18n.py | 実行時の文 | Wool Suiting | ウールのスーツ地 | i18n.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | job_archive.py | 報告 | The result is kept locally; saving beside the blend failed: {0} | 結果はこの PC の作業フォルダーに残っています。.blend の隣への保存に失敗しました: {0} | job_archive.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | latency_trace.py | 画面の文 | Local timing logs; no automatic upload | このPCに記録します。自動送信はしません | latency_trace.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | latency_trace.py | 画面の文 | Timing log write failed | 計測ログを書き込めませんでした | latency_trace.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | live_key.py | 画面の文 | Hotkeys are set when Blender runs with its window | ショートカットキーは Blender を画面ありで起動したときに設定されます | live_key.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | live_key.py | ボタン名 | Simulate (Start / Stop) | シミュレート（開始・停止） | AC9_OT_LivePlayKey | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 英語変更 | manual_links.py | ボタン名 | AC9 Cloth Sim Docs | AC9 Cloth Sim のドキュメント | AC9_OT_OpenDocs | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  | AC9 Cloth Sim Manual |  |
| 新規 | manual_links.py | ボタン名 | Open AI Notes Folder | AI 向けの説明のフォルダを開く | AC9_OT_OpenAINotes | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 英語変更 | manual_links.py | ツールチップ | Open the docs in the web browser (on a panel's header, the page for that panel) | ドキュメントをブラウザで開きます（パネルの見出しのボタンは、そのパネルのページを開きます） | AC9_OT_OpenDocs | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  | Open the manual in the web browser (on a panel's header, the page for that panel) |  |
| 新規 | manual_links.py | ツールチップ | Open the folder of notes for AI assistants. Give a local AI the folder's path, or drag README.md into an AI chat in the web browser | AI 向けの説明のフォルダを開きます。手元の AI にはフォルダのパスを渡し、ブラウザの AI チャットには README.md をドラッグします | AC9_OT_OpenAINotes | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | measure_edit.py | 画面の文 | Along {0} / straight {1} | 沿って {0} / 直線 {1} | measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_edit.py | ボタン名 | Back to Its Level | 元の位置に戻す | measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_edit.py | ツールチップ | Copy the picked tape to the mirror position on the other side of the body (the copy is a tape of its own) | 選択したテープを、ボディの反対側のミラー位置にコピーします（コピーは独立したテープになります） | AC9_OT_MeasureMirror | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_edit.py | ボタン名 | Delete Measurement | 採寸を削除 | AC9_OT_MeasureDelete | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_edit.py | ツールチップ | Delete the picked tape or pattern length; a measured line goes back to where Measure Body puts it | 選んだテープまたは型紙の長さを削除します。採寸の線は、「ボディを採寸」で置かれる位置に戻ります | AC9_OT_MeasureDelete | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | measure_edit.py | 画面の文 | Measure Body (Measure panel), or lay a tape | 「ボディを採寸」（採寸パネル）を押すか、テープを引いてください | measure_edit.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_edit.py | ボタン名 | Mirror | ミラー | AC9_OT_MeasureMirror | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_edit.py | 画面の文 | Moved {0} (Edit Measure) | {0} 動かしました（採寸編集） | measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | measure_edit.py | ボタン名 | Ring Direction | 輪の向き | AC9_OT_TapePlane | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_edit.py | 押せない理由 / 画面の文 | Select a measurement first | 先に採寸を選んでください | measure_edit.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ | measure_edit.py | ボタン名 | Select Measurement | 採寸を選ぶ | AC9_OT_MeasureSelect | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_edit.py | 画面の文 | Tape Around: {0} click: keep, Tab: direction, Ctrl+wheel: tilt ({1:+.0f} deg) | 一周テープ: {0} クリック: 確定、Tab: 向き、Ctrl+ホイール: 傾き ({1:+.0f}°) | measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_edit.py | 実行時の文 / 画面の文 | Target: {0} | 目標: {0} | measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_edit.py | 画面の文 | Taut {0} / through {1} | 張って {0} / 通って {1} | measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_edit.py | ボタン名 | Tilt Ring | 輪を傾ける | AC9_OT_MeasureTiltRing / AC9_OT_TapeTilt | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_edit.py | 画面の文 | {0} (Measure Body) | {0}（ボディを採寸） | measure_edit.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_edit.py | 画面の文 | {0} line(s) held to it | 線 {0} 本を留めています | measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_edit.py | 報告 | {0} line(s) were held to {1}: they are held to nothing now | {0} 本の線が {1} に留められていました。今はどこにも留められていません | measure_edit.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_edit.py | 画面の文 | {0}: {1}, tilted {2:+.0f} deg | {0}: {1}、傾き {2:+.0f}° | measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_edit.py / measure_tool.py | 項目名 | key | キー | AC9_OT_MeasureHighlight.key / AC9_OT_MeasureSelect.key / AC9_OT_MeasureSetTarget.key | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | measure_edit.py / messages.py | 報告 / 実行時の文 | The mirror position is off the body | ミラーの位置がボディから外れています | measure_edit.py / messages.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | measure_edit.py / properties.py | ツールチップ | The measurement's name (the lines held to a tape follow a new name) | 採寸の名前（テープに留めた線は新しい名前に付いていきます） | Scene.ac9_msel_name / measure_edit.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | measure_edit.py / properties.py | ツールチップ | The ring tilted forward (+) or back, deg (Ctrl+wheel; Shift: by 1) | 輪の前後の傾き、° (Ctrl+ホイール、Shift: 1刻み) | WindowManager.ac9_tape_tilt / measure_edit.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | measure_edit.py / properties.py | ツールチップ | The ring tilted forward (+, front down) or back (deg) | 輪の前後の傾き（+ で前側が下がる、°） | Scene.ac9_msel_tilt_fb / measure_edit.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_edit.py / properties.py | ツールチップ | The ring tilted to the side (deg) | 輪の左右の傾き (°) | Scene.ac9_msel_tilt_side / measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_edit.py / properties.py | ツールチップ | The ring's direction (Tab) | 輪の向き (Tab) | WindowManager.ac9_tape_plane / measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_edit.py / tool_tab.py | 画面の文 | On the pattern | 型紙の上 | AC9_PT_ToolMeasure / measure_edit.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | tip / 実行時の文 | . Click: set the finished size from the size chart | 。クリック: サイズ表から仕上がり寸法を設定します | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | measure_tool.py | 実行時の文 | A length on the pattern | 型紙上の長さ | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Back length: back of the neck base down the back to the waist | 背丈: 首の後ろの付け根から背中を通ってウエストまで | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Bust / chest girth: round the fullest part of the chest | バスト／胸囲: 胸のいちばん太い所の一周 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | 画面の文 | Click a name to set its target | 名前を押すと目標を決められます | AC9_PT_SimMeasureGarment / measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | 実行時の文 | Cloth | 衣服 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | measure_tool.py | 画面の文 | Cloth: frame {0} | 衣服: フレーム {0} | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | measure_tool.py | 報告 | Could not measure the body (upright, facing -Y?): {0} | ボディを採寸できませんでした（直立して -Y 向きですか？）: {0} | measure_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Crotch height (inside leg): floor to the crotch | 股下: 床から股まで | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | 実行時の文 | Diff | 差 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_tool.py | ツールチップ | Edit a measurement on the body: drag a measured line up or down the body, or a tape you laid to another place (a ring slides with the cursor, the nearest point of a tape follows it). release keeps, Esc or right-click puts it back | ボディの採寸を直します。測定した線や、別の場所に置いたテープをボディの上下にドラッグします（輪はカーソルに沿ってスライドし、テープは最も近い点が追従します）。離すと確定、Esc または右クリックで元に戻します | AC9_OT_MeasureMoveLevel | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Height: floor to the top of the head (hair and ears count on an avatar) | 身長: 床から頭頂まで（アバターでは髪や耳も含む） | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ボタン名 | Highlight | ハイライト | AC9_OT_MeasureHighlight | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Hip girth: round the fullest part of the seat | ヒップ: お尻のいちばん出た所を一周 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Knee girth, left | 膝囲 左 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Knee girth, right | 膝囲 右 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | 画面の文 | Length: straight / along the outline | 長さ: 直線 / 外周に沿って | AC9_PT_SimMeasureGarment / measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ボタン名 | Measure Body | ボディを採寸 | AC9_OT_MeasureBody / AC9_PT_SimMeasure / measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | measure_tool.py | ボタン名 | Measure Garment | 衣服を採寸 | AC9_OT_MeasureGarment / AC9_PT_SimMeasure / measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | measure_tool.py | 画面の文 | Measure Garment, or Measure Pattern | 衣服を採寸、または型紙を測る | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | measure_tool.py | ツールチップ | Measure on the flat pattern: click two points on piece outlines. Kept as a row of the pattern lengths (straight, and along the outline when both are on one piece). Esc ends | 平面の型紙上で測ります。ピースの外周上の2点をクリックします。型紙の長さの行として残ります（直線距離と、両方が同じピース上のときは外周に沿った長さ）。Esc で終了します | AC9_OT_MeasurePattern | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ボタン名 | Measure Pattern | 型紙を測る | AC9_OT_MeasurePattern / AC9_PT_SimMeasureGarment | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_tool.py | 押せない理由 / 画面の文 | Measure the body first (Measure Body) | 先に「ボディを採寸」を押してください | measure_tool.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | measure_tool.py | ツールチップ | Measure the body: heights, girths (a tape measure round the bust, waist, hip, neck, arms and legs) and the back length. The girths are drawn round the body. The avatar must stand upright, facing -Y | ボディを採寸します。高さ、周径（バスト・ウエスト・ヒップ・首・腕・脚の一周）、背丈を測ります。周径はボディの周囲に描かれます。アバターは直立して -Y 方向を向いている必要があります | AC9_OT_MeasureBody | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | measure_tool.py | ツールチップ | Measure the dressed garment round the body's measured lines (as it is on screen now): its girth there, and the ease -- how much longer than the body it is | 着装した服を、ボディの測定線に沿って測ります（今の画面の状態）。そこでの周径と、ゆとり（ボディよりどれだけ長いか）を出します | AC9_OT_MeasureGarment | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Neck base girth: round the bottom of the neck | 首付根囲: 首の付け根を一周 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Neck base height: floor to where the neck meets the shoulders | 首付け根の高さ: 床から首と肩の境目まで | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | 画面の文 | open | 開いた線 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | 画面の文 | Pick the body, then Measure Body | ボディを選んでから採寸 | AC9_PT_SimMeasure / measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | measure_tool.py | ツールチップ | Put every level back where Measure Body finds it | すべての採寸位置を、「ボディを採寸」で見つけた位置に戻します | AC9_OT_MeasureResetLevels | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_tool.py | ボタン名 | Remove Length | 長さを消す | AC9_OT_MeasurePatternRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ボタン名 | Remove Tape | テープを消す | AC9_OT_MeasureTapeRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ツールチップ | Remove this pattern length | この型紙の長さを消します | AC9_OT_MeasurePatternRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ツールチップ | Remove this tape | このテープを消します | AC9_OT_MeasureTapeRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ボタン名 | Reset Positions | 採寸位置をリセット | AC9_OT_MeasureResetLevels | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_tool.py | ツールチップ | Show where this is measured on the body | ボディのどこで測るかを示します | AC9_OT_MeasureHighlight | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_tool.py | パネル名 | Size Check | 寸法の確認 | AC9_PT_SimMeasureGarment | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_tool.py | tip / 実行時の文 | Tape along the body: click points along the way; Enter keeps it, Backspace removes the last point, Esc or right-click cancels | ボディの表面に沿って採寸します。通る点をクリックし、Enter で確定、Backspace で最後の点を削除、Esc か右クリックでキャンセルします | measure_tool.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・訳変更 | measure_tool.py | 画面の文 | Tape Along: {0}click points Enter: keep Backspace: undo point Esc / right-click: cancel | なぞるテープ: {0}点をクリック Enter: 確定 Backspace: 点を消す Esc / 右クリック: キャンセル | measure_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 引き継ぎ | measure_tool.py | 画面の文 | Tape Around: {0}click: keep Tab: direction ({1}) Esc / right-click: done | 一周テープ: {0}クリック: 確定 Tab: 向き ({1}) Esc / 右クリック: 終了 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_tool.py | tip / 実行時の文 | Tape pulled taut between two points of the body (over the bulges, across the hollows): click one, then the other | ボディの2点間にテープを張ります（ふくらみの上を通り、くぼみはまたぎます）。一方の点、もう一方の点の順にクリックします | measure_tool.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_tool.py | 画面の文 | Tape Straight: {0}click two points Esc / right-click: cancel | 直線テープ: {0}2点をクリック Esc / 右クリック: キャンセル | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ボタン名 / 実行時の文 / 項目名 | Target | 目標 | AC9_OT_MeasureSetTarget / AC9_OT_MeasureSetTarget.value / measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ツールチップ | The finished size this measurement should have (from the size chart); 0 clears it | この採寸の仕上がり寸法（サイズ表の値）。0 で解除します | AC9_OT_MeasureSetTarget | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | ツールチップ | The picked measurement: item:<key> \| tape:<name> \| pattern:<name> (measure_edit) | 選択中の採寸: item:<key> \| tape:<name> \| pattern:<name> (measure_edit) | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Thigh girth, left: round the top of the thigh | 大腿囲 左: 太ももの付け根を一周 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Thigh girth, right | 大腿囲 右 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Upper arm girth, left: round the upper arm, across the arm | 上腕囲（左）: 上腕を腕と直角に一周 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Upper arm girth, right | 上腕囲 右 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_tool.py | 押せない理由 / 画面の文 | Use it in the 3D view | 3D ビューで使ってください | measure_tool.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Waist girth: round the narrowest part of the torso | ウエスト: 胴のいちばん細い所の一周 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Wrist girth, left | 手首囲 左 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | measure_tool.py | 実行時の文 | Wrist girth, right | 手首囲 右 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | 報告 | {0} measurements | 採寸 {0} 項目 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | 画面の文 | {0} straight | {0} 直線 | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_tool.py | 画面の文 | {0}. Girths: a tape pulled round the body | {0}。周径: ボディに巻いたテープ | measure_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | measure_tool.py | 報告 | {0}: goes round {1} of the body's girths | {0}: ボディの周径 {1} 本を一周します | measure_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_tool.py | 画面の文 | {0}: {1} release: keep Esc / right-click: put back | {0}: {1} 離す: 確定 Esc / 右クリック: 元に戻す | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | measure_tool.py | 画面の文 | {0}: {1}, moved {2} release: keep Esc / right-click: put back | {0}: {1}、{2} 移動 離す: 確定 Esc / 右クリック: 元に戻す | measure_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | measure_tool.py / placement.py | 押せない理由 / 画面の文 | Choose the body first (Body) | 先に「ボディ」欄でボディを選んでください | measure_tool.py / placement.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | measure_tool.py / placement.py | 押せない理由 / 画面の文 | The body is not a mesh | ボディがメッシュではありません | measure_tool.py / placement.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | measure_tool.py / say.py | 実行時の文 / 次の一手 | Measure Pattern: click a point on an outline, then another. Esc: done | 型紙を測る: 外周上の点をクリックし、次にもう1点をクリック。Esc: 終了 | measure_tool.py / say.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 | 2026-12-10 |  |  |
|  | measure_tool.py / toolbar.py | tip / ツールチップ / 実行時の文 | Tape round the body: choose three points, or one point with a direction in Tool Settings | 一周テープ: 上部のツール設定で3点指定、または1点と向きの指定を選びます | AC9_OT_MeasureTape / AC9_WT_Measure / measure_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | measure_tool.py / toolbar.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Edit Measure | 採寸編集 | AC9_OT_MeasureMoveLevel / AC9_WT_MoveLevel / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 | 2026-12-01 |  | 0.6.0 の紙 §4 で本人 OK |
|  | measure_tool.py / ui.py | 項目名 | Body & Garment Measurements | ボディ・衣服の採寸線 | AC9_PT_SimMeasure / AC9_PT_SimOverlays | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | measure_tool.py / ui.py | 項目名 | Measuring Tapes | 採寸テープ | AC9_PT_SimMeasure / AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | mesh_import.py | 報告 | . Simulate to settle it | 。シミュレートすると形が落ち着きます | mesh_import.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | mesh_import.py | 報告 | From Mesh failed: {0} | メッシュから型紙を作れませんでした: {0} | mesh_import.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | mesh_import.py | 報告 | From Mesh: {0} | メッシュから: {0} | mesh_import.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | mesh_import.py | 報告 | From Mesh: {0} pieces, {1} seams in {2} s; | メッシュから: ピース {0} 枚、縫い目 {1} 本、{2} 秒。 | mesh_import.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | mesh_import.py | ツールチップ | Make the pattern from the mesh in the Mesh field (empty: the active mesh): each UV island is a piece, edges shared by two islands are seams. The garment starts as modeled (Simulate settles it). Model it single-layered and open, as shown (modifiers applied); pick the body first | 「メッシュ」欄のメッシュ（空ならアクティブなメッシュ）から型紙を作ります。UVアイランドがそれぞれピースになり、2つのアイランドが共有する辺が縫い目になります。服はモデリングした形のまま始まります（シミュレートで落ち着かせます）。表示どおりの1枚仕立てで開いた形（モディファイアー適用済み）でモデリングし、先にボディを選択してください | AC9_OT_SimFromMesh | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | mesh_import.py | 報告 | none inside the body | ボディの中の点はありません | mesh_import.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | mesh_import.py | 押せない理由 / 画面の文 | Pick a mesh of your own: this one is a piece or the garment of AC9 Cloth Sim | 自分のメッシュを選んでください: これは AC9 Cloth Sim のピースか服です | mesh_import.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | mesh_import.py | 報告 | {0} points start inside the body; use Diagnose to locate them | ボディの中から始まる点が {0} 個あります。場所は「診断」で確認できます | mesh_import.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | mesh_import.py / ui.py | ボタン名 | From Mesh | メッシュから | AC9_OT_SimFromMesh / AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | messages.py | 実行時の文 | Pair: {0} | ペア: {0} | messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | messages.py | 実行時の文 | Preparing Newton | Newtonを準備中 | messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 未訳・新規 | messages.py | 実行時の文 | retired source {0} |  | messages.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | messages.py | 実行時の文 | Runtime operation could not start; check add-on preferences | 物理エンジンの処理を開始できませんでした。アドオンの設定を確認してください | messages.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / operators.py | 報告 / 実行時の文 | done | 完了 | messages.py / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / operators.py | 報告 / 実行時の文 | No mirror line to match | そろえるミラーの相手の線がありません | messages.py / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / operators.py | 報告 / 実行時の文 | No piece on it in the viewport | ビューポートにこの生地のピースがありません | messages.py / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / operators.py | 報告 / 実行時の文 | No piece on this fabric yet | この生地のピースはまだありません | messages.py / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / operators.py | 報告 / 実行時の文 | The object is hidden | オブジェクトが隠れています | messages.py / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / operators.py / piece_hide.py | 報告 / 実行時の文 | Select pattern pieces in the viewport first | 先にビューポートで型紙のピースを選んでください | messages.py / operators.py / piece_hide.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / outside.py / place_seam.py | 報告 / 実行時の文 | Return to Object Mode before correcting the current shapes | 現在の形を補正する前にオブジェクトモードへ戻ってください | messages.py / outside.py / place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | messages.py / piece_move.py | 報告 / 実行時の文 | Use Back to Adjusted Shape or Back to Placed Shape before moving this saved shape | この形を動かす前に、「調整した形に戻す」か「配置した形に戻す」を押してください | messages.py / piece_move.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規 | messages.py / pin_paint.py | 報告 / 実行時の文 | No placed piece or dressed garment to paint on | 塗る相手（置いたピースか着た服）がありません | messages.py / pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | messages.py / pin_paint.py | 報告 / 実行時の文 | That pin is no longer there | そのピンはもうありません | messages.py / pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
|  | messages.py / place_targets.py | 報告 / 実行時の文 | Finish or cancel the current target selection first | 先に今の寄せ先の指定を適用するか、キャンセルしてください | messages.py / place_targets.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | messages.py / place_targets.py | 報告 / 実行時の文 | Garment changed during target selection: start again | 寄せ先の指定中に服が変わりました。操作をやり直してください | messages.py / place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / place_targets.py | 報告 / 実行時の文 | Start this tool in a 3D View | このツールは3Dビューから開始してください | messages.py / place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | messages.py / placed_view.py | 報告 / 実行時の文 | {0}: its pair changed after Part to Seam; undo the pair change or place it again | {0}: 縫い目へ寄せた後にペアが変わっています。ペアの変更を元に戻すか、配置し直してください | messages.py / placed_view.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | messages.py / placement.py | 報告 / 実行時の文 | No pieces are placed in 3D | 3D に置いたピースがありません | messages.py / placement.py | 2026-12-08 | 2026-12-08 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / placement.py | 報告 / 実行時の文 | Nothing to lay flat: the selected pieces are not in 3D | 平らにするものがありません: 選んだピースは 3D にありません | messages.py / placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / placement.py | 報告 / 実行時の文 | Place: nothing to place on here (look at a guide, a surface or the ground) | 配置: ここには置ける所がありません（ガイド・面・床の上で離してください） | messages.py / placement.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / placement.py | 報告 / 実行時の文 | Place: nothing to place on here (start on a guide or a surface; the floor takes pieces only while no avatar is shown) | 配置: ここには置ける所がありません（ガイドか面の上から始めてください。床に置けるのはアバターが表示されていないときだけです） | messages.py / placement.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | messages.py / placement.py | 報告 / 実行時の文 | Place: this placed piece cannot be moved here (is the body hidden?) | 配置: 配置したピースはここへは動かせません（ボディを非表示にしていませんか？） | messages.py / placement.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | messages.py / placement.py | 報告 / 実行時の文 | Result piece mapping is invalid; nothing was changed | 結果のピース対応が不明なため、変更しませんでした | messages.py / placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・訳変更・場所変更 | messages.py / placement.py | 報告 / 実行時の文 | Select a placed pattern piece or adjusted shape first | 配置済みの型紙ピースか調整した形を選択してください | messages.py / placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | messages.py / seam_edit_tool.py | 報告 / 実行時の文 | Point at a piece (or select one) | ピースにカーソルを合わせるか、選択してください | messages.py / seam_edit_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | messages.py / seam_edit_tool.py | 報告 / 実行時の文 | Point at a seam on an outline | 外周の縫い目を指してください | messages.py / seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / seam_edit_tool.py | 報告 / 実行時の文 | That side's piece is off | その側のピースはオフです | messages.py / seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | messages.py / shape_sync.py | 報告 / 実行時の文 | {0}: material coordinates or triangles are invalid; previous shape kept | {0}: 型紙と形の対応データが壊れているため、前の形のままにしました | messages.py / shape_sync.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | messages.py / shape_tool.py | 報告 / 実行時の文 | : keep the shape inside the piece | : 図形はピースの内側に収めてください | messages.py / shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / shape_tool.py | 報告 / 実行時の文 | No pattern yet: draw a piece first | 型紙がまだありません: 先にピースを描いてください | messages.py / shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / shape_tool.py | 報告 / 実行時の文 | Start the shape on a piece | 図形はピースの上から始めてください | messages.py / shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | messages.py / solver/fast_live_contract.py | 報告 / 実行時の文 | AC9 Fast Live: the preset sets a layer order (layer / layer_all). Use a preset without it, or turn off AC9 Fast Live | AC9 Fast Live: プリセットにレイヤーの順序（layer / layer_all）が指定されています。指定のないプリセットを使うか、AC9 Fast Live をオフにしてください | messages.py / solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / spread_ui.py | 報告 / 実行時の文 | ; its mirror line too | 。ミラー側の線も同じだけ開きました | messages.py / spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / spread_ui.py | 報告 / 実行時の文 | Not cut: | 切っていません: | messages.py / spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / spread_ui.py | 報告 / 実行時の文 | Point at an internal line drawn from outline to outline | 外周から外周まで引いた内部線を指してください | messages.py / spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / support_info.py | 報告 / 実行時の文 | Check the pasted text in a local editor before sharing. | ローカルのテキストエディターに貼り、内容を確認してから共有してください。 | messages.py / support_info.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / support_info.py | 報告 / 実行時の文 | Could not copy the diagnostics. | 診断情報をコピーできませんでした。 | messages.py / support_info.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / support_info.py | 報告 / 実行時の文 | Review the diagnostics before copying. | 診断情報を確認してからコピーしてください。 | messages.py / support_info.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | messages.py / toolbar.py | 報告 / 実行時の文 | Not for pattern pieces: Blender's object copy, join, parent and move to a collection would break the pattern. Shift+D copies pieces | 型紙のピースには使えません。Blender のオブジェクトの複製・結合・親子付け・コレクション移動は型紙を壊します。ピースの複製は Shift+D | messages.py / toolbar.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・場所変更 | messages.py / toolbar.py | 報告 / 実行時の文 | nothing | 何も無い所 | messages.py / toolbar.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | messages.py / work_mode.py | 報告 / 実行時の文 | Edit Guides was done first | 先にガイドの編集を完了しました | messages.py / work_mode.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | operators.py | ツールチップ | + mountain, - valley, seen from the pattern's face; 0 = no fold | 布の表から見て + は山折り、- は谷折り、0 = 折りなし | AC9_OT_SimSetFold.deg / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | 報告 | , {0} of yours kept | 、自分で設定した {0} 個はそのまま | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | 報告 | 3D drape: {0} / {1} BOM seams found | 着装の FBX: BOM の縫い目 {0} / {1} 本が見つかりました | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 報告 | ; {0} adjusted shape(s) created | 。調整した形を {0} 個作りました | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | ; {0} apart on it, switched off | 。{0} 本は FBX の上で離れていたのでオフ | operators.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | operators.py | 報告 | ; {0} made the mirror image of the other half again | 。{0} をペアの相手のミラー形に戻しました | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 画面の文 | ; {0} seams off by length | 。長さの差で {0} 本をオフにしました | operators.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 訳変更 | operators.py | 報告 | A BOM version is used by another scene; no data was changed | このバージョンの BOM を別のシーンが使っています。データは変更していません | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 報告 | A generated object is shared by scenes; no data was changed | 生成物が複数のシーンで共有されています。データは変更していません | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | A new fabric with the default fabric's numbers (pick a preset or edit it in Properties > Tool) | デフォルトの生地の値で新しい生地を作ります（プリセットを選ぶか、プロパティ > ツールで編集します） | AC9_OT_SimFabricNew | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | A new interlining for this garment (pick a preset or edit it in Properties > Tool); give it to pieces in their Interlining field | この服に新しい芯地を作ります（プリセットを選ぶか、プロパティ > ツールで編集します）。ピースへは芯地の欄で付けます | AC9_OT_SimInterliningNew | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・訳変更 | operators.py | 報告 | A saved adjusted shape is shared; no data was changed | 保存された調整した形が共有されています。データは変更していません | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | operators.py | 画面の文 | A tape along the body: {0} | ボディに沿うテープ: {0} | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | 画面の文 | A tape round the body: {0} | ボディを一周するテープ: {0} | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | ツールチップ | Add a preset fabric to this garment's list (its numbers are copied in: a later preset change leaves it as it is) | プリセットの生地をこの服のリストに追加します（値はコピーされ、あとでプリセットを変えても影響しません） | AC9_OT_SimFabricAdd | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Add Fabric | 生地を追加 | AC9_OT_SimFabricAdd | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Added to the fabric's bending. Higher: the piece is stiffer (a real fused pair is a little stiffer still) | 生地の曲げに足します。上げる: ピースが硬くなります（実物の接着した 2 枚は、これより少し硬くなります） | AC9_OT_SimInterliningEdit.bending_uNm / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Added to the fabric's weight. Higher: the piece hangs heavier | 生地の目付に足します。上げる: ピースが重く垂れます | AC9_OT_SimInterliningEdit.weight_gsm / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | All Layers to 0 | すべてのレイヤーを 0 に | AC9_OT_SimLayersToZero | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | All Pieces | 全ピース | AC9_OT_SimEnableAllPieces | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 項目名 | Angle | 角度 | AC9_OT_SimSetFold.deg | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 選択肢 | As Placed | 置いたまま | AC9_OT_SimSetStart.start | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | ボタン名 | Attach to Tape | テープに付ける | AC9_OT_SimSeamAttach | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 項目名 | Bending +µN·m | 曲げ +µN·m | AC9_OT_SimInterliningEdit.bending_uNm | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 項目名 | Bending µN·m | 曲げ µN·m | AC9_OT_SimFabricEdit.bending_uNm | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 / 画面の文 | BOM not found: {0} | BOM がありません: {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | BOM seams were not updated: {0} | BOMの縫い目は更新していません: {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Change this fabric's numbers (every piece on it takes them at the next simulation). An edited preset is no longer the preset: its name gets (edited) | この生地の数値を変えます（使っているピースすべてに、次のシミュレーションで反映します）。プリセットを編集するとプリセットから外れ、名前に「（編集済み）」が付きます | AC9_OT_SimFabricEdit | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Change this interlining's numbers (every piece with it takes them at the next simulation). An edited preset is no longer the preset: its name gets (edited) | この芯地の値を変更します（この芯地のピースすべてに、次のシミュレーションで反映）。編集したプリセットはプリセットではなくなり、名前に (edited) が付きます | AC9_OT_SimInterliningEdit | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Choose the garment's FBX exported with the BOM: it decides which pieces each BOM seam sews and which pieces are one garment. The dressed shape and placement are kept | BOM と一緒に書き出した服の FBX を選びます。どのピースどうしを縫うか、どのピースが 1 着かを決めます。着装した形と配置は保ちます | AC9_OT_SimReadDrape | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 報告 | Could not read the BOM: {0} | BOM を読めませんでした: {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 実行時の文 / 画面の文 | Default ({0}) | デフォルト（{0}） | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | Discards the current 3D and placement | 現在の3Dと配置を破棄します | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | distance {0:g} mm | 粒子間隔 {0:g} mm | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Edit Fabric | 生地を編集 | AC9_OT_SimFabricEdit | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Edit Interlining | 芯地を編集 | AC9_OT_SimInterliningEdit | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Edit Seam | 縫い目を編集 | AC9_OT_SimSeamEdit | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | edited from the preset {0}: | プリセット {0} から編集: | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 項目名 | Elastic % | ゴム % | AC9_OT_SimPieceElastic.percent | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | elastic {0:g} % | ゴム {0:g} % | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | tip / 実行時の文 | Every piece of this garment that is not {0}: {1} | この服の「{0}」ではないピース全部: {1} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Fabric Preset | 生地のプリセット | AC9_OT_SimFabricPreset | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Fold angle on an internal line: + folds it as a mountain seen from the pattern's face, - as a valley, 0 removes it | 内部線の折り角度: 布の表から見て + は山折り、- は谷折り、0 で折りを取り除きます | AC9_OT_SimSetFold | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Freeze the selected pattern pieces (they stay where they are while the rest drapes), or unfreeze them | 選択した型紙ピースをフリーズします（残りがドレープする間、その場に留まります）。またはフリーズを解除します | AC9_OT_SimFreeze | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Garment from Selection | 選択から衣服を作る | AC9_OT_SimGarmentFromSelection | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規 | operators.py | 報告 | Garment not switched: {0} | 衣服を切り替えられませんでした: {0} | operators.py | 2026-12-07 | 2026-12-07 | 0.6.1 | 0.6.1 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | Garment {0} | 衣服 {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | Go round the {0} guide's axis | {0} のガイドの軸を回って通します | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Held in every stage | どの段でも留めます | AC9_OT_SimSeamAttachUntil.until | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Hold to Tape | テープに留める | AC9_OT_SimSeamAttachUntil | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | ツールチップ | How hard the cloth is to bend. Higher: stiffer, with fewer, rounder folds. Lower: softer, it falls into fine wrinkles. Jersey 0.65, poplin 6, wool suiting 18, leather 262. Whether a cloth stands or droops depends on this against Weight: to make it stand, raise this and lower Weight | 布の曲がりにくさ。上げる: 硬くなり、しわが少なく大きく丸くなります。下げる: 柔らかくなり、細かいしわが出ます。目安は天竺 0.65、ポプリン 6、ウールのスーツ地 18、革 262。立つか垂れるかはこの値と目付の釣り合いで決まります。立たせたいときは、これを上げて目付を下げます | AC9_OT_SimFabricEdit.bending_uNm / operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | ツールチップ | How hard the cloth is to skew diagonally (a square pulled into a diamond). Higher: it keeps its weave square and stands away from curves. Lower: it follows round shapes more easily, with more diagonal wrinkles. Most cloth 15-30, leather 704 | 布の斜めのゆがみにくさ（正方形を菱形に引っぱったときの硬さ）。上げる: 織り目が四角のまま保たれ、丸みから離れて張ります。下げる: 丸い形に沿いやすくなり、斜めのしわが増えます。目安はふつうの布 15〜30、革 704 | AC9_OT_SimFabricEdit.shear_N_m / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | How hard the cloth is to stretch along the pattern's x (side to side on the pattern). Higher: it barely stretches. Lower: it stretches like a knit. Woven cloth about 3000, jersey 280, rib knit 15 | 型紙の x 方向（型紙の左右）の伸びにくさ。上げる: ほとんど伸びなくなります。下げる: ニットのようによく伸びます。目安は織物 約 3000、天竺 280、リブ 15 | AC9_OT_SimFabricEdit.stretch_warp / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | How hard the cloth is to stretch along the pattern's y (up and down on the pattern). Higher: it barely stretches. Lower: it stretches like a knit. Woven cloth about 3000, jersey 280, rib knit 15 | 型紙の y 方向（型紙の上下）の伸びにくさ。上げる: ほとんど伸びなくなります。下げる: ニットのようによく伸びます。目安は織物 約 3000、天竺 280、リブ 15 | AC9_OT_SimFabricEdit.stretch_weft / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | How heavy the cloth is, in grams per square meter. Higher: heavier, it hangs and sags more under its own weight. Lower: lighter, it keeps its shape more easily. Jersey about 125, wool suiting 276, leather 706 | 布の重さ（1 m² あたりのグラム）。上げる: 重くなり、自分の重みで垂れ下がりやすくなります。下げる: 軽くなり、形を保ちやすくなります。目安は天竺 約 125、ウールのスーツ地 276、革 706 | AC9_OT_SimFabricEdit.weight_gsm / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | How much a bend stays after the pull is gone. Higher: creases and the draped shape stay, and the cloth comes to rest sooner. Lower: it springs back and keeps moving longer. Most cloth about 40, jersey 61 | 曲げたあと、力が抜けても曲がりが残る度合い（曲げぐせ）。上げる: 折り目や落ちた形が残り、早く止まります。下げる: よく元に戻り、長く動き続けます。目安はふつうの布 約 40、天竺 61 | AC9_OT_SimFabricEdit.bend_hyst_per_m / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | How the selected pattern pieces (and their mirrored twins) start against the pieces they are sewn to. As Placed: from where they were placed. On Edge: placed as a ring, Simulate pulls them onto the sewn edge by their seams (Band on Edge lays them there first) | 選んだピース（とミラーの相手）が、縫う相手に対してどう始まるか。置いたまま: 置いた所から。縁に載せる: 輪に置き、シミュレートで縫い目に引かれて縫った縁に付く（「帯を縁に載せる」で先に載せられる） | AC9_OT_SimSetStart | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | How thick the cloth is drawn (display only, the simulation does not use it). 0: none | 布を描く厚み（見た目だけ。シミュレーションには使いません）。0: なし | AC9_OT_SimFabricEdit.thickness_mm / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 項目名 | Hysteresis /m | ヒステリシス /m | AC9_OT_SimFabricEdit.bend_hyst_per_m | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Interlining Preset | 芯地のプリセット | AC9_OT_SimInterliningPreset | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | interlining {0} | 芯地 {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | Its mirror image too: {0} | ミラー側の縫い目も同じく: {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | Keep the dressed shape: use Update Seams | 着装した形を保つ場合は「縫い目を更新」 | operators.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | look {0} | マテリアル {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Make the selected pattern pieces elastic: the cloth's rest length along the piece's long axis becomes this share of the pattern's (a waistband, a cuff, a hem band); 100 % takes it off. A mirrored pair takes it together. Used at the next simulation (spec elastic, core/elastic.py) | 選んだ型紙のピースにゴムを入れます。ピースの長い軸に沿う布の自然長を型紙の長さに対する割合で指定します（ウエスト帯・カフス・裾の帯など）。100 % で外します。ミラーのペアには両方に入り、次のシミュレーションで使います | AC9_OT_SimPieceElastic | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Make the selected pattern pieces one garment and switch the other pieces off (Garment from Selection, then the selected on and the rest off; no other garment's seams change) | 選択した型紙ピースを 1 着にし、他のピースをオフにします（選択から衣服を作ってから、選択をオン・残りをオフ。他の服の縫い目は変わりません） | AC9_OT_SimUseSelectedPieces | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Make the selected pattern pieces one garment. Its BOM seams, and those of the garments the pieces came from, are found again within each garment; other garments are not touched | 選択した型紙ピースを 1 着にします。その服と、ピースの元の服の BOM の縫い目を、それぞれの服の中で探し直します。他の服には触りません | AC9_OT_SimGarmentFromSelection | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Make this fabric the garment's default: every piece without a fabric of its own takes it at the next simulation | この生地を服のデフォルトにします。専用の生地がないピースは、次のシミュレーションでこの生地になります | AC9_OT_SimFabricDefault | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | operators.py | 実行時の文 | Mark the seam as checked (clears the orange flag) | 縫い目を確認済みにします（オレンジの印を消します） | operators.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Match Mirror A/B | ミラーの A/B をそろえる | AC9_OT_SimFoldMatchMirror | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 項目名 | Mesh mm | 粒子間隔 mm | AC9_OT_SimPieceMesh.mesh_mm | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Mesh the selected pattern pieces at their own size (finer for a small part, a particle distance per piece); 0 gives them back the Mesh Size. A mirrored pair takes the finer of its two. Used at the next Dress or Continue, and written in the simulation log | 選んだ型紙のピースを個別の粒子間隔でメッシュ化します（小さい部品は細かく、ピースごとに粒子間隔を指定）。0 で服の粒子間隔に戻します。ミラーのペアは細かい方に合わせます。次のシミュレートで使い、シミュレーションのログに記録されます | AC9_OT_SimPieceMesh | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | ツールチップ | Name the sides of this line's mirror lines as here: A on each is the mirror image of A here. The folds on them are written as this one, so the sides that turn and the layers kept stay where they were | ミラーの相手の線の A/B を、この線に合わせて付け直します（相手の A がこの線の A のミラーになります）。折りも同じに書き直すので、倒す側と残す層は変わりません | AC9_OT_SimFoldMatchMirror | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | ボタン名 / 画面の文 | New Fabric | 新しい生地 | AC9_OT_SimFabricNew / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 / 画面の文 | New Interlining | 新しい芯地 | AC9_OT_SimInterliningNew / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | No fabric {0!r} | 生地 {0!r} がありません | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | 画面の文 | No FBX beside the BOM | BOM と同じフォルダーに FBX がありません | operators.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 画面の文 | no interlining | 芯地なし | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | No pattern pieces were found in this BOM | このBOMには型紙ピースがありません | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 報告 | No preset {0!r} | プリセット {0!r} がありません | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | no thickness | 厚みなし | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | not elastic | ゴムなし | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | Not removed: {0} | 消していません: {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 選択肢 | On Edge | 縁に載せる | AC9_OT_SimSetStart.start | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | one piece by name instead of the selection | 選択の代わりに名前で 1 枚 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | Part: {0} | 部位: {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Particle distance of the selected pieces in mm (0: the garment's) | 選んだピースの粒子間隔（mm）（0: 服の値） | AC9_OT_SimPieceMesh.mesh_mm / operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Piece Elastic | ピースのゴム | AC9_OT_SimPieceElastic | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Piece Fabric | ピースの生地 | AC9_OT_SimPieceFabric | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Piece Interlining | ピースの芯地 | AC9_OT_SimPieceInterlining | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Piece Mesh | ピースの粒子間隔 | AC9_OT_SimPieceMesh | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Piece State | ピースの状態 | AC9_OT_SimPieceState | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Pieces On / Off | ピースのオン / オフ | AC9_OT_SimPiecesOnOff | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Propose every piece's role (front, placket, collar stand, cuff ...) from the pattern's shape and the source's hints. Roles you set yourself are kept; the uncertain ones are marked to check | 型紙の形と元データのヒントから、全ピースの役割（前身頃、前立て、台衿、カフスなど）を提案します。自分で設定した役割は保たれ、不確かなものは確認用に印が付きます | AC9_OT_SimProposeRoles | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Propose Roles | 役割を提案 | AC9_OT_SimProposeRoles | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Pull the two sides straight to each other (as before) | 両側をまっすぐ引き寄せる（これまでどおり） | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | operators.py | ツールチップ | Pull them round the body part, on the side away from the seam's own cloth (the open side of a wrapped sleeve) | ボディの部位を回って引く。縫い目の布が無い側（巻いた袖の開いている側）を通る | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | ツールチップ | Pull them round the body part, passing behind it | ボディの部位を回って引く。後ろを通る | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | ツールチップ | Pull them round the body part, passing in front of it | ボディの部位を回って引く。前を通る | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | ツールチップ | Pull them round the body part, passing on the avatar's left of it | ボディの部位を回って引く。アバターの左側を通る | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | ツールチップ | Pull them round the body part, passing on the avatar's right of it | ボディの部位を回って引く。アバターの右側を通る | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | ツールチップ | Pull them round the body part, passing over it | ボディの部位を回って引く。上を通る | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | ツールチップ | Pull them round the body part, passing under it | ボディの部位を回って引く。下を通る | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | ツールチップ | Re-read the spec text (after editing the JSON by hand) and rebuild the pattern objects | 仕様データ（JSON）を読み直して（JSON を直接編集したあと）、型紙のオブジェクトを作り直します | AC9_OT_SimRefresh | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | ツールチップ | Read a new BOM pattern and discard the current garment's 3D result and placement. Use Update Seams to keep the dressed shape. Seams are decided by the FBX exported with the BOM: put it in the BOM's folder as the only FBX there | 新しいBOMの型紙を読み込み、現在のBOMの服の3Dと配置を破棄します。着装した形を保つ場合は「縫い目を更新」を使います。縫い目は BOM と一緒に書き出した FBX で決めます。FBX は BOM と同じフォルダーに 1 本だけ置いてください | AC9_OT_SimImportBOM | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | ツールチップ | Read the BOM's seams again (after changing them in the pattern software), keeping the dressed shape, placement and manual settings. With no FBX read yet, the only FBX in the BOM's folder decides them. Changed patterns are refused | BOM の縫い目を読み直します（型紙のソフトで縫い目を直した後など）。着装した形・配置・自分で変えた設定は保ちます。まだ FBX を読んでいなければ、BOM と同じフォルダーにある 1 本だけの FBX で決めます。型紙が変わっている場合は読み直しません | AC9_OT_SimSeamsFromBOM | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | ツールチップ | Released when gravity comes on | 重力が入ったら外します | AC9_OT_SimSeamAttachUntil.until | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Reload Spec | スペックを読み直す | AC9_OT_SimRefresh | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Remove Fabric | 生地を消す | AC9_OT_SimFabricRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Remove Interlining | 芯地を消す | AC9_OT_SimInterliningRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | operators.py | 実行時の文 | Remove the seam | 縫い目を消します | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Rename Garment | 衣服の名前を変える | AC9_OT_SimRenameGarment | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規 | operators.py | 押せない理由 / 画面の文 | Return to Object Mode first | 先にオブジェクトモードへ戻ってください | operators.py | 2026-12-07 | 2026-12-07 | 0.6.1 | 0.6.1 |  |  |  |
| 引き継ぎ | operators.py | 選択肢 | Round: Auto | 回る側: 自動 | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 選択肢 | Round: Back | 回る側: 後ろ | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 選択肢 | Round: Front | 回る側: 前 | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 選択肢 | Round: Left | 回る側: 左 | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 選択肢 | Round: Right | 回る側: 右 | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 選択肢 | Round: Top | 回る側: 上 | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 選択肢 | Round: Under | 回る側: 下 | AC9_OT_SimSeamPath.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | operators.py | 実行時の文 | Run side A the other way (its start becomes its end) | A側の向きを逆にします（始点と終点が入れ替わります） | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | operators.py | 実行時の文 | Run side B the other way (its start becomes its end) | B側の向きを逆にします（始点と終点が入れ替わります） | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Seam Pull | 縫い目の引き方 | AC9_OT_SimSeamPath | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Seam Pull Part | 縫い目を引く部位 | AC9_OT_SimSeamPathPart | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Select Collision Object | コリジョンのオブジェクトを選ぶ | AC9_OT_SimColliderSelect | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Select Garment | 衣服を選択 | AC9_OT_SimSelectGarment | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Select Pieces on Fabric | この生地のピースを選ぶ | AC9_OT_SimFabricSelect | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Select Pieces with Interlining | この芯地のピースを選ぶ | AC9_OT_SimInterliningSelect | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Select the other pattern pieces of this garment instead (a pair counts as one: a piece selected on one side leaves both halves out), e.g. to turn all the rest off with the state buttons | この服の型紙のピースの選択を反転します（ペアは一組として扱い、片側を選んでいたら両側とも選択から外れます）。状態ボタンで残り全部をオフにするときなどに使います | AC9_OT_SimInvertPieceSelection | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Select the pieces on this fabric in the viewport and show the fabric in Properties > Tool (Shift: add them to the selection) | この生地のピースをビューポートで選択し、生地をプロパティ > ツールに表示します（Shift: 選択に追加） | AC9_OT_SimFabricSelect | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Select the pieces with this interlining in the viewport and show it in Properties > Tool (Shift: add them to the selection) | この芯地のピースをビューポートで選択し、プロパティ > ツールに表示します（Shift: 選択に追加） | AC9_OT_SimInterliningSelect | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Select this collision object in the viewport (Shift: add it to the selection) | このコリジョンのオブジェクトをビューポートで選ぶ（Shift: 選択に足す） | AC9_OT_SimColliderSelect | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Select this piece in the viewport (Shift: add it to the selection); its settings show in the Properties editor's Tool tab | このピースをビューポートで選択します（Shift: 選択に追加）。設定はプロパティエディターのツールタブに表示されます | AC9_OT_SimSelectPiece | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Set every piece's layer back to 0 (once the garment has settled; nothing turns the layers off by itself) | すべてのピースのレイヤーを 0 に戻します（服が落ち着いたら。レイヤーが自動で外れることはありません） | AC9_OT_SimLayersToZero | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Set Role | 役割を決める | AC9_OT_SimSetRole | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ボタン名 | Set Start | 開始の形を決める | AC9_OT_SimSetStart | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Set the pieces' state (one of four): the selected pattern pieces, one piece, or a whole garment | ピースの状態を設定します（4種類のうち1つ）。対象は選択した型紙ピース、1つのピース、または服全体です | AC9_OT_SimPieceState | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Set the role of the selected pattern pieces (and their mirrored twins) | 選んだ型紙のピース（とそのミラーのペア）の役割を設定します | AC9_OT_SimSetRole | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 項目名 | Shear N/m | せん断 N/m | AC9_OT_SimFabricEdit.shear_N_m | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | 実行時の文 | Simulated: moves, is touched and sewn | シミュレートする: 動き、衝突も縫い目も効く | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | 実行時の文 | Stays where it is, out of the simulation with its seams (nothing touches it, its seams do not pull) | その場に留まり、縫い目ごとシミュレーションから外す（衝突も縫い目も効かない） | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | operators.py | 実行時の文 | Stays where it is; still touched and sewn | その場に留まる: 衝突と縫い目は効く | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 項目名 | Stretch warp N/m | 伸び 縦 N/m | AC9_OT_SimFabricEdit.stretch_warp | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 項目名 | Stretch weft N/m | 伸び 横 N/m | AC9_OT_SimFabricEdit.stretch_weft | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Switch every pattern piece on | 型紙のピースを全部オンにします | AC9_OT_SimEnableAllPieces | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | operators.py | ボタン名 | Switch Garment | 衣服を切り替える | AC9_OT_SimSwitchGarment | 2026-12-07 | 2026-12-07 | 0.6.1 | 0.6.1 |  |  |  |
| 新規 | operators.py | 実行時の文 | Switch the seam on or off (an off seam is kept but not sewn) | 縫い目をオン・オフします（オフの縫い目は残りますが、縫い合わせません） | operators.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Switch the selected pattern pieces on or off, leaving the others as they are (an off piece is not sewn: add an accessory later and Simulate) | 選択した型紙ピースをオン／オフします。他はそのままです（オフのピースは縫われません。付属品は後で追加してシミュレートします） | AC9_OT_SimPiecesOnOff | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Take this fabric off the garment's list; its pieces go to the default. The default stays (make another one the default first) | この生地を服のリストから外します。そのピースはデフォルトの生地になります。デフォルトの生地は外せません（先に別の生地をデフォルトにしてください） | AC9_OT_SimFabricRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | Take this interlining off the garment's list; its pieces have none then | この芯地を服のリストから外します。そのピースは芯地なしになります | AC9_OT_SimInterliningRemove | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | 報告 | The current 3D result has ambiguous owners; no data was changed | 今の 3D の結果がどの衣服のものか特定できません。データは変更していません | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 画面の文 | the default ({0}) | デフォルト（{0}） | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | the default look | デフォルトのマテリアル | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | The fabric of the selected pattern pieces (a mirrored pair takes it together): one of this garment's fabrics, a preset (added to the garment's list), or the garment's default. Used at the next simulation | 選んだ型紙のピースの生地（ミラーのペアは一緒に設定）。この服の生地のひとつ、プリセット（服のリストに追加されます）、または服のデフォルト。次のシミュレーションで使います | AC9_OT_SimPieceFabric | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | The FBX could not be read | FBX を読めませんでした | operators.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 報告 | The FBX could not be read: {0} | FBX を読めませんでした: {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 報告 | The FBX does not hold this pattern ({0} of the pieces found on its UV) | この FBX にはこの型紙がありません（UV に見つかったピースは {0}） | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | The FBX's UV does not hold this pattern | FBX の UV にこの型紙がありません | operators.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | the garment's distance | 衣服の粒子間隔 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | operators.py | ツールチップ | The garment's FBX exported with the BOM. It decides which pieces each seam sews. Empty: read when it is the only FBX in the BOM's folder | BOM と一緒に書き出した服の FBX。どのピースどうしを縫うかを決めます。空のときは、BOM と同じフォルダーにある FBX が 1 本だけなら読みます | operators.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | ツールチップ | The interlining of the selected pattern pieces (a collar, a stand, a cuff): its weight and bending are added to the piece's fabric. A mirrored pair takes it together. Used at the next simulation | 選んだ型紙のピース（衿、台衿、カフスなど）の芯地。その目付と曲げがピースの生地に加わります。ミラーのペアは一緒に設定されます。次のシミュレーションで使います | AC9_OT_SimPieceInterlining | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | tip / 実行時の文 | The selected pieces with their other halves (Ctrl: these only): {0} | 選んだピースとペアの相手（Ctrl: 選んだものだけ）: {0} | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 報告 | The spec text is not valid: {0} | スペックのテキストが正しくありません: {0} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 項目名 | Thickness mm | 厚み mm | AC9_OT_SimFabricEdit.thickness_mm | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | thickness on | 厚みあり | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | This fabric takes a preset's name and numbers (every piece on it takes them at the next simulation) | この生地にプリセットの名前と値を写します（この生地のピースすべてに、次のシミュレーションで反映） | AC9_OT_SimFabricPreset | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | ツールチップ | This interlining takes a preset's name and numbers (every piece with it takes them at the next simulation) | この芯地にプリセットの名前と値を写します（この芯地のピースすべてに、次のシミュレーションで反映） | AC9_OT_SimInterliningPreset | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | tip / 実行時の文 | This piece with its other half (Ctrl: this one only): {0} | このピースとペアの相手（Ctrl: このピースだけ）: {0} | operators.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | ボタン名 | Update Seams | 縫い目を更新 | AC9_OT_SimSeamsFromBOM | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | operators.py | ボタン名 | Use Selected Pieces | 選んだピースを使う | AC9_OT_SimUseSelectedPieces | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 項目名 | Weight +g/m² | 目付 +g/m² | AC9_OT_SimInterliningEdit.weight_gsm | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 項目名 | Weight g/m² | 目付 g/m² | AC9_OT_SimFabricEdit.weight_gsm | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | operators.py | ツールチップ | Work on another garment of this file: its pattern pieces are shown again with its seams and placement | このファイルの別の衣服に切り替えます。型紙ピースが、縫い目と配置とともに表示されます | AC9_OT_SimSwitchGarment | 2026-12-07 | 2026-12-07 | 0.6.1 | 0.6.1 |  |  |  |
| 引き継ぎ | operators.py | 実行時の文 / 画面の文 | {0} (preset) | {0}（プリセット） | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | operators.py | 画面の文 | {0} FBX files beside the BOM: none read | BOM と同じフォルダーに FBX が {0} 本あるため読んでいません | operators.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | operators.py | 報告 | {0} piece(s) now {1} | ピース {0} 枚を {1} にしました | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0} piece(s) on {1} | {1} のピース {0} 枚 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0} piece(s) selected | ピース {0} 枚を選択しました | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0} piece(s) with {1} | {1} のピース {0} 枚 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0} piece(s) without an interlining now | {0} ピースが芯地なしになりました | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | {0} piece(s): | ピース {0} 枚: | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0} piece(s): layer 0 | {0} ピース: レイヤー 0 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | {0} piece(s): layer {1} | {0} ピース: レイヤー {1} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | {0} piece(s): {1} | ピース {0} 枚: {1} | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0} pieces, {1} seams | ピース {0} 枚、縫い目 {1} 本 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0} pieces; | ピース {0} 枚。 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0} roles proposed, {1} to check | 役割を {0} 個提案、確認が要るもの {1} 個 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 画面の文 | {0} selected piece(s) | 選んだピース {0} 枚 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0}: not in the viewport | {0}: ビューポートにありません | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py | 報告 | {0}: {1} pieces | {0}: ピース {1} 枚 | operators.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / properties.py | ツールチップ | Rest length of the selected pieces along their long axis, as a share of the pattern's (75 = shortened to 75 %; 100 = not elastic) | 選んだピースの長軸方向の自然長（型紙の長さに対する割合）（75 = 75 % に縮める、100 = ゴムではない） | AC9_OT_SimPieceElastic.percent / operators.py / properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | operators.py / properties.py / seam_edit_tool.py / tool_tab.py | ツールチップ / 項目名 | Name | 名前 | AC9_OT_SimFabricEdit.fabric_name / AC9_OT_SimInterliningEdit.interlining_name / AC9_OT_SimPieceLabel.label / AC9_PT_ToolMeasure / Scene.ac9_guide_name / Scene.ac9_msel_name / Scene.ac9_piece_name / Scene.ac9_pin_name | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / tool_tab.py | ボタン名 / 項目名 | Default Fabric | デフォルトの生地 | AC9_OT_SimFabricDefault / AC9_PT_ToolGarment | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / tool_tab.py | 報告 / 画面の文 | Default: {0} | デフォルト: {0} | operators.py / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / tool_tab.py | ボタン名 | Freeze | フリーズ | AC9_OT_SimFreeze / AC9_PT_ToolPiece | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / tool_tab.py | 実行時の文 / 項目名 | Interlining | 芯地 | AC9_OT_SimPieceInterlining.bond / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / tool_tab.py | ボタン名 | Invert Selection | 選択を反転 | AC9_OT_SimInvertPieceSelection / AC9_PT_ToolPiece | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / tool_tab.py | 画面の文 / 項目名 | Preset | プリセット | AC9_OT_SimFabricPreset.preset / AC9_OT_SimInterliningPreset.preset / AC9_PT_ToolFabric / AC9_PT_ToolInterlining / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / tool_tab.py | 画面の文 / 項目名 | Role | 役割 | AC9_OT_SimSetRole.role / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / tool_tab.py | 画面の文 / 項目名 | Start Shape | 開始の形 | AC9_OT_SimSetStart.start / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | operators.py / tool_tab.py / ui.py | ボタン名 / 実行時の文 / 画面の文 | Off | オフ | AC9_PT_ToolPiece / operators.py / tool_tab.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / ui.py | ボタン名 / 画面の文 | Add FBX | FBX を追加 | AC9_OT_SimReadDrape / ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py / ui.py | 画面の文 / 項目名 | Hold | 留める | AC9_OT_SimSeamAttachUntil.until / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / ui.py | ボタン名 | Import BOM | BOM を新規読み込み | AC9_OT_SimImportBOM / AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | operators.py / ui.py | 画面の文 / 項目名 | Part | 部位 | AC9_OT_SimSeamPathPart.guide / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / ui.py | 画面の文 / 項目名 | Pull | 引く | AC9_OT_SimSeamPath.side / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / ui.py | 画面の文 / 選択肢 | Straight | 直線 | AC9_OT_SimSeamPath.side / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / ui.py | ボタン名 / 選択肢 | To the end | 最後まで | AC9_OT_SimSeamAttachUntil.until / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | operators.py / ui.py | ボタン名 / 選択肢 | While sewing | 縫う間だけ | AC9_OT_SimSeamAttachUntil.until / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | outside.py | 報告 | Select pieces with a current 3D shape first | 先に3D形状のあるピースを選んでください | outside.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | outside.py | 報告 | The result shares vertices across pieces: separate them before moving | 別のピースと頂点を共有しているため変更しません。ピースごとに分離してから移動してください | outside.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・訳変更 | outside.py | 報告 | The saved adjusted shape differs from the guide: show it first | 保存された調整した形がガイドの形と異なります。先に調整した形を表示してください | outside.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | outside.py | 報告 | {0}: through {1} other pieces; move it by hand | {0}: {1} 枚の別のピースとめり込んでいます。手で動かしてください | outside.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | outside.py | 報告 | {0}: {1} points inside the body and through {2} other pieces; move it by hand | {0}: {1} 点がボディに入り、{2} 枚の別のピースとめり込んでいます。手で動かしてください | outside.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | outside.py | 報告 | {0}: {1} points inside the body; move it by hand | {0}: {1} 点がボディに入っています。手で動かしてください | outside.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | overlay.py | 画面の文 | Delete pieces with X in an AC9 tool (X in Blender's own tools deletes only the object) | ピースは AC9 のツールの X で消します（Blender のツールの X ではオブジェクトだけが消えます） | overlay.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | overlay.py | 画面の文 | Frames are playing: edits in Sculpt / Edit Mode will not show | フレームを再生中: Sculpt・Edit での編集は画面に出ません | overlay.py | 2026-12-01 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 | Frames are playing: hand edits will not show |  |
| 引き継ぎ | overlay.py | 画面の文 | Hidden in 3D | 3Dで非表示 | overlay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | overlay.py | 画面の文 | Press {0} first (Ctrl+Z plays them again), or {1} if the frames are not needed | 先に「{0}」を押してください（Ctrl+Z で再生に戻ります）。フレームが要らなければ「{1}」 | overlay.py | 2026-12-01 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 | Press {0} first (Ctrl+Z plays them again) |  |
|  | overlay.py | 画面の文 | {0} piece object(s) deleted: restore them in the AC9 Run panel or the sidebar | ピースのオブジェクトが {0} 個消えています。AC9 シミュレーション パネルかサイドバーで戻せます | overlay.py | 2026-12-01 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 | Restore: the AC9 Run panel or the sidebar |  |
| 引き継ぎ | overlay.py | 画面の文 | {0}: object deleted | {0}: オブジェクト削除 | overlay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | pattern_view.py | 報告 | Duplicate pattern IDs in document: {0} | 型紙データ内のIDが重複: {0} | pattern_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | pattern_view.py | 画面の文 | Duplicate pattern {0}: {1} | 型紙 {0} のオブジェクトが重複しています: {1} | pattern_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | pattern_view.py | 画面の文 | Legacy pattern ownership is ambiguous: {0} | 旧形式の型紙がどの衣服のものか特定できません: {0} | pattern_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | pattern_view.py | 報告 | Pattern collection belongs to another scene: {0} | 別シーンに属する型紙の表示: {0} | pattern_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | pattern_view.py | 報告 | Pattern objects are inconsistent; no edit was made. {0}. Ctrl+Z, or Restore Pieces at the top of the AC9 Cloth Sim tab | 型紙のオブジェクトが食い違っているため、編集しませんでした。{0}。Ctrl+Z で戻すか、AC9 Cloth Sim タブの先頭の「ピースを復元」を押してください | pattern_view.py | 2026-12-01 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 | Pattern objects are inconsistent; no edit was made. {0} | 日本語の総点検（12/10） |
| 引き継ぎ | pattern_view.py | 画面の文 | Restore cannot change a shared or linked pattern collection | 共有・リンクされた型紙コレクションは復元できません | pattern_view.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | pattern_view.py | 画面の文 | Restore cannot isolate shared or linked object: {0} | 共有・リンクされたオブジェクトは復旧用に移せません: {0} | pattern_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | piece_hide.py | tip / 実行時の文 | Hide every piece but the selected ones in the 3D view only (still simulated) | 選んだピース以外を 3D ビューで隠します（シミュレーションには含まれます） | piece_hide.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | piece_hide.py | ボタン名 | Hide Piece | ピースを隠す | AC9_OT_HidePiece | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | piece_hide.py | ツールチップ / 実行時の文 | Hide the selected pieces in the 3D view only. Still simulated, still collides, their seams still pull | 選んだピースを 3D ビューで隠すだけです。シミュレーションには含まれ、衝突も縫い目も効きます | AC9_OT_HidePieces / piece_hide.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | piece_hide.py | 項目名 | Others | ほかのピース | AC9_OT_HidePieces.unselected | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | piece_hide.py | ボタン名 | Show All | すべて表示 | AC9_OT_ShowAllPieces | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | piece_hide.py | ツールチップ | Show every hidden piece of this garment again (Alt+H also shows the objects Blender hid) | この服の隠したピースをすべて表示（Alt+Hは Blender で隠したオブジェクトも表示） | AC9_OT_ShowAllPieces | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | piece_hide.py | 報告 | {0} piece(s) hidden in 3D (still simulated) | {0} 枚を 3D で非表示（シミュレーションには含まれます） | piece_hide.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | piece_hide.py | 報告 | {0} piece(s) shown again | {0} 枚を再表示 | piece_hide.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | piece_hide.py / tool_tab.py / ui.py | ボタン名 | Hide | 隠す | AC9_OT_HidePieces / AC9_PT_ToolPiece / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | pin_gizmo.py | ツールチップ | How far the pin is turned about its center | ピンを中心のまわりにどれだけ回したか | pin_gizmo.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_gizmo.py | ツールチップ | Where the pin's center has gone from where Simulate started (it walks there) | シミュレートを始めた所から、ピンの中心がどれだけ動いたか（そこへ歩いて行きます） | pin_gizmo.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_gizmo.py / pin_list.py | パネル名 | AC9 Pin | AC9 ピン | AC9_PT_ToolPin / AC9_PT_ToolPinLive | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ツールチップ | Add an empty pin and choose it (while painting, the brush paints it at once) | 空のピンを足して選びます（塗っている間は、すぐそのピンを塗れます） | AC9_OT_pin_new | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | Choose Pin | ピンを選ぶ | AC9_OT_pin_select | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | Clear Paint | 塗りを消す | AC9_OT_pin_clear_paint / pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ツールチップ | Clear this pin's paint; the pin stays, empty, to paint again | このピンの塗りを消します。ピンは空で残り、塗り直せます | AC9_OT_pin_clear_paint | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | 画面の文 | empty | 空 | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | Erase | 消す | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | New Pin | 新しいピン | AC9_OT_pin_new | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | 画面の文 | No pin yet | ピンはまだありません | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | 画面の文 | Not painted yet | まだ塗っていません | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | Paint | 塗る | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | Paint in 3D | 3D で塗る | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | 画面の文 | Paint it again | 塗り直してください | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | Paint on Pattern | 型紙で塗る | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | 画面の文 | Painting: {0} | 塗っているピン: {0} | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | Remove Pin | このピンを外す | AC9_OT_pin_remove / pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ツールチップ | Remove this pin and its paint (Ctrl+Z brings it back) | このピンを塗りごと外します（Ctrl+Z で戻せます） | AC9_OT_pin_remove | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | 画面の文 | Resting: Simulate leaves it out | 休み中: シミュレートで使いません | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | Use Pin | ピンを効かせる | AC9_OT_pin_toggle | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ツールチップ | Use this pin in Simulate, or rest it: a resting pin keeps its paint and holds nothing | このピンをシミュレートで効かせるか、休ませます。休ませたピンは塗りを残したまま、何も留めません | AC9_OT_pin_toggle | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | ボタン名 | Hold in Place | その場に留める | AC9_OT_pin_hold | 2026-12-22 | 2026-12-22 | 未公開 | 未公開 |  |  |  |
| 新規 | pin_list.py | ツールチップ | Keep the cloth where this pin is. Off: the pin only moves the cloth, which falls again when you let go of it | このピンの場所に布を留めておきます。オフにすると、ピンは布を動かすだけになり、離すと布はまた落ちます | AC9_OT_pin_hold | 2026-12-22 | 2026-12-22 | 未公開 | 未公開 |  |  |  |
| 新規 | pin_list.py | 画面の文 | {0} is not in the pattern | {0} が型紙にありません | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py | 画面の文 | {0} pin(s) | ピン {0} 本 | pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py / pin_paint.py | ボタン名 | Remove All Pins | ピンを全部外す | AC9_OT_pin_clear / pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規・場所変更 | pin_list.py / pin_paint.py | 押せない理由 / 画面の文 | Stop the Simulate first | 先にシミュレートを止めてください | pin_list.py / pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_list.py / properties.py | ツールチップ | The pin's name, shown in the list and the run's log | ピンの名前。一覧と実行ログに出ます | Scene.ac9_pin_name / pin_list.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 場所変更 | pin_list.py / tool_tab.py | 画面の文 | Actions | 操作 | AC9_PT_ToolEdges / AC9_PT_ToolGarment / AC9_PT_ToolInternal / AC9_PT_ToolSeam / pin_list.py / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  | Tool タブの AC9 服全体（何も選んでいないとき）にも出る |
| 引き継ぎ・場所変更 | pin_list.py / tool_tab.py | 実行時の文 / 画面の文 | Pieces ({0}): {1} | ピース（{0}）: {1} | pin_list.py / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | pin_list.py / ui.py | ボタン名 | New | 新規 | pin_list.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | pin_live.py | 画面の文 | Move Pin | ピンを動かす | pin_live.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_live.py | 画面の文 | Turn Pin | ピンを回す | pin_live.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_live.py | 画面の文 | X / Y / Z: axis Click: keep Right click / Esc: cancel | X / Y / Z: 軸 クリック: 決める 右クリック / Esc: キャンセル | pin_live.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_paint.py | 報告 | ; not on the canvas: {0} | 。塗る面に入らなかったピース: {0} | pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_paint.py | tip | Finish painting the pins and keep them | ピンを塗り終えて残します | pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_paint.py | ボタン名 | Paint Pins | ピンを塗る | AC9_OT_pin_paint | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 英語変更 | pin_paint.py | tip / 実行時の文 | Paint where the garment is held, in the 3D view on all the pieces as placed or dressed. After a Simulate, selected pieces only when some are selected | 服を留める所を 3D の画面で塗ります。配置した形か着装した形の全部のピースに塗れます。シミュレートの後はピースを選んでいればそのピースだけ | pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  | Paint where the garment is held (a test feature), in the 3D view on all the pieces as placed or dressed. After a Simulate, selected pieces only when some are selected |  |
| 英語変更 | pin_paint.py | tip / 実行時の文 | Paint where the garment is held, in the pattern view on all the pieces laid out as the pattern | 服を留める所を型紙の画面で塗ります。型紙の並びの全部のピースに塗れます | pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  | Paint where the garment is held (a test feature), in the pattern view on all the pieces laid out as the pattern |  |
| 英語変更 | pin_paint.py | ツールチップ | Paint where the garment is held, on all the pieces. Press again to finish | 服を留める所を塗ります。全部のピースに塗れます。もう一度押すと塗り終えます | AC9_OT_pin_paint | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  | Paint where the garment is held (a test feature), on all the pieces. Press again to finish |  |
| 新規 | pin_paint.py | 報告 | Paint {0} on all the pieces: red holds, blue is free. Simulate keeps it | 全部のピースに {0} を塗ってください。赤は留める、青は自由。シミュレートで効きます | pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_paint.py | 報告 | Paint {0} on the garment: red holds, blue is free. Simulate keeps it | 服に {0} を塗ってください。赤は留める、青は自由。シミュレートで効きます | pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_paint.py | 報告 | Paint {0} on {1}: red holds, blue is free. Simulate keeps it | {1}に {0} を塗ってください。赤は留める、青は自由。シミュレートで効きます | pin_paint.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | pin_paint.py | ボタン名 | Pin Brush | ピンの筆 | AC9_OT_pin_brush | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 英語変更 | pin_paint.py | ツールチップ | Remove all the painted pins | 塗ったピンを全部外します | AC9_OT_pin_clear | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  | Remove all the painted pins (a test feature) |  |
| 引き継ぎ | place_candidate.py / placement.py | 報告 | The placement source changed; place the piece again | 配置の基準となる形が変わりました。配置をやり直してください | place_candidate.py / placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_candidate.py / placement.py | 画面の文 | {0} {1} not folded again: {2} | {0} {1} は折り直せませんでした: {2} | place_candidate.py / placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_check.py | 画面の文 | and {0} more pieces | ほか {0} 枚 | place_check.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | place_check.py | ツールチップ | Check the displayed placed and dressed pieces for body intrusion, cloth crossing, stretch and start-shape warnings. Nothing moves | 表示中の配置したピースと着装したピースについて、ボディの中への入り込み・布の交差・伸び・開始の形の注意を調べます。形は動かしません | AC9_OT_SimDiagnosePlaced | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_check.py | 報告 | Diagnosis could not finish: {0} | 診断を完了できませんでした: {0} | place_check.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_check.py | 押せない理由 / 画面の文 | Finish editing before Diagnose | 編集を確定してから診断してください | place_check.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | place_check.py | 画面の文 | {0}: inside the body {1}, through cloth {2} | {0}: ボディの中 {1}・布の交差 {2} | place_check.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_check.py / ui.py | パネル名 / ボタン名 | Diagnose | 診断 | AC9_OT_SimDiagnosePlaced / AC9_PT_SimDiagnosis | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | (folded after it, undone: {0}) | （後から折った分も戻しました: {0}） | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | (its pair {0} too) | （ペアの {0} も） | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | , side {0} moves | 、{0} 側が動く | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | -- this fold stretched it x{0:.2f}; use Diagnose to inspect the current shape | 。この折りによる伸び{0:.2f}倍。現在の形は診断で確認できます | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_fold.py | 報告 | AC9 cannot match the saved fold to the other half: {0} | 保存された折りを反対側に合わせられません: {0} | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_fold.py | 報告 | Cannot change Turns: later folds depend on this turn; its settings and shape were kept | 倒す側は変更できません。後から入れた折りがあるため、設定と形を保持しました | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | place_fold.py | 報告 | Cannot change Turns: the adjusted shape has vertex edits; its settings and shape were kept | 倒す側は変更できません。調整した形を Blender のモデリング機能で直してあるため、設定と形をそのままにしました | place_fold.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | place_fold.py | 報告 | Cannot change Turns: the saved shape before this turn is missing; its settings and shape were kept | 倒す側は変更できません。折る前の形が保存されていないため、設定と形をそのままにしました | place_fold.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_fold.py | 画面の文 | {0} does not cut {1} apart (it stops inside the piece): not folded when placed, its angle works while simulating | {0} は {1} を切り分けていません（ピースの中で止まっています）。配置では折らず、角度はシミュレート中に効きます | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 報告 / 画面の文 | {0} does not divide {1} | {0} は {1} を分けていません | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0} folded over {1} ({2:+.0f} deg): {3} vertices | {1} を軸に {0} を折りました（{2:+.0f}°）: 頂点 {3} 個 | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0} follows {1} (a pair): fold {1}'s line, both fold | {0} は {1} に付いていきます（ペア）。{1} の線を折れば両方が折れます | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0} follows {1} (a pair): set Turns to {2} | {0} は {1} に付いていきます（ペア）。「倒す側」を {2} にしてください | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0} is folded already and its shape before it is gone: Back to Placed Shape first | {0} は折ってあり、折る前の形が残っていません。先に「配置した形に戻す」を押してください | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0} is not a fold line of {1} | {0} は {1} の折り線ではありません | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0} is off | {0} はオフです | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0} is turned when the collar is placed (no Turns set): pick Turns A or B to fold it here | {0} は倒す側が未指定のため、衿を配置するときに折られます。ここで折るには倒す側 A か B を選んでください | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0} joins a pair's two pieces: not folded when placed, its angle works while simulating | {0} はペアの 2 枚をつなぐ線です。配置では折らず、角度はシミュレート中に効きます | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0} was laid on its edge (Band on Edge): Back to Placed Shape first | {0} は縁に載せてあります（「帯を縁に載せる」）。先に「配置した形に戻す」を押してください | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | place_fold.py | 画面の文 | {0}: set its fold angle first (Fold Angle) | {0}: 先に「折り角度」を入れてください | place_fold.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_fold.py | 画面の文 | {0}: the seam is gone | {0}: 縫い目がありません | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0}: too few points of {1} on it to fold about | {0}: {1} の点が少なすぎて、それを軸に折れません | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py | 画面の文 | {0}: {1} laid flat again | {0}: {1} を平らに戻しました | place_fold.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py / place_lay.py / place_seam.py | 画面の文 | {0} has no adjusted shape: Place it first | {0} には調整した形がありません。先に配置してください | place_fold.py / place_lay.py / place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_fold.py / place_lay.py / place_seam.py / place_settle.py / placement.py | 報告 / 画面の文 | {0} is not placed | {0} は未配置です | place_fold.py / place_lay.py / place_seam.py / place_settle.py / placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py | 画面の文 | (over {0} gaps where they are not sewn yet) | （まだ縫われていない隙間 {0} か所をまたいで） | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | place_lay.py | 画面の文 | ; inside the body {0}, through other cloth {1} | 。ボディの中 {0}、他の布との交差 {1} | place_lay.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_lay.py | 画面の文 | ; its sewn edge is {0:.2f} times its length | 。縫う相手の縁が帯の長さの {0:.2f} 倍です | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py | ボタン名 | Band on Edge | 帯を縁に載せる | AC9_OT_SimLayOnEdge | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py | 報告 | Band on Edge failed: {0} | 「帯を縁に載せる」に失敗しました: {0} | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | place_lay.py | ツールチップ | Choose target pieces, then lay the selected narrow bands on their sewn edges, extending the bands' width. Shift-click adds targets, A chooses all, Enter applies, Esc cancels. Other seams stay enabled for simulation | 寄せ先を指定し、選んだ細い帯をその縫い付けの縁に載せます（帯の幅方向にも広げます）。Shift+クリックで寄せ先を追加、A ですべて、Enter で適用、Esc でキャンセル。ほかの縫い目もシミュレーションでは引き続き有効です | AC9_OT_SimLayOnEdge | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_lay.py | 報告 | No solver Python: set it in the add-on's preferences | ソルバーの Python がありません。アドオンのプリファレンスで設定してください | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py | 画面の文 | {0} has a fold of 90 degrees or more: Band on Edge lays one layer | {0} には 90° 以上の折りがあります。「帯を縁に載せる」は 1 層だけを載せます | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py | 画面の文 | {0} is not a narrow band ({1} x {2}): Band on Edge lays bands (a rib); Part to Seam carries a part | {0} は細い帯ではありません（{1} × {2}）。「帯を縁に載せる」は帯（リブ）用、「縫い目へ寄せる」は部品用です | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py | 画面の文 | {0} is sewn on more than one long side: Band on Edge lays a band sewn along one edge | {0} は長い辺の 2 か所以上で縫われています。「帯を縁に載せる」は 1 辺に沿って縫われた帯用です | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py | 画面の文 | {0} laid on its edge to {1} | {0} を {1} の縁に載せました | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py | 画面の文 | {0} not laid: {1} | {0} は載せていません: {1} | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py | 画面の文 | {0} not laid: {1} triangles would be squashed flat | {0} は載せていません: 三角形 {1} 個が潰れるため | place_lay.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py / place_seam.py | 押せない理由 / 画面の文 | The selected piece is not placed: Place it first | 選んだピースは配置されていません: 先に配置してください | place_lay.py / place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_lay.py / place_seam.py | 画面の文 | {0} is not sewn to another piece | {0} は他のピースに縫われていません | place_lay.py / place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py / place_seam.py | 報告 / 押せない理由 / 画面の文 | {0} is part of the dressed garment: Back to Adjusted Shape it first (Placement) | {0} は着装した服の一部です。先に「調整した形に戻す」（配置）を押してください | place_lay.py / place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_lay.py / place_seam.py | 画面の文 | {0} placed by the pieces it is sewn to | {0} を縫い付ける相手のピースに合わせて配置しました | place_lay.py / place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_lay.py / place_seam.py / place_settle.py | 押せない理由 / 画面の文 | Select a piece first (on the pattern) | 先にピースを選んでください（型紙の上で） | place_lay.py / place_seam.py / place_settle.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_lay.py / place_settle.py | 画面の文 | ({0} affected vertices; use Diagnose to locate them) | （該当{0}頂点。場所は診断で確認できます） | place_lay.py / place_settle.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_lay.py / place_settle.py / shape_sync.py | 報告 / 画面の文 | {0}'s adjusted shape was edited vertex by vertex: Back to Placed Shape first | {0} の調整した形は頂点ごとに直してあります。先に「配置した形に戻す」を押してください | place_lay.py / place_settle.py / shape_sync.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_seam.py | 画面の文 | ; move {0} to its seams again | 。{0} をもう一度縫い目へ寄せてください | place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | place_seam.py | 画面の文 | ; {0} inside the body, {1} through other cloth; use Diagnose to locate them | 。ボディの中 {0}・他の布との交差 {1}。場所は「診断」で確認できます | place_seam.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | place_seam.py | ツールチップ | Choose target pieces, then fit the selected pieces to their enabled seams with those targets. Shift-click adds targets, A chooses all, Enter applies, Esc cancels. Other seams stay enabled for simulation | 寄せ先を指定し、その寄せ先との有効な縫い目へ選んだピースを寄せます。Shift+クリックで寄せ先を追加、A ですべて、Enter で適用、Esc でキャンセル。ほかの縫い目もシミュレーションでは引き続き有効です | AC9_OT_SimMoveToSeam | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_seam.py | ボタン名 | Part to Seam | 縫い目へ寄せる | AC9_OT_SimMoveToSeam | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 訳変更 | place_seam.py | 報告 | Part to Seam canceled: {0}. Original shapes kept | 「縫い目へ寄せる」を元に戻しました: {0}。操作前の形のままです | place_seam.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_seam.py | 画面の文 | {0} follows {1} (a pair): Part to Seam on {1}, both move | {0} は {1} に付いていきます（ペア）。{1} で「縫い目へ寄せる」を使えば両方が動きます | place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_seam.py | 画面の文 | {0} is not placed and not sewn to a placed piece: Place it first | {0} は配置されておらず、配置したピースにも縫われていません。先に「配置」してください | place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_seam.py | 画面の文 | {0} kept its shape, carried near {1}: sewn on, it would stretch {2:.1f} x. Gap {3}, the seams close while simulating | {0} は形を保って {1} の近くへ運びました: 縫い目に乗せると {2:.1f} 倍に伸びます。隙間 {3}、縫い目はシミュレーションで閉じます | place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | place_seam.py | 画面の文 | {0} not moved: sewn on, it would stretch {1:.1f} x, and carried near {2} it would go into the body or through cloth (inside the body {3} -> {4}, through other cloth {5} -> {6}). Choose fewer targets, or move it nearer by hand | {0} は動かしませんでした: 縫い目に乗せると {1:.1f} 倍に伸び、{2} の近くへ運ぶとボディや他の布に入ります（ボディの中 {3} → {4}、他の布との交差 {5} → {6}）。寄せ先を減らすか、ビューで近づけてください | place_seam.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | place_seam.py | 画面の文 | {0} not moved: triangles would be squashed flat. Move it nearer by hand, or turn the far seams Off | {0} は動かしませんでした: 三角形が潰れます。ビューで近くへ動かすか、遠い縫い目をオフにしてください | place_seam.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_seam.py | 画面の文 | {0} sewn onto {1}: gap {2}, stretch {3:.2f} (Overlays > Stretch) | {0} を {1} の縫い目へ寄せました: 隙間 {2}、伸び {3:.2f}（オーバーレイ > 伸び） | place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_seam.py | 画面の文 | {0}'s placed object has lost its layout points: Back to Placed Shape first | {0} の配置オブジェクトの配置点が失われています。先に「配置した形に戻す」を押してください | place_seam.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_settle.py | 報告 | ; {0} crosses its pair {1}, which moves with it: Unlink the pair, then Move Outside on the one on top | 。{0} はペアの {1} と交差しています（一緒に動くので整えるでは離せません）。ペアの連動を切って、上に来る方で「外側へ重ねる」を押してください | place_settle.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_settle.py | ボタン名 | Settle | 整える | AC9_OT_SimSettle | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_settle.py | ツールチップ | Tidy selected placed pieces without physics. Use Diagnose afterwards to inspect the remaining intrusion and crossings | 選んだ配置ピースを物理計算なしで整えます。残った侵入や交差は、その後に診断で確認できます | AC9_OT_SimSettle | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_settle.py | 押せない理由 / 画面の文 | Works on adjusted shapes: Place it, or Back to Adjusted Shape on the garment | 調整した形に使います。配置するか、着装した服の上なら「調整した形に戻す」を押してください | place_settle.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | place_settle.py | 画面の文 | {0} settled: inside the body {1} -> {2}, through other cloth {3} -> {4} | {0} を整えました: ボディの中 {1} → {2}、他の布との交差 {3} → {4} | place_settle.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_targets.py | 報告 | Choose a sewn target for: {0} | 縫い目でつながる寄せ先を指定してください: {0} | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_targets.py | 画面の文 | Choose at least one target piece | 寄せ先を1つ以上指定してください | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_targets.py | 報告 | Choose target pieces first: start this tool from its button | 先に寄せ先を指定してください。このツールのボタンから開始します | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | place_targets.py | 画面の文 | Choose targets: click; Shift-click add/remove; A all; Enter apply; Esc cancel | 寄せ先をクリック。Shift: 追加・解除 / A: すべて選ぶ / Enter: 適用 / Esc: キャンセル | place_targets.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_targets.py | 画面の文 | Click a piece with an enabled seam to the moving pieces | 動かすピースと有効な縫い目でつながる相手をクリックしてください | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | place_targets.py | 画面の文 | Click target; Shift-click add/remove; A all; Enter apply; Esc cancel | 寄せ先をクリック。Shift: 追加・解除 / A: すべて選ぶ / Enter: 適用 / Esc: キャンセル | place_targets.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_targets.py | 報告 | Moving pieces and their following pair cannot be targets | 動かすピースと追従するペアは寄せ先にできません | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | place_targets.py | 画面の文 | Moving: {0} | 動かすピース: {0} | place_targets.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | place_targets.py | 報告 | No enabled external seam for: {0} | 別のピースとつながる有効な縫い目がありません: {0} | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_targets.py | 画面の文 | None chosen | 未選択 | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_targets.py | 画面の文 | Pair follows: {0} | ペアが追従: {0} | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_targets.py | 報告 | Place the moving pieces first | 動かすピースを先に配置してください | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・訳変更 | place_targets.py | 報告 | Select placed pieces to move; use Back to Adjusted Shape for dressed pieces | 動かす配置済みのピースを選んでください。着装したピースは先に「調整した形に戻す」を使います | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | place_targets.py | 報告 | Targets must share an enabled seam with a moving piece | 動かすピースと有効な縫い目でつながる相手を指定してください | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | place_targets.py | 画面の文 | Targets: {0} | 寄せ先: {0} | place_targets.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placed_view.py | 報告 | {0}: retained shapes conflict; previous shapes kept. Use Back to Placed Shape to discard them and place this piece again | {0}: 保存した形が今の形と食い違うため、元の形のままにしました。「配置した形に戻す」で、保存した形とBlender のモデリング機能で直した形を捨てて配置し直せます | placed_view.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placed_view.py | 報告 | {0}: the pattern mesh changed after Part to Seam; its prepared shape was kept but cannot be restored. Undo the pattern change or place the piece again | {0}: 縫い目へ寄せた後に型紙のメッシュが変わっています。準備した形は残っていますが、復元できません。型紙の変更を元に戻すか、配置し直してください | placed_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placed_view.py | 報告 | {0}: this file has no shape saved before Part to Seam. Undo that move or use Back to Placed Shape to place it again (hand moves are lost) | {0}: このファイルには縫い目へ寄せる前の形が残っていません。寄せる操作を元に戻すか、「配置した形に戻す」で配置し直してください（ビューで動かした位置は消えます） | placed_view.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | 報告 | , {0} moved by hand kept | 、ビューで動かした {0} 個はそのまま | placement.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | 報告 | ; hand moves of {0} dropped | 。{0} のビューで動かした位置を消しました | placement.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 報告 | ; moved to mirror their pair (placed apart before; Unlink Pair to move them apart): {0} | 。ペアのミラーの位置へ移しました（前は別々に置かれていました。別々に動かすには「連動を切る」）: {0} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 報告 | ; shown again: {0} (hidden in the Outliner) | 。再表示: {0}（アウトライナーで隠れていた） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 報告 | ; {0} added guides kept | 。追加したガイド {0} 本は残しました | placement.py | 2026-12-09 | 2026-12-09 | 0.7.0 | 0.7.0 | 2026-12-09 |  |  |
| 引き継ぎ | placement.py | 報告 | ; {0} placed objects made again on the new guides, with their moves | 。{0} 個の配置済みオブジェクトを新しいガイドで作り直しました（移動量つき） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | ツールチップ | Add the garment's mirror center to the selection: G moves it (the other side of each pair laid flat goes the opposite way), or, with the pieces, the whole garment | 服のミラーの中心を選択に足します。G で動かすと、平らに置いた各ペアの反対側が逆へ動きます。ピースと一緒に動かすと服ごと動きます | AC9_OT_SimCenterSelect | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | ボタン名 | Align to Center | 中心にそろえる | AC9_OT_SimCenterAlign | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | All placed pieces flat where they are? | 置いたピースを全部その場で平らにしますか？ | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 報告 | back to the placed shape: {0} | 配置した形に戻しました: {0} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 画面の文 | center line of the face | 面の中心線 | placement.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | placement.py | 画面の文 | center of the face | 面の中心 | placement.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | placement.py | 報告 | Could not find the body's levels (upright, facing -Y?): {0} | ボディの採寸位置を見つけられませんでした（直立して -Y 向きですか？）: {0} | placement.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | 画面の文 | Ctrl: no snapping | Ctrl: スナップなし | placement.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 画面の文 | edits in Edit Mode dropped (moves kept): {0} | 編集モードでの編集を捨てました（移動は残す）: {0} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | edits in Edit Mode of {0} dropped | {0} の編集モードでの編集を捨てました | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | Esc / right click: cancel | Esc / 右クリック: キャンセル | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | ボタン名 | Flip Over | 裏返す | AC9_OT_SimFlipOver | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | placement.py | ボタン名 | Flip Up/Down | 上下を入れ替え | AC9_OT_SimFlipUpDown | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 報告 | Flipped over: {0} | 裏返しました: {0} | placement.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | placement.py | 報告 | Flipped up/down: {0} | 上下を入れ替えました: {0} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | ツールチップ | Forget the pair and both links, keeping the current patterns and 3D shapes | 現在の型紙と3Dの形を保ち、相手の指定と両方の連動を解除します | AC9_OT_SimUnpair | 2026-12-02 | 2026-12-02 | 0.6.0 | 0.6.0 | 2026-12-02 |  |  |
| 引き継ぎ | placement.py | 画面の文 | laid on its edge | 縁に沿わせた形 | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 画面の文 | Lay all {0} placed pieces flat where they are? Hand moves are dropped; Ctrl+Z restores the change | 配置したピース {0} 枚を全部その場で平らにしますか？ ビューで動かした位置は消えます。Ctrl+Z で戻せます | placement.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 押せない理由 / 画面の文 | Lay the piece flat first | 先にピースを平らに置いてください | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | placement.py | ツールチップ | Lay the selected pieces flat where they are: each keeps its place and turn in 3D, unrolled from its guide (or the garment) into the plane under its center. Nothing selected: every placed piece, after a question. Their hand moves and edits made on the adjusted shape are dropped; Ctrl+Z restores the change | 選んだピースを、その場で平らにします。3D での位置と向きはそのままで、ガイド（または着装した服）から中心の下の平面へ広げます。何も選んでいないときは、確認のあとで配置したピース全部。ビューで動かした位置と、調整した形に Blender のモデリング機能で加えた変更は消えます。Ctrl+Z で戻せます | AC9_OT_SimClearPlacement | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 画面の文 | Lay {0} piece(s) flat on {1} | ピース {0} 枚を {1} の上に平らに配置 | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | placement.py | 画面の文 | Left and right pieces overlap. Adjust the guides' radius or position: {0} | 左右のピースが重なっています。ガイドの半径か位置を調整してください: {0} | placement.py | 2026-12-16 | 2026-12-16 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・訳変更 | placement.py | ボタン名 | Make Placed Shapes | 調整した形を作る | AC9_OT_SimShowPlaced | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
|  | placement.py | ツールチップ | Make the placed pieces' start shapes in the scene as objects when they have none (no button: Place and the guides found again make them; for scripts). Pieces already moved by hand are kept | 調整した形がまだ無いピースについて、その形をシーンのオブジェクトとして作ります（スクリプト用。ボタンは無く、配置とガイドの取り直しで自動で作られます）。ビューで動かしたピースはそのまま残します | AC9_OT_SimShowPlaced | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | ツールチップ | Make the six guides found on the Body again (torso, neck, arms, legs), hand edits of them dropped; the guides you added stay as they are. The avatar must stand upright, facing -Y | ボディで見つけた 6 本のガイド（胴・首・腕・脚）を作り直します。6 本を手で直した分は戻ります。追加したガイドはそのまま残ります。アバターはまっすぐ立って −Y を向いている必要があります | AC9_OT_SimDetectGuides | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | placement.py | ツールチップ | Mirror front to back (across Y: the garment's center laid flat, the body's on the body) | 前後にミラー（Y。平らに置いた物は服の中心、ボディの上はボディの中心） | AC9_OT_SimPair.plane / AC9_OT_SimPairPlane.plane | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | ツールチップ | Mirror left to right (across X: the garment's center laid flat, the body's on the body) | 左右にミラー（X。平らに置いた物は服の中心、ボディの上はボディの中心） | AC9_OT_SimPair.plane / AC9_OT_SimPairPlane.plane | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | ツールチップ | Mirror the selected piece's pair laid flat about the garment's center instead of the body's center or its own plane (a pair from an older file). Makes the center when there is none yet, at the middle of the two sides: the other side moves to the mirror image about the center | 平らに置いたペアを、ボディの中心や自分の面（古いファイルのペア）ではなく服の中心でミラーします。中心がまだ無ければ 2 枚の真ん中に作ります。反対側は中心を挟んだミラーの位置へ動きます | AC9_OT_SimCenterAlign | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | ツールチップ | Mirror the selected piece's pair left to right or front to back in 3D. A Mirror Copy's mirrored piece is turned upside down in the pattern for front to back; a Pair's pattern stays as drawn and its other piece is placed the right way up | 選んだピースのペアを 3D で左右か前後にミラーします。ミラーコピーのペアは、前後にすると型紙のミラー側のピースが上下逆になります。ペアボタンでつないだペアは型紙をそのままにし、相手を正しい向きで置きます | AC9_OT_SimPairPlane | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 報告 | Mirrored about the center: {0} | 中心でミラーしました: {0} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | ボタン名 | Move Outside | 外側へ重ねる | AC9_OT_SimMoveOutside | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | ボタン名 | Move Placed Piece | 配置したピースを移動 | AC9_OT_SimSetPose | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 訳変更 | placement.py | ツールチップ | Move the selected pieces 8 mm outward, keeping their shape. A pair moves with its mirror. Press again to move them farther. Pieces that land in the body or through other cloth are moved anyway, and said | 選んだピースを形はそのまま 8 mm 外へ動かします。左右ペアはミラー側も一緒に動きます。もう一度押すとさらに外へ動きます。ボディや別の布にめり込んでも動かし、そのことを知らせます | AC9_OT_SimMoveOutside | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | Move {0} | {0} を移動 | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | Move {0} flat piece(s) on {1} | 平らに置いたピース {0} 枚を {1} の上で移動 | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | Move {0} placed piece(s) on {1} ({2:+.0f} deg, {3}) | 置いたピース {0} 枚を {1} の上で移動（{2:+.0f}°、{3}） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 報告 | Moved outside: {0} | 外に出しました: {0} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | moved to its seams | 縫い目へ寄せた形 | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | moved to mirror their pair (placed apart before; Unlink Pair to move them apart): {0} | ペアのミラーの位置へ移しました（前は別々に置かれていました。別々に動かすには「連動を切る」）: {0} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 押せない理由 / 画面の文 | No mirror center yet (made with the first pair laid flat) | ミラーの中心はまだありません（平らに置いた最初のペアで作られます） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | placement.py | 報告 | No standing person found on the body (upright, facing -Y?): add guides on it with Add from 2 Points | ボディに直立した人の形が見つかりません（直立して -Y 向きですか？）。「2 点で追加」でガイドを足してください | placement.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | 報告 | No standing person found on the body: the added guides were kept | ボディに立った人の形が見つからないため、追加したガイドはそのままです | placement.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | placement.py | 報告 | not in 3D, left as they were: {0} | 3D に置かれていないので変えません: {0} | placement.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 画面の文 | not reset ({0}) | リセットしていません（{0}） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | ツールチップ | Pair two selected pieces with independent patterns and linked 3D placement, including hand movement. Again on a pair: unpair | 選んだ 2 枚をペアにします。型紙の形は別々、3D 配置（ビューで動かした位置・向きも含む）は連動します。ペアにもう一度実行するとペア解除します | AC9_OT_SimPair | 2026-12-02 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | ボタン名 | Place | 配置 | AC9_OT_SimPlace | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | ツールチップ | Place the active piece's Pair partner (or its twin set apart by Unlink) as its mirror image once: where the active one is and how it is moved and turned, mirrored. It does not follow afterwards. Front / back pieces laid flat: also sets their mirror plane to the middle of the two | アクティブなピースのペアの相手（または連動を切ったペア）を、ミラー像として一度だけ配置します。アクティブなピースの位置と移動・回転量をミラーで写します。その後は連動しません。平らに置いた前後のペアでは、ミラー面も 2 枚の真ん中に置き直します。 | AC9_OT_SimMirrorPose | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 押せない理由 / 画面の文 | Place the piece first | 先にピースを配置してください | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | Place the piece on a guide first | 先にガイドへ配置してください | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | ツールチップ | Place the selected pieces: press on a guide round the avatar, drag to slide them round and along it, release to keep. Several pieces go side by side | 選んだピースを配置します。アバターのまわりのガイドを押し、ドラッグでまわりや沿う方向にスライドし、離して確定します。複数のピースは横に並びます | AC9_OT_SimPlace | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | Place {0} piece(s) on {1} ({2}) | ピース {0} 枚を {1} に配置（{2}） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | Place {0} piece(s): move over a guide or a surface | {0} 個のピースを配置: ガイドか面の上に移動してください | placement.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | Place {0} piece(s): move over a guide, a surface or the ground | {0} 個のピースを配置: ガイド・面・地面の上に移動してください | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | placed objects not made ({0}): place the pieces again | 調整した形を作れませんでした（{0}）: ピースを置き直してください | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | placed objects not made again ({0}): place the pieces again | 配置済みオブジェクトを作り直せませんでした（{0}）: ピースを置き直してください | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 報告 | Placed {0} piece(s) on {1} | ピース {0} 枚を {1} に配置しました | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | ツールチップ | Rebuild the selected pieces (nothing selected: all) as their placed shapes from the current placement settings, on a guide or laid flat. Discard hand moves and vertex edits. Pieces on the dressed garment first leave the dressed result | 選んだピース（何も選んでいなければ全部）を、今の配置の設定から配置した形に作り直します（ガイド上・平置きの両方）。ビューで動かした位置と頂点の編集は消えます。着装中のピースは、先に着装の結果から外れます | AC9_OT_SimResetPlaced | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | 報告 | Relinking this placement would replace local shape edits; keep the edited piece as the reference | ペアの連動を戻すと、相手側のBlender のモデリング機能で直した形が消えます。形を直したほうのピースを選んで連動してください | placement.py | 2026-12-02 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | 画面の文 | Remove all {0} placed pieces from 3D? Their placement and hand edits are dropped; Ctrl+Z restores the change | 配置したピース {0} 枚を全部 3D から外しますか？ 配置とBlender のモデリング機能で直した形は消えます。Ctrl+Z で戻せます | placement.py | 2026-12-08 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | ツールチップ | Remove selected pieces from 3D so they can be placed again. Nothing selected: every placed piece, after a question. Linked pairs return together. Keep the 2D patterns, internal lines, fold settings, seams and fabrics; discard their 3D placement and hand edits. Ctrl+Z restores the change | 選んだピースを 3D から外し、配置し直せる状態に戻します。何も選んでいなければ、確認してから配置したピース全部が対象です。連動中のペアは両側が対象です。型紙・内部線・折りの設定・縫い目・生地は残り、3D の配置とBlender のモデリング機能で直した形は消えます。Ctrl+Z で元に戻せます | AC9_OT_SimUnplace | 2026-12-01 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 | Remove selected pieces from 3D so they can be placed again. Linked pairs return together. Keep the 2D patterns, internal lines, fold settings, seams and fabrics; discard their 3D placement and hand edits. Select pieces first. Ctrl+Z restores the change | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 画面の文 | reset {0} (the next Simulate run sews it on from here) | {0} をリセットしました（次のシミュレートはここから縫い付けます） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | placement.py | 画面の文 | Return all placed pieces to unplaced? | 置いたピースを全部未配置に戻しますか？ | placement.py | 2026-12-08 | 2026-12-08 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | placement.py | 押せない理由 / 画面の文 | Select a pair laid flat that does not mirror about the garment's center | 服の中心でミラーになっていない、平らに置いたペアを選んでください | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 押せない理由 / 画面の文 | Select a piece of a pair | ペアのピースを選んでください | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 押せない理由 / 画面の文 | Select a placed pair (both sides On) | 配置済みのペアを選んでください（両側とも On） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 押せない理由 / 画面の文 | Select two pieces | ピースを 2 枚選んでください | placement.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | placement.py | 押せない理由 / 画面の文 | Set the body first (Body panel) | 先にボディを設定してください（ボディパネル） | placement.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 |  | 外側へ重ねるがグレーのときの理由 |
|  | placement.py | ツールチップ | Set Wrap, Bottom of the selected open placed pieces from their pattern: a fan-shaped piece (a flared skirt's panel) rolled into a cone with its top edge level. Their pairs follow | 筒にしない配置済みのピースの「下端の巻き」を型紙から決めます。扇形のピース（フレアスカートのピースなど）を、上端が水平になる円錐に巻きます。ペアも付いてきます | AC9_OT_SimFitWrap | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | ツールチップ | Swap the selected pair's sides: each piece goes where its partner was (a hand move and folds stay with the place; a shape moved to its seams, laid on its edge or edited in Edit Mode is made again) | 選んだペアの左右を入れ替えます。それぞれのピースが相手のいた場所へ移ります（ビューで動かした量と折りはその場所に残ります。縫い目へ寄せた形・縁に載せた形・編集モードで直した形は作り直します） | AC9_OT_SimSwapSides | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 報告 | Swapped sides: {0} | 左右を入れ替えました: {0} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | placement.py | 画面の文 | The left and right guides overlap, so the pieces were cut at the center ({0} pieces) | 左右のガイドが重なっているため、中心で分けました（ピース {0} 枚） | placement.py | 2026-12-16 | 2026-12-16 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | placement.py | 報告 | The selected objects do not identify any pieces; nothing was changed | 選んだオブジェクトから対象ピースを特定できないため、変更しませんでした | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | ツールチップ | Tilt the selected placed pieces 180 degrees more about the line round their guide: upside down, a collar's outer edge next to the neck (again: back). Their pairs follow | 選んだ配置済みのピースを、ガイドまわりの線を軸にさらに 180° 倒します（上下逆。衿の外周が首の側に来ます。もう一度押すと戻ります）。ペアも付いてきます | AC9_OT_SimFlipUpDown | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | ツールチップ | Toggle 3D placement together; relinking mirrors the selected piece's placement and hand movement onto its partner. Pattern linking is separate | 3D 配置の連動を切り替えます。連動を戻すと、選んだ側の配置（ビューで動かした位置・向きも含む）を相手へミラーで写します。型紙の形の連動は別に設定します | AC9_OT_SimUnlinkPair | 2026-12-02 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 項目名 | Turn (deg) | 回転 (°) | AC9_OT_SimSetPose.rot | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | ボタン名 | Turn 90 | 90° 回す | AC9_OT_SimTurnFlat90 | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | ツールチップ | Turn the selected pieces laid flat 90 degrees more on the face they lie on (counter-clockwise seen from that side). Their pairs follow | 平らに置いたピースを、置いた面の上でさらに 90° 回します（その面の側から見て左回り）。ペアも付いてきます | AC9_OT_SimTurnFlat90 | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | placement.py | ツールチップ | Turn the selected placed pieces over where they are: one laid flat shows its back (on a guide's face it goes to the other side of the face), one round a guide goes onto the inside of it, its face in (a lining), or back out. Their pairs follow | 選んだ配置済みのピースをその場で裏返します。平らに置いたピースは裏が上に（ガイドの面の上なら面の反対側へ）、ガイドに巻き付けたピースはガイドの内側へ表を内向きにして（裏地）、もう一度で外側へ。ペアも付いて来ます | AC9_OT_SimFlipOver | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | placement.py | 報告 | Turned 90 degrees: {0} | 90° 回しました: {0} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | ツールチップ | Type how far the active placed piece is moved (mm) and turned (degrees, about its own middle) from where its placement put it. A mirrored pair's other half follows | アクティブな配置済みピースを、配置された位置からどれだけ移動（mm）・回転（度、ピース自身の中心まわり）するか入力します。ミラーのペアのもう片方も連動します | AC9_OT_SimSetPose | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | ボタン名 | Unlink Pair | 連動を切る | AC9_OT_SimUnlinkPair | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 画面の文 | Wrap is for open pieces on a guide | 巻きは、ガイドに配置した筒にしないピースに使います | placement.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | placement.py | 画面の文 | {0:.0f} deg line | {0:.0f}° の線 | placement.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ | placement.py | 画面の文 | {0:.0f} deg, {1} | {0:.0f}°、{1} | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 報告 | {0} / {1}: mirrored {2} | {0} / {1}: {2}でミラーしました | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 報告 | {0} / {1}: paired ({2} placed as {3}'s mirror image) | {0} / {1}: ペアにしました（{2} を {3} のミラー像として配置） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | placement.py | 報告 | {0} / {1}: placement linked | {0} / {1}: 3D配置を連動しました | placement.py | 2026-12-01 | 2026-12-02 | 0.6.0 | 0.6.0 | 2026-12-02 | {0} / {1}: unpaired |  |
|  | placement.py | 報告 | {0} / {1}: placement unlinked | {0} / {1}: 3D配置の連動を切りました | placement.py | 2026-12-01 | 2026-12-02 | 0.6.0 | 0.6.0 | 2026-12-02 | {0} / {1}: unpaired |  |
|  | placement.py | 報告 | {0} added guides kept | 追加したガイド {0} 本はそのまま | placement.py | 2026-12-10 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 | {0} added guides measured again |  |
| 引き継ぎ | placement.py | 報告 | {0} and {1} differ in size by more than 10 %: paired anyway | {0} と {1} はサイズが 10 % 以上違いますが、そのままペアにしました | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 報告 | {0} guides kept on the body: | ボディに残したガイド {0} 個: | placement.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 報告 | {0} guides: | ガイド {0} 本: | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | {0} is drawn as {1}'s mirror image the other way up: placed to match | {0} は {1} のミラー像を上下（または左右）逆に描いてあります。向きを合わせて置きました | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 報告 | {0} piece(s) laid flat where they are | ピース {0} 枚をその場で平らにしました | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 画面の文 | {0} piece(s) lose their hand moves (and a dressed result is taken off; Ctrl+Z brings it back). Select pieces first to put back only those | ピース {0} 枚の、ビューで動かした位置が消えます（着装の結果があれば外します。Ctrl+Z で戻せます）。一部だけ戻すときは先にピースを選んでください | placement.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 報告 | {0} piece(s) returned to unplaced | {0} ピースを未配置に戻しました | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 報告 | {0} placed as {1}'s mirror image | {0} を {1} のミラーとして配置しました | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 報告 | {0} placed object(s) made | 配置オブジェクトを {0} 個作りました | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 報告 | {0} {1} out | {0} を {1} 外へ | placement.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ | placement.py | 画面の文 | {0}: adjusted shape, the next Simulate run sews it on from there | {0}: 調整した形です。次のシミュレートでここから縫い付けます | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | placement.py | 報告 | {0}: mirrored that way already | {0}: すでにその向きでミラーです | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py | 画面の文 | {0}: which end of its closure goes on top is not set (AC9 Piece's Ends: Left on Top or Right on Top): its ends may cross when sewn | {0}: どちらの端が上か決まっていません（AC9 ピースの両端で「左端が上」か「右端が上」を選びます）。縫うと端が交差することがあります | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py | 画面の文 | {0}: Wrap, Bottom {1}% | {0}: 下端の巻き {1}% | placement.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py | 報告 / 画面の文 | {0}: {1} dropped (placed again) | {0}: {1}は外れました（置き直したため） | placement.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py / tool_tab.py | ボタン名 / 実行時の文 / 画面の文 | Back to Flat | 平面に戻す | AC9_OT_SimClearPlacement / placement.py / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 | 2026-12-15 |  | 同上 |
|  | placement.py / tool_tab.py | ボタン名 / 実行時の文 | Back to Placed Shape | 配置した形に戻す | AC9_OT_SimResetPlaced / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 | 2026-12-15 |  | 同上 |
| 引き継ぎ | placement.py / tool_tab.py | ボタン名 | Fit to Pattern | 型紙に合わせる | AC9_OT_SimFitWrap / AC9_PT_ToolPiece | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py / tool_tab.py | ボタン名 | Mirror Placement | 配置をミラー | AC9_OT_SimMirrorPose / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | placement.py / tool_tab.py | ボタン名 / 実行時の文 | Pair | ペア | AC9_OT_SimPair / AC9_PT_ToolPiece / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py / tool_tab.py | ボタン名 / 実行時の文 | Return to Unplaced | 未配置に戻す | AC9_OT_SimUnplace / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 | 2026-12-15 |  | 同上 |
|  | placement.py / tool_tab.py | ボタン名 | Select Center | 中心を選ぶ | AC9_OT_SimCenterSelect / tool_tab.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | placement.py / tool_tab.py | ボタン名 | Swap Sides | 左右を入れ替え | AC9_OT_SimSwapSides / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | placement.py / tool_tab.py | ボタン名 | Unpair | ペア解除 | AC9_OT_SimUnpair / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 | 2026-12-02 |  |  |
|  | placement.py / ui.py | ボタン名 | Rebuild Auto Guides | 自動のガイドを作り直す | AC9_OT_SimDetectGuides / AC9_PT_SimBody | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | prepare_build.py | 報告 | Preparation failed; obstacle restoration failed: {0} | 準備に失敗し、コリジョンの復元にも失敗しました: {0} | prepare_build.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | prepare_build.py | 報告 | Prepared; temporary resource cleanup failed: {0} | 準備はできました。一時データの片付けに失敗しました: {0} | prepare_build.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | A floor at Z = 0 the cloth lands on, in every run (nothing is added to the scene). For bags and other items without an avatar | Z = 0 に布が着地する床を置きます。どのシミュレーションでも効きます（シーンには何も足しません）。アバターのないバッグなどに | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Active Button | アクティブなボタン | Scene.ac9_button_active | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | properties.py | ツールチップ | Active Pin | 今のピン | Scene.ac9_pin_active | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
|  | properties.py | ツールチップ | Add a collision object: pick it with the eyedropper or by name | コリジョンを追加します。スポイトか名前で選びます | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | Button Style | ボタンの種類 | Scene.ac9_button_style | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Change the material's base color; all pieces sharing this material change together | マテリアルのベースカラーを変更します。同じマテリアルを共有するピースはすべて変わります | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Color the cloth by how far it is stretched from its pattern: yellow from 1.05, red at 1.5, blue where squashed | 型紙からどれだけ伸びているかで布を色分けします: 1.05 倍から黄、1.5 倍で赤、縮んだ所は青 | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Color the cloth's face blue and its back red. The face is the side the pattern is seen from | 布の表を青、裏を赤で塗ります。表は型紙を見ている側です | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | Depth | 奥行き | Scene.ac9_guide_depth | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | properties.py | ツールチップ | Distance between the cloth's points in mm, the triangle size (smaller: finer, slower) | 布の点どうしの間隔（mm）、三角形の大きさ（小さいほど細かく、遅くなります） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Draw the selected pieces with their fabric's thickness (display only). Off for a piece folded flat on itself, where the two layers' thickness runs into each other | 選んだピースを生地の厚みつきで描画します（表示のみ）。裏どうしで平らに折り重ねたピースでは、2 枚の厚みがぶつかるのでオフにします | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | Each pattern edit changes the dressed garment and the adjusted shapes at once. Off: they wait until Update 3D or the next simulation, and the pattern can be edited without waiting | 型紙を直すたびに、着装した服と調整した形をすぐ直します。オフ: 「3D を更新」か次のシミュレーションまで 3D は変わらず、その間も型紙の編集を続けられます | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | End Taper | 終端の減衰 | Scene.ac9_iline_end_taper | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | Experimental solver for Simulate: 2 substeps with a correction. Static body only; may be slower and does not guarantee more realistic drape. Off restores your Native setting. Phase and Local Sim are unchanged | シミュレート用の試験中の方式。2 分割と補正を使います。静止したボディのみ対応。遅くなる場合があり、現実的な落ち感を保証しません。オフで元の Native の設定に戻ります。フェーズシム・ローカルシムは変わりません | properties.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | Fabric weight in g/m² (wool suiting about 250-280, shirting 100-140) | 生地の目付（g/m²）（ウールのスーツ地で約 250〜280、シャツ地で 100〜140） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Flexural rigidity in µN·m, as a cantilever (FAST B) measures it (shirting 2.5-13, wool suiting 11-25, fused collars far more). Below about 12 the 6 mm mesh is too coarse: use 4 mm | 曲げ剛性（µN·m）、カンチレバー法（FAST B）で測った値（シャツ地 2.5〜13、ウールのスーツ地 11〜25、接着芯の衿はもっと大きい）。約 12 未満では 6 mm のメッシュは粗すぎます。4 mm を使ってください | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | How far the bottom of the selected open pieces bends round their guide. Less than Wrap lays the bottom flatter, round a cone (a long skirt's hem clear of its other panels); never stretched. Their pairs follow | 筒にしない選んだピースの下端をガイドにどれだけ巻くか。巻きより小さくすると下ほど平らになり、円錐に巻きます（ロングスカートの裾がほかのピースと重ならないように）。型紙は伸ばしません。ペアも付いてきます | properties.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | properties.py | ツールチップ | How far the selected closed pieces are stretched round (1.00: their own length, not stretched). They are never stretched by themselves: what is in the body is red | 筒にする選んだピースを周方向にどれだけ伸ばすか（1.00 でピースの長さのまま、伸ばしません）。勝手に伸ばすことはなく、ボディに入った所を赤で示します | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | How far the selected lapped pieces' two ends go over each other (0: they meet). Longer than once round wraps it twice at most. Auto takes it from the seam or the button joining its ends | 選んだピースの両端がどれだけ重なるか（0 で突き合わせ）。1 周より長いと最大 2 重まで巻きます。自動では、両端をつなぐ縫い目かボタンから決めます | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | How far the selected open pieces bend round their guide: 100% round its cylinder, 0% flat where placed. Their top stays on the guide; never stretched. Their pairs follow | 選んだ開いたピースをガイドにどれだけ巻くか。100% でガイドの円柱に沿わせ、0% で置いた所に平らに置きます。上端はガイドに付いたまま、型紙は伸ばしません。ペアも付いてきます | properties.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | How far the selected pieces laid flat are turned on the face they lie on, in degrees: 0 = the pattern's top up the face (on the ground: toward +Y), 90 = turned counter-clockwise. Where they lie stays. Their pairs follow | 平らに置いたピースが、置いた面の上でどれだけ回っているか（°）。0 で型紙の上が面の上向き（床なら +Y 向き）、90 で左回りに 90°。置いた場所は変わりません。ペアも付いてきます | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | properties.py | ツールチップ | How far the selected placed pieces are tilted about the line round their guide through their center, in degrees: 90 lays the top flat out, 180 turns them upside down (a collar's outer edge next to the neck). The part tilted out is stretched round. Their pairs follow | 選んだ配置済みのピースを、中心を通るガイドまわりの線を軸に何度倒すか。90 で上側が外へ水平に、180 で上下逆（衿の外周が首の側）。外へ倒れた部分は周方向に伸びます。ペアも付いてきます | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | How hard the smooth brush presses the cloth down and carries it along (the cloth's physics stays on) | ならすブラシが布を押さえて運ぶ強さ（布の物理は効いたまま） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | How high the selected placed pieces are along their guide (their angle kept). Several selected move by as much. Their pairs follow | 選んだ配置済みのピースのガイドに沿った高さ（角度はそのまま）。複数選ぶと同じ量だけ動きます。ペアも付いてきます | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | How the selected placed pieces go round their guide: open, or closed with their two ends meeting or one end over the other. Left and right along the pattern's width. Their pairs follow, left and right swapped | 選んだ置いたピースをガイドにどう巻くか。開いたまま、または 1 周して両端を突き合わせるか、片方の端を上に重ねます。左右は型紙の横の向き。ペアも付いてきます（左右は入れ替わります） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | List only the seams on the selected pieces | 選んだピースの縫い目だけをリストに出します | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | List the current garment's pieces with their states | 現在の服のピースを状態つきでリスト表示します | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Local Sim pulls the selected pieces down by gravity (can be switched while it runs) | ローカルシムで選んだピースに重力をかけます（走っている間も切り替えられます） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Make the piece stiffer until switched off. On a piece already hanging, it keeps the shape it has then instead of going back to the flat pattern | 外すまで、ピースを硬くします。もう垂れているピースに掛けると、平らな型紙へ戻らず、その時の形を保ちます | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | Merge Fold | 1 枚にまとめる | Scene.ac9_iline_fold_layers | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 |  | 名前の変更「1 枚にまとめる」（12/15 本人） |
| 引き継ぎ | properties.py | ツールチップ | Method | 指定方法 | WindowManager.ac9_tape_method | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | properties.py | ツールチップ | Moving one arm or leg guide moves the other as its mirror image about the body's center | 腕や脚のガイドを片方動かすと、ボディの中心を軸にミラーでもう片方も動きます | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | Named settings set of a simulation (empty: the default set) | シミュレーションの名前付き設定セット（空: デフォルトのセット） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Particle distance of the selected pieces in mm (finer for a small part); the arrow beside it gives them back the garment's | 選んだピースの粒子間隔（mm）（小さい部品は細かく）。横の矢印で服の値に戻します | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Pattern edits made with 3D Follows Edits off that the 3D has not taken | 「編集を 3D に写す」をオフにして直した型紙のうち、3D にまだ写していないもの | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Picked Buttons | 選んだボタン | Scene.ac9_button_sel | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | Place on the inside of a guide, the cloth's face in (a lining); off: on the outside, the face out | ガイドの内側に、布の表を内向きにして置きます（裏地）。オフなら外側に、表を外向きにして置きます | properties.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | properties.py | ツールチップ | Placing | 置き方 | Scene.ac9_button_layout | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 新規 | properties.py | ツールチップ | Radius of the cloth held by Ctrl+drag while Simulate runs (larger: follows the mouse better, moves a wider area) | シミュレート中に Ctrl+ドラッグでつかむ布の半径（大きいほどマウスによくついてきますが、広い範囲が動きます） | properties.py | 2026-12-22 | 2026-12-22 | 未公開 | 未公開 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Radius of the smooth brush (Ctrl+Shift+drag while Simulate runs) | ならすブラシの半径（シミュレート中に Ctrl+Shift+ドラッグ） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Record candidate piece drift and seam pulling or turning during simulation; see the run log | 実行中のピースの移動や縫い目の引き合い・裏返りの候補を記録します。実行ログで確認できます | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | Red where the add-on found something wrong: left inside the body or through other cloth, a run's anomaly, cloth still moving at the end | アドオンが見つけた問題を赤で示します: ボディの中や他の布を通ったまま残った所、シミュレーションの異常、最後まで動いていた所 | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | Seam Selection | 縫い目の選び方 | WindowManager.ac9_seam_pick_mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | properties.py | ツールチップ | Show the AC9 tools (pattern, seams, measuring tapes, 3D Placement) in the left toolbar | AC9 のツール（型紙・縫い目・採寸のテープ・3D 配置）を左のツールバーに表示します | properties.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Simulate pulls the cloth down by gravity (can be switched while it runs) | シミュレートで布に重力をかけます（走っている間も切り替えられます） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | Simulate with 2 substeps and a correction in each (a test feature). Static body only, with lower contact damping. Native remains the default | サブステップ 2 回、それぞれに補正を入れるシミュレート（試験中の機能）。動かないボディだけ、接触の減衰は低め。既定は Native のまま | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規 | properties.py | ツールチップ | Simulate with the quick engine, for shaping the cloth by hand: it moves as fast as real cloth. While seams are still being sewn the full solver runs. Turn it off and Simulate again for the final shape. Takes effect on the next Simulate | 高速エンジンでシミュレートします。布を手で整えるためのもので、本物の布と同じ速さで動きます。縫い合わせの途中は通常のソルバーが計算します。仕上げはオフにしてもう一度シミュレートしてください。次のシミュレートから効きます | properties.py | 2026-12-23 | 2026-12-23 | 未公開 | 未公開 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Snap | スナップ | WindowManager.ac9_pattern_snap | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Snap to Grid | グリッドにスナップ | WindowManager.ac9_grid_snap | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Stiffness and weight from the fabric's measured values (off: the older cloth settings) | 生地の実測値から硬さと重さを決めます（オフ: 従来の布の設定） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Stiffness multiplier; mass stays the same | 硬さの倍率。重さは変えません | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Take the overlap from the seam or the button joining the selected pieces' two ends (none: 0, the ends meet) | 重なりを、選んだピースの両端をつなぐ縫い目かボタンから決めます（無ければ 0 で突き合わせ） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | The avatar's body mesh the garment is placed round and sewn onto | 服を配置して縫い付ける、アバターのボディのメッシュ | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | The fabric of every piece without one of its own (a preset is added to the garment's list) | 専用の生地がないピース全部の生地（プリセットは服のリストに追加されます） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | The faster solver for Simulate (on by default). Keeps the fabric and time step settings; the body does not move, and Simulate starts again from the shape on screen. A garment with a piece on a Layer above 0 runs the usual solver | シミュレートを速くする方式（既定でオン）。生地とタイムステップの設定はそのまま。ボディは動かず、シミュレートは画面の形から始め直します。レイヤーが 0 より上のピースがある服は通常の方式で回ります | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py | ツールチップ | The garment spec (JSON) this scene uses | このシーンが使う服のスペック (JSON) | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | The look of every piece without one of its own | 専用のマテリアルがないピース全部のマテリアル | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | The mesh with UV seams From Mesh makes the pattern from (empty: the active object) | 「メッシュから」で型紙を作る、UV シーム付きのメッシュ（空ならアクティブなオブジェクト） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | The seam's color on the pattern | 型紙の上の縫い目の色 | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | The selected pieces' fabric (a preset is added to the garment's list) | 選んだピースの生地（プリセットは服のリストに追加されます） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | The selected pieces' interlining, added to their fabric | 選んだピースの芯地（生地に加わります） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | The selected pieces' layer (and their pairs'): while pieces have different layers the simulation keeps the higher one outside the lower one. Set them back to 0 once the garment has settled | 選んだピース（とそのペア）のレイヤー。レイヤーの違うピースどうしは、数の大きい方が外側に来るようにシミュレーションします。服が落ち着いたら 0 に戻してください | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | The selected pieces' look (render material); empty: the garment's default look | 選んだピースのマテリアル。空: 服のデフォルトのマテリアル | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Tilt | 傾き | WindowManager.ac9_tape_tilt | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Tilt Front / Back | 前後の傾き | Scene.ac9_msel_tilt_fb | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Tilt Side | 左右の傾き | Scene.ac9_msel_tilt_side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Turns | 倒す側 | Scene.ac9_iline_fold_side / Scene.ac9_seam_fold_turn | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | When a piece is placed again on a garment already sewn, the garment stays still until the piece is sewn on. Pieces placed again and sewn to each other are not held. Off: the garment is pulled toward the piece and rises | 縫い終わった服にピースを置き直したとき、そのピースが縫い付くまで服を止めます。置き直したピースどうしが縫い合わさっているときは止めません。オフ: 服がピースの方へ引かれて持ち上がります | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py | ツールチップ | Where the selected placed pieces are round their guide, in degrees (their height kept). Several selected move by as much. Their pairs follow | 選んだ配置済みのピースのガイドまわりの角度（°、高さはそのまま）。複数選ぶと同じ量だけ動きます。ペアも付いてきます | properties.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規 | properties.py | ツールチップ | While a pin is moved in Simulate, the other pins come along as cloth does: those beside and below it once the cloth between them is tight, those further off later and less. Off: every other pin stays where it is | シミュレート中にピンを動かすと、ほかのピンも布のようについてきます。横と下のピンは間の布が張ったところで動き、離れたピンほど遅れて少しだけ動きます。オフ: ほかのピンは動きません | properties.py | 2026-12-22 | 2026-12-22 | 未公開 | 未公開 |  |  |  |
| 引き継ぎ | properties.py | ツールチップ | Your own button: the mesh picked (eyedropper or name) becomes a style, drawn as it is: its origin at the middle of its back, +Z out of the cloth, in meters | 自前のボタン: 選んだメッシュ（スポイトか名前）を種類にします。そのまま描きます（原点は裏の中央、+Z が布の外向き、単位はメートル） | properties.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py / shape_tool.py | ツールチップ | Snap to corners, notches, edges and lines while drawing on the pattern (hold Ctrl to draw without) | 型紙に描くとき、角・合印・辺・線にスナップします（Ctrl を押している間はスナップなし） | WindowManager.ac9_pattern_snap / shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py / shape_tool.py | ツールチップ | Snap to the pattern grid too | 型紙のグリッドにもスナップします | WindowManager.ac9_grid_snap / shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py / shape_tool.py | ツールチップ | The piece drawn is edited symmetrically about its center line (a corner moved, a point added on one side is mirrored on the other); switched off or on later in Properties > Tool > AC9 Piece | 描いたピースを中心線で対称に編集します（片側で角を動かす・点を足すと反対側にもミラーで入ります）。あとから プロパティ > ツール > AC9 ピース で切り替えられます | WindowManager.ac9_draw_symmetric / shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | properties.py / tool_tab.py | ツールチップ | The piece's name, shown on the pattern and in the lists (empty: its id; seams and results keep the id, so nothing comes apart) | ピースの名前。型紙と一覧に出ます（空なら ID。縫い目と結果は ID で持つので、名前を変えても何も外れません） | Scene.ac9_piece_name / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | properties.py / tool_tab.py / ui.py | ツールチップ / 項目名 | Radius | 半径 | AC9_PT_ToolRun / Scene.ac9_guide_radius / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | properties.py / tool_tab.py / walk_ui.py | ツールチップ / 項目名 | From the other end | 反対の端から | AC9_PT_ToolSeamWalk / WindowManager.ac9_walk_reverse / walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | properties.py / ui.py | ツールチップ | How far the two pieces fold across this seam while simulated, 0 = no fold (Mountain / Valley below it, seen from the face of the piece that turns) | シミュレート中に、この縫い目で 2 枚を折る角度。0 で折らない（山折り・谷折りは下の欄で。回るピースの表から見た向き） | Scene.ac9_seam_fold_angle / ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | properties.py / ui.py | ツールチップ | The angle the two pieces keep across this seam while simulated: + mountain, - valley, seen from the face of the piece that turns (Turns); 0 = no fold | シミュレート中に、この縫い目をはさむ 2 枚が保つ角度。+は山折り、－は谷折りで、回るピース（倒す側）の表から見た向き。0 で折らない | Scene.ac9_seam_fold / ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | properties.py / ui.py | ツールチップ | The piece that turns over the seam on the adjusted shape (the other stays) | 調整した形で縫い目を軸に回るピース（もう一方は動きません） | Scene.ac9_seam_fold_turn / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | properties.py / walk_ui.py | ツールチップ | Walk the seam from its other end (the running difference at each notch counted from there) | 縫い目を反対の端からたどります（各合印での累積の差をそこから数えます） | WindowManager.ac9_walk_reverse / walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 報告 | ({0} here: click again for the next) | （ここに {0} 本: もう一度押すと次へ） | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ツールチップ | Click a seam on the flat pattern or a 3D seam line to select it (again: the next one there); drag an end of the selected seam along the outline (an M:N split point moves both stretches; Ctrl: no snapping). M: move the side under the cursor to another place, N: a notch here and its partner on the other side (Ctrl+N: this side only), F2: name the piece under the cursor, Shift+click: add a seam, double-click: select the piece | 平面の型紙の縫い目、または 3D の縫い線をクリックして選択します（もう一度: そこにある次の縫い目）。選んだ縫い目の端を外周に沿ってドラッグできます（M:N の分割点は両方の区間が動きます。Ctrl: スナップなし）。M: カーソルの下の側を別の場所へ移動、N: ここに合印、反対側にその相手（Ctrl+N: こちら側のみ）、F2: カーソルの下のピースに名前を付ける、Shift+クリック: 縫い目を追加、ダブルクリック: ピースを選択 | AC9_WT_EditSeams | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | seam_edit_tool.py | 画面の文 | Ctrl: no snapping Esc / right click: cancel | Ctrl: スナップなし Esc / 右クリック: キャンセル | seam_edit_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | seam_edit_tool.py | ツールチップ | Empty: show the piece's id | 空: ピースの ID を出します | AC9_OT_SimPieceLabel.label / seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 画面の文 | End {0} | 端 {0} | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 画面の文 | F: other way ({0}) click: here Ctrl: no snapping Esc / right click: cancel | F: 逆向き（{0}） クリック: ここ Ctrl: スナップなし Esc / 右クリック: キャンセル | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ツールチップ | Make Edit Seams the active tool: click seams on the flat pattern to select them, drag their ends | 縫い目編集をアクティブなツールにします。平面の型紙の縫い目をクリックして選択し、端をドラッグします | AC9_OT_SimEditSeamsTool | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ツールチップ | Move one side of the selected seam to another place, on this piece or another: click where it starts (it keeps its length; F: the other way round; Esc cancels) | 選んだ縫い目の片側を、このピースまたは別のピースの別の場所へ移動します。始点をクリックしてください（長さは保たれます。F: 逆向き、Esc: キャンセル） | AC9_OT_SimSeamMoveSide | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ボタン名 | Move Side | 側を動かす | AC9_OT_SimSeamMoveSide | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 画面の文 | Move side {0} of {1} ({2}): point at an outline or an internal line Esc / right click: cancel | {1} の側 {0} を移動（{2}）: 外周または内部線を指してください Esc / 右クリック: キャンセル | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 画面の文 | Move side {0} of {1} to {2} | {1} の {0} 側を {2} へ動かす | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 報告 | Moved side {0} of {1} to {2} | {1} の {0} 側を {2} へ動かしました | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 報告 | Moved the end {0} | 端を {0} 動かしました | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ツールチップ | Name a piece (shown on the pattern and in the seam list; the piece's id stays, so seams, results and roles keep it) | ピースに名前を付けます（型紙と縫い目のリストに表示されます。ピースの ID は変わらないので、縫い目、結果、役割はそのまま保たれます） | AC9_OT_SimPieceLabel | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | seam_edit_tool.py | ボタン名 | Name Piece | ピースに名前を付ける | AC9_OT_SimPieceLabel | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | seam_edit_tool.py | 画面の文 | Name piece {0} | ピース {0} の名前 | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ボタン名 | Notch Pair | 合印の対 | AC9_OT_SimSeamNotch | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ツールチップ | Only the side under the cursor gets a notch | カーソルの下の側だけに合印を入れます | AC9_OT_SimSeamNotch.one_side / seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ツールチップ | Put a notch on the seam under the cursor and its partner on the other side, at the same place of the seam (Ctrl+N: this side only) | カーソルの下の縫い目に合印を付け、反対側の同じ位置にその相手も付けます（Ctrl+N: こちら側のみ） | AC9_OT_SimSeamNotch | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ボタン名 | Seam Hover | 縫い目のホバー | AC9_OT_SimSeamHover | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 報告 | Seam {0} (picked in 3D) | 縫い目 {0}（3D で選んだ） | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 報告 | Seam {0}: {1} notch(es) | 縫い目 {0}: 合印 {1} 個 | seam_edit_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ボタン名 | Select / Move Seam End | 縫い目の端を選ぶ / 動かす | AC9_OT_SimSeamClick | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | ツールチップ | Select the seam under the cursor (again: the next one there), or drag an end of the selected seam along its outline (Ctrl: no snapping) | カーソルの下の縫い目を選択します（もう一度: そこにある次の縫い目）。または選んだ縫い目の端を外周に沿ってドラッグします（Ctrl: スナップなし） | AC9_OT_SimSeamClick | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py | 項目名 | This Side Only | こちら側だけ | AC9_OT_SimSeamNotch.one_side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py / seam_tool.py | 画面の文 | ccw | 反時計回り | seam_edit_tool.py / seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | seam_edit_tool.py / seam_tool.py | 画面の文 | cw | 時計回り | seam_edit_tool.py / seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | seam_edit_tool.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Edit Seams | 縫い目編集 | AC9_OT_SimEditSeamsTool / AC9_WT_EditSeams / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_edit_tool.py / ui.py | 報告 / 実行時の文 / 画面の文 | Seam {0} | 縫い目 {0} | seam_edit_tool.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | 画面の文 | (along an internal line) | （内部線に沿って） | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | seam_tool.py | 画面の文 | (diff {0}) | （差 {0}） | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | 画面の文 | -> {0} seam(s) | → 縫い目 {0} 本 | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | 画面の文 | >>> Enter: {0} <<< | >>> Enter: {0} <<< | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | ツールチップ | Add a seam: click the start and end of a stretch of outline on one piece, then on the other piece (starts at the same end of the seam); Enter adds it | 縫い目を追加します。一方のピースの外周の区間の始点と終点をクリックし、次にもう一方のピース（縫い目の同じ端から始める）でクリックします。Enter で追加 | AC9_OT_SimAddSeam | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | ツールチップ | Add an M:N seam: on side A click the start and end of each stretch (several, on one piece or more), Enter; then the same on side B, Enter. The two sides are cut by the proportion of their lengths into seams of one group | M:N の縫い目を追加します。側 A で各区間の始点と終点をクリックし（複数、1 つ以上のピース上）、Enter。次に側 B でも同様にして Enter。両側は長さの比率で分割され、1 つのグループの縫い目になります | AC9_OT_SimAddSeamMN | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | 報告 | Added an M:N seam: {0} | M:N の縫い目を追加しました: {0} | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | 報告 | Added seam U{0} | 縫い目 U{0} を追加しました | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | 報告 | Added seam {0} | 縫い目 {0} を追加しました | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | 報告 | and its mirror image {0} | 、ミラー側に {0} | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | seam_tool.py | 画面の文 | Backspace: back Esc / right click: cancel | Backspace: 戻る Esc / 右クリック: キャンセル | seam_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | seam_tool.py | 画面の文 | Cannot select one edge here; use Two Points to choose a stretch | ここでは1辺を選べません。「2点で区間」で範囲を指定してください | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | seam_tool.py | 画面の文 | Ctrl: invert snapping | Ctrl: スナップを一時反転 | seam_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | seam_tool.py | 画面の文 | F: other way round ({0}) | F: 逆回り（{0}） | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py | 画面の文 | lengths {0} | 長さ {0} | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | seam_tool.py | 画面の文 | M:N side {0}: click one edge | M:N {0}側: 1辺をクリック | seam_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | seam_tool.py | 画面の文 | M:N side {0}: click the END | M:N の {0} 側: 終点を押す | seam_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | seam_tool.py | 画面の文 | M:N side {0}: click the START | M:N {0}側: 始点をクリック | seam_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | seam_tool.py / toolbar.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Add Seam | 縫い目を追加 | AC9_OT_SimAddSeam / AC9_WT_AddSeam / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py / toolbar.py / ui.py | ツール名 / ボタン名 / 実行時の文 | Add Seam (M:N) | 縫い目を追加 (M:N) | AC9_OT_SimAddSeamMN / AC9_WT_AddSeamMN / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | seam_tool.py / ui.py | 実行時の文 / 画面の文 | diff {0} | 差 {0} | seam_tool.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | shape_sync.py | 報告 | {0}: saved mesh triangles do not match the material reference; previous shape kept. Use Back to Placed Shape to discard hand adjustments and place this piece again | {0}: 保存した形がメッシュと合わないため、元の形のままにしました。「配置した形に戻す」で、Blender のモデリング機能で直した形を捨てて配置し直せます | shape_sync.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | shape_sync.py | 報告 | {0}: the shape before its fold is missing; previous shape kept | {0}: 折る前の形が見つからないため、以前の形を保持します | shape_sync.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | shape_tool.py | 報告 | ; the size by numbers: right-click > {0} | 。寸法は右クリック >「{0}」で数値入力できます | shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | shape_tool.py | 報告 | Added piece {0}: {1} x {2} | ピース {0} を追加しました: {1} × {2} | shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | shape_tool.py | 報告 | Added {0} {1} on {2} | {2} に {0} {1} を追加しました | shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | shape_tool.py | 画面の文 | drag, or click two corners Shift: square Alt: from the center Ctrl: no snap Esc / right click: cancel | ドラッグ、または角を2回クリック Shift: 正方形 Alt: 中心から Ctrl: スナップなし Esc / 右クリック: キャンセル | shape_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | shape_tool.py | ツールチップ | Draw a rectangle inside a piece (a pocket's place): drag from corner to corner, or click two corners. Shift: square, Alt: from the center. The size: right-click > Numeric Input... | ピースの内側に長方形を描きます（ポケットの位置など）。角から角へドラッグするか、2 つの角をクリックします。Shift: 正方形、Alt: 中心から。寸法は右クリック > 数値入力… | AC9_WT_Irect | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | shape_tool.py | ツールチップ | Draw a rectangle or an ellipse on the pattern: drag from corner to corner (or click two corners). Shift: square, Alt: from the center, Ctrl: no snapping | 型紙の上に長方形または楕円を描きます。角から角へドラッグ（または 2 つの角をクリック）。Shift: 正方形、Alt: 中心から、Ctrl: スナップなし | AC9_OT_SimDrawShape | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | shape_tool.py | ツールチップ | Draw a rectangular piece: drag from corner to corner, or click two corners. Shift: square, Alt: from the center. The size: right-click > Numeric Input... | 長方形のピースを描きます。角から角へドラッグするか、2 つの角をクリックします。Shift: 正方形、Alt: 中心から。寸法は右クリック > 数値入力… | AC9_WT_Rect | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | shape_tool.py | ツールチップ | Draw a round piece: drag from corner to corner, or click two corners. Shift: circle, Alt: from the center. The size: right-click > Numeric Input... | 楕円のピースを描きます。外接する長方形の角から角へドラッグするか、2 つの角をクリックします。Shift: 円、Alt: 中心から。寸法は右クリック > 数値入力… | AC9_WT_Ellipse | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | shape_tool.py | ツールチップ | Draw an ellipse inside a piece (a button's mark): drag from corner to corner, or click two corners. Shift: circle, Alt: from the center. The size: right-click > Numeric Input... | ピースの内側に楕円を描きます（ボタンの印など）。外接する長方形の角から角へドラッグするか、2 つの角をクリックします。Shift: 円、Alt: 中心から。寸法は右クリック > 数値入力… | AC9_WT_Iellipse | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | shape_tool.py | ツールチップ | Draw inside a piece: a closed internal shape, not a new piece | ピースの内側に描きます。新しいピースではなく、閉じた内部の図形になります | AC9_OT_SimDrawShape.internal / shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | shape_tool.py | ボタン名 | Draw Shape | 図形を描く | AC9_OT_SimDrawShape | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | shape_tool.py | 画面の文 | round {0} | 周 {0} | shape_tool.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | shape_tool.py | 報告 | Too small: each side needs at least {0} | 小さすぎます: 各辺を {0} 以上にしてください | shape_tool.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | shape_tool.py / ui.py | ツール名 / 実行時の文 | Ellipse Piece | 楕円のピース | AC9_WT_Ellipse / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | shape_tool.py / ui.py | 実行時の文 / 項目名 | Internal | 内部線 | AC9_OT_SimDrawShape.internal / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | shape_tool.py / ui.py | ツール名 / 実行時の文 | Internal Ellipse | 内部の楕円 | AC9_WT_Iellipse / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | shape_tool.py / ui.py | ツール名 / 実行時の文 | Internal Rectangle | 内部の長方形 | AC9_WT_Irect / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | shape_tool.py / ui.py | ツール名 / 実行時の文 | Rectangle Piece | 長方形のピース | AC9_WT_Rect / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | silhouette.py | ツールチップ | Click on the pattern to move the silhouettes; Esc cancels | 型紙ビューでクリックしてシルエットを動かします。Esc でキャンセルします | AC9_OT_SilhouettePosition | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | silhouette.py | 次の一手 | Click to place silhouettes; Esc cancels | クリックでシルエットを配置、Esc でキャンセル | silhouette.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | silhouette.py | 押せない理由 / 画面の文 | No avatar or collision to show as a silhouette | シルエットにするアバターかコリジョンがありません | silhouette.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | silhouette.py | 押せない理由 / 画面の文 | Show a silhouette in Overlays first | 先にオーバーレイでシルエットを表示してください | silhouette.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | silhouette.py | 押せない理由 / 画面の文 | The silhouettes are being moved | シルエットを動かしている最中です | silhouette.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
|  | silhouette.py / ui.py | ボタン名 | Move Silhouettes | シルエットを動かす | AC9_OT_SilhouettePosition / AC9_PT_SimOverlays | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live configuration changed: {0} | AC9 Fast Live の設定が変わりました: {0} | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live contract does not match effective settings | AC9 Fast Live の計算条件が実際の設定と一致しません | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live contract is generated from effective settings | AC9 Fast Live の計算条件は実際の設定から作成されます | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live does not support grab through cloth | AC9 Fast Live では布を通り抜けてつかめません | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live does not support {0} | AC9 Fast Live は {0} に対応していません | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live does not support {0}; use Native Live | AC9 Fast Live は {0} に対応していません。Native Live を使ってください | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live is available only in Simulate | AC9 Fast Live はシミュレートでのみ使えます | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live mode cannot be overridden | AC9 Fast Live のモードは上書きできません | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live needs positive finite FPS | AC9 Fast Live の FPS には有限の正の値が必要です | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live requires finite nonnegative contact coefficients | AC9 Fast Live の接触係数には有限の 0 以上の値が必要です | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live supports spring grab only | AC9 Fast Live はばねによるつかみにのみ対応しています | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live: Layer (layer order, AC9 Piece) is above 0 on {0}. Set it to 0, or turn off AC9 Fast Live | AC9 Fast Live: {0} の「レイヤー」（AC9 ピース）が 0 より大きい値です。0 にするか、AC9 Fast Live をオフにしてください | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | solver/fast_live_contract.py | 報告 | AC9 Fast Live: Merge Fold (AC9 Internal Line) is on for {0}. Set it to Don't Merge, or turn off AC9 Fast Live | AC9 Fast Live: {0} の折りが「1 枚にまとめる」（AC9 内部線）になっています。「しない」にするか、AC9 Fast Live をオフにしてください | solver/fast_live_contract.py | 2026-12-01 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 | AC9 Fast Live: fold Layers (AC9 Internal Line) is A only / B only on {0}. Set it to Both, or turn off AC9 Fast Live | 名前の変更「1 枚にまとめる」（12/15 本人） |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live: override conflicts with {0} | AC9 Fast Live: 上書き設定が {0} と矛盾しています | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live: the preset takes folds out of the simulation (fold_bake: {0}). Use a preset without it, or turn off AC9 Fast Live | AC9 Fast Live: プリセットで折りがシミュレーションから除外されています（fold_bake: {0}）。指定のないプリセットを使うか、AC9 Fast Live をオフにしてください | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | solver/fast_live_contract.py | 報告 | AC9 Fast Live: {0} cannot change while Live runs. Stop and start Live again, or turn off AC9 Fast Live | AC9 Fast Live: 実行中に {0} は変更できません。停止してから再開するか、AC9 Fast Live をオフにしてください | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | solver/fast_live_contract.py | 報告 | Accurate (Experimental) and Native 3 cannot run together | 精密（試験中）と Native 3 は同時に実行できません | solver/fast_live_contract.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 | 2026-12-01 |  | 0.6.0 の紙 §4 で本人 OK |
| 引き継ぎ・訳変更 | solver/fast_live_contract.py | 報告 | Unsupported AC9 Fast Live version | 対応していない AC9 Fast Live のバージョンです | solver/fast_live_contract.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 引き継ぎ | spread_ui.py | 報告 | ; its mirror line too: new piece {0}, seam {1} | 。ミラー側の線も切りました: 新しいピース {0}、縫い目 {1} | spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | Cut the piece along the internal line under the cursor (drawn from outline to outline) and open it: a flare turns one side about an end of the line, gathers move it square to the line; the opening is bridged by a straight edge (the twin gets the mirror image) | カーソルの下の内部線（外周から外周まで引いたもの）でピースを切って開きます。フレアは線の一端を軸に片側を回し、ギャザーは線に直角に動かします。開いた部分は直線の辺でつなぎます（ペアにはミラー像が適用されます） | AC9_OT_SimSpread | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | Cut the piece in two along the internal line under the cursor (drawn from outline to outline): the line becomes an edge of each half and a new seam sews them together; nothing moves, so a dressed garment hangs as before (the twin is cut along the mirror image) | カーソルの下の内部線（外周から外周まで引いたもの）でピースを 2 枚に切ります。線は両方の辺になり、新しい縫い目で縫い合わされます。何も動かないので、シミュレート済みの服は以前のまま垂れます（ペアはミラー像の位置で切られます） | AC9_OT_SimCutLine | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | spread_ui.py | 報告 | Cut {0}: new piece {1}, sewn by seam {2} | {0} を切りました: 新しいピース {1}、縫い目 {2} で縫う | spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 選択肢 | Flare | フレア | AC9_OT_SimSpread.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 選択肢 | Gathers | ギャザー | AC9_OT_SimSpread.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 項目名 | Hinge | 回転の基点 | AC9_OT_SimSpread.hinge | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | How far the cut opens (at the far end for a flare) | 切り口を開く量（フレアでは遠い側の端） | AC9_OT_SimSpread.amount / spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | Move one side square to the line: open the same at both ends | 片側を線に直角に動かします。両端が同じだけ開きます | AC9_OT_SimSpread.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 項目名 | Moves | 動く側 | AC9_OT_SimSpread.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 報告 | Not spread: | 切り開いていません: | spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 報告 | placed objects not made again ({0}) | 配置オブジェクトを作り直していません（{0}） | spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 選択肢 | Side A | A側 | AC9_OT_SimSpread.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 選択肢 | Side B | B側 | AC9_OT_SimSpread.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 項目名 | Spread | 切り開き | AC9_OT_SimSpread.amount | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | 報告 | Spread {0} ({1}, side {2} moved, +{3:.0f} mm2) | 切り開き {0}（{1}、側 {2} を移動、+{3:.0f} mm2） | spread_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | The outline from the line's end round to its start | 線の終点から始点までまわる外周 | AC9_OT_SimSpread.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | The outline from the line's start round to its end | 線の始点から終点までまわる外周 | AC9_OT_SimSpread.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | The side without the placement anchor and the grain line (else the smaller) | 配置のアンカーと布目線がない側（なければ小さい側） | AC9_OT_SimSpread.side | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | Turn about the end the line was drawn from | 線を描き始めた端を中心に回します | AC9_OT_SimSpread.hinge | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | Turn about the end the line was drawn to | 線を描き終えた端を中心に回します | AC9_OT_SimSpread.hinge | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py | ツールチップ | Turn one side about an end of the line: open at the other end only | 線の一端を軸に片側を回します。もう一方の端だけが開きます | AC9_OT_SimSpread.mode | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py / tool_tab.py | ボタン名 / 実行時の文 | Cut Along Line | 線で切る | AC9_OT_SimCutLine / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py / tool_tab.py | ボタン名 / 実行時の文 | Slash and Spread | 切り開き | AC9_OT_SimSpread / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | spread_ui.py / ui.py | ボタン名 / 項目名 | Open | 開く | AC9_OT_SimSpread.mode / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | store.py | 画面の文 | Dart on {0} | {0} のダーツ | store.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | store.py | 報告 | Pattern saved; display not updated: {0} | 型紙は保存しました。表示は更新していません: {0} | store.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | store.py | 画面の文 | Side {0} | {0} 側 | store.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | support_info.py | 画面の文 | Copy | コピー | support_info.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | support_info.py | 画面の文 | Review the text below before copying. | コピーする前に、下の内容を確認してください。 | support_info.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | (broken) | （崩れている） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | (default) | （デフォルト） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | (mixed) | （混在） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | +{0:g} g/m², +{1:g} µN·m to the fabric | 生地に +{0:g} g/m²、+{1:g} µN·m | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | , hyst {0:g}/m | 、ヒステリシス {0:g}/m | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | , {0:g} mm | 、{0:g} mm | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 項目名 | 3D Follows Edits | 編集を 3D に写す | AC9_PT_ToolRun | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Button | AC9 ボタン | AC9_PT_ToolButton | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Edges | AC9 外周の辺 | AC9_PT_ToolEdges | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Fabric | AC9 生地 | AC9_PT_ToolFabric | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Garment | AC9 衣服全体 | AC9_PT_ToolGarment | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | tool_tab.py | パネル名 | AC9 Guide | AC9 ガイド | AC9_PT_ToolGuide | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Interlining | AC9 芯地 | AC9_PT_ToolInterlining | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Internal Line | AC9 内部線 | AC9_PT_ToolInternal | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Measurement | AC9 採寸 | AC9_PT_ToolMeasure | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Piece | AC9 ピース | AC9_PT_ToolPiece | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Run | AC9 シミュレーション | AC9_PT_ToolRun | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | AC9 Seam | AC9 縫い目 | AC9_PT_ToolSeam | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Actions (Pattern) | 操作（型紙） | AC9_PT_ToolPiece | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | ボタン名 | Active | アクティブ | AC9_PT_ToolPiece | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Add Point at Middle | 中点に点を追加 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Broken | 崩れ | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Click a piece with: | ピースを選ぶツール: | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | Collision: {0} | コリジョン: {0} | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | tool_tab.py | ボタン名 | Copy to Pair | ペアへ写す | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 | 2026-12-01 |  | 0.6.0 の紙 §4 で本人 OK |
| 引き継ぎ | tool_tab.py | 実行時の文 | Curve | カーブ | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | Custom | カスタム | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Default Material | デフォルトのマテリアル | AC9_PT_ToolGarment / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Display | 表示 | AC9_PT_ToolPiece / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | ボタン名 | Edit... | 編集… | AC9_PT_ToolFabric / AC9_PT_ToolInterlining / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Ends | 両端 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Fabric & Material | 生地とマテリアル | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規 | tool_tab.py | 項目名 | Fast Preview | 高速プレビュー | AC9_PT_ToolRun | 2026-12-22 | 2026-12-22 | 未公開 | 未公開 |  |  |  |
| 引き継ぎ | tool_tab.py | 項目名 | Freeze Garment While Sewing | 縫い付ける間、衣服をフリーズ | AC9_PT_ToolRun | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Give it to pieces in AC9 Piece > Interlining | ピースへは AC9 ピース > 芯地 で付けます | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | tool_tab.py | 項目名 | Grab Radius | つかむ半径 | AC9_PT_ToolRun | 2026-12-22 | 2026-12-22 | 未公開 | 未公開 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | id: {0} | ID: {0} | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | パネル名 | Lengths & Notches | 長さと合印 | AC9_PT_ToolSeamWalk | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Linked | 連動中 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 項目名 | Location | 位置 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Location & Rotation | 位置と回転 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Log and Saved Runs | ログと保存データ | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | ボタン名 | Make Default | デフォルトにする | AC9_PT_ToolFabric / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Match Length A | 長さを合わせる（A を変える） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Match Length B | 長さを合わせる（B を変える） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Material | マテリアル | AC9_PT_ToolPiece / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Material (mixed) | マテリアル（混在） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Mirror Center | ミラーの中心 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | tool_tab.py | 画面の文 | Mirror Center: the body's center | ミラーの中心: ボディの中心 | tool_tab.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | tool_tab.py | 画面の文 | No longer mirrored | ミラー像ではなくなっています | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | No material (none for the garment) | マテリアルなし（服にもなし） | AC9_PT_ToolPiece / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | No result yet | まだ結果がありません | AC9_PT_ToolGarment / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | Not placed yet | 未配置 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | tool_tab.py | 画面の文 | Not placed yet (Place in the sidebar) | 未配置（サイドバーの「配置」で置けます） | AC9_PT_ToolPiece / tool_tab.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | tool_tab.py | 画面の文 | Own plane {0} mm (no center yet) | このペアは自分の面（{0} mm）でミラー | tool_tab.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | tool_tab.py | 画面の文 | Own plane {0} mm, the center's {1} mm | このペアの面 {0} mm（中心は {1} mm） | tool_tab.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | Pair shown: {0} | 表示中のペア: {0} | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Pieces: none | ピース: なし | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Pieces: the rest ({0}) | ピース: 残り（{0}） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Placed | 配置済み | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Placed object: {0} | 置いたオブジェクト: {0} | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規 | tool_tab.py | 項目名 | Pull Other Pins | ほかのピンも引く | AC9_PT_ToolRun | 2026-12-22 | 2026-12-22 | 未公開 | 未公開 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Reference piece | 参照中のピース | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
|  | tool_tab.py | 画面の文 | Resolve saved shape | 保存した形を選び直す | tool_tab.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | tool_tab.py | 実行時の文 | Result | 結果 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Reverse Direction | 向きを反転 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Role (mixed) | 役割（混在） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Role: (the piece is off) | 役割:（ピースはオフ） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 項目名 | Rotation | 回転 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | ボタン名 | Select Pieces | ピースを選ぶ | AC9_PT_ToolFabric / AC9_PT_ToolInterlining / tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Shear - | せん断 - | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | Shear {0:g} N/m | せん断 {0:g} N/m | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | ボタン名 | Simulate | シミュレート | AC9_PT_ToolRun | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Simulation | シミュレーション属性 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Start Shape (mixed) | 開始の形（混在） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | Strengthen | 強化 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | Stretch {0:g} | 伸び {0:g} | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Symmetric About Center Line | 中心線で対称 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | The default stays: make another the default to delete it | デフォルトは消せません。別の生地をデフォルトにしてから消してください | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Thickness | 厚み | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Turn Off | オフにする | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Unlinked | 連動なし | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Used by Mirror Placement only | 「配置をミラー」の時だけ使う | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | Whole garment selected | 衣服全体を選択中 | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 画面の文 | With {0} | 相手: {0} | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 | Wrap | 巻き | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | tool_tab.py | 実行時の文 | Wrap, Bottom | 下端の巻き | tool_tab.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | {0} (mixed) | {0}（混在） | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | {0} / {1} placed | {0} / {1} 配置済み | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | {0} on, {1} freeze, {2} off | オン {0}、フリーズ {1}、オフ {2} | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | {0} pieces selected: a change sets all | ピース {0} 枚を選択中: 変えると全部に | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py | 実行時の文 / 画面の文 | {0} x {1} around {2} | {0} × {1} 周 {2} | tool_tab.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py / toolbar.py / ui.py | ツール名 / 実行時の文 | 3D Placement | 3D 配置 | AC9_WT_Place / tool_tab.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py / ui.py | 項目名 | Floor (Z = 0) | 床（Z = 0） | AC9_PT_ToolRun / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | tool_tab.py / ui.py | 実行時の文 / 画面の文 | Garment: {0} | 衣服: {0} | tool_tab.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py / ui.py | 項目名 | Gravity | 重力 | AC9_PT_ToolRun / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py / ui.py | ボタン名 / 画面の文 | On | オン | tool_tab.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py / ui.py | 実行時の文 / 項目名 | Particle Distance (mm) | 粒子間隔 (mm) | AC9_PT_ToolGarment / tool_tab.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py / ui.py | 画面の文 | Settings | 設定 | AC9_PT_ToolRun / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py / ui.py | 画面の文 | Smoothing Brush (Ctrl+Shift+Drag) | ならしブラシ（Ctrl+Shift+ドラッグ） | AC9_PT_ToolRun / ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | tool_tab.py / ui.py | 項目名 | Strength | 強さ | AC9_PT_ToolRun / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | tool_tab.py / walk_ui.py | 画面の文 | Lay the notches of | 合印を並べる: | AC9_PT_ToolSeamWalk / walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | toolbar.py | ツールチップ | A tape along the body's surface: click points along the way, Enter keeps it, Esc or right-click cancels (it also has the straight length). Click a measured line: pick it | ボディの表面をなぞるテープ。通る点をクリックし、Enter で確定、Esc または右クリックでキャンセルします（直線の長さも出ます）。測った線をクリック: 選択 | AC9_WT_TapeAlong | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | toolbar.py | ツールチップ | A tape pulled taut between two points of the body: it lies on the bulges and spans the hollows, as a tape measure held tight (e.g. bust point to bust point, over the shoulder). Its straight line through the body is kept too. Click a measured line: pick it | ボディの 2 点の間をぴんと張るテープ。巻き尺を張ったように、出っ張りの上に乗りくぼみをまたぎます（バストポイントからバストポイント、肩越しなど）。ボディを貫く直線の長さも保たれます。測った線をクリック: 選択 | AC9_WT_TapeStraight | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | toolbar.py | ボタン名 | AC9 Tool Click | AC9 ツールのクリック | AC9_OT_SimToolClick | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py | ボタン名 | AC9 Tool Hover | AC9 ツールのホバー | AC9_OT_SimToolHover | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py | ツールチップ | Add a seam: click the start and end of a stretch of outline on one piece, then on the other piece | 縫い目を追加します。一方のピースの外周の区間の始点と終点をクリックし、次にもう一方のピースでクリックします | AC9_WT_AddSeam | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py | ツールチップ | Add an M:N seam (one side made of several stretches, on one piece or more): on side A click the start and end of each stretch, Enter; then side B the same, Enter. The sides are cut by the proportion of their lengths | M:N の縫い目を追加します（片側が複数の区間、1 つ以上のピース上）。側 A で各区間の始点と終点をクリックして Enter、次に側 B も同様に Enter。両側は長さの比率で分割されます | AC9_WT_AddSeamMN | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | toolbar.py | ツールチップ | Click a piece to select it (Shift: more; on nothing: deselect). Drag from a guide, a surface, the dressed garment or the ground (only while no avatar is shown) to place the selected pieces there, release to keep; drag a placed piece to slide it round its guide. Pieces on the dressed garment are not placed again: Back to Adjusted Shape first | ピースをクリックして選びます（Shift: 追加、何も無い所: 選択解除）。ガイド・面・着装した服・床（アバターが表示されていないときだけ）からドラッグすると選んだピースをそこに配置し、離して確定します。配置したピースをドラッグするとガイドに沿って滑ります。着装中のピースは置き直せません（先に「調整した形に戻す」） | AC9_WT_Place | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | toolbar.py | 次の一手 / 画面の文 | Click the object in a 3D view Esc / right click: cancel | 3D ビューでオブジェクトをクリック Esc / 右クリック: キャンセル | toolbar.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | toolbar.py | 実行時の文 | Click three body points | ボディの 3 点をクリック | toolbar.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | toolbar.py | 実行時の文 | Click two points | 2 点をクリック | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | toolbar.py | ボタン名 | Deselect | 選択解除 | AC9_OT_SimPlaceEscape | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 | 2026-12-12 |  |  |
| 引き継ぎ | toolbar.py | 実行時の文 | Drag a line or a tape | 線・テープをドラッグ | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | toolbar.py | 実行時の文 | Drag: place there | ドラッグ: そこへ置く | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | toolbar.py | ツールチップ | Draw a new pattern piece: click its corners, click the first corner or Enter to close. Type a number for the side length, Ctrl: no snapping | 新しい型紙のピースを描きます。角をクリックし、最初の角をクリックするか Enter で閉じます。数値を入力すると辺の長さになります。Ctrl: スナップなし | AC9_WT_DrawPiece | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | toolbar.py | ツールチップ | Draw an internal line inside a piece: click its points, Enter to finish | ピースの内側に内部線を引きます。点をクリックし、Enter で完了 | AC9_WT_DrawLine | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | toolbar.py | ツールチップ | Edit a measurement on the body: drag a measured line up or down, or a tape you laid to another place (a ring slides with the cursor, a tape's nearest point follows it); Ctrl+wheel over a ring tape you laid tilts it forward / back (Shift: by 1 deg) | ボディの採寸を直します。測った線を上下にドラッグするか、置いたテープを別の場所へ動かします（輪はカーソルに合わせてスライドし、テープは最も近い点が追従します）。置いた輪のテープの上で Ctrl+ホイールすると前後に傾きます（Shift: 1° ずつ） | AC9_WT_MoveLevel | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | toolbar.py | 画面の文 | Editing guides | ガイドの編集中 | toolbar.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
|  | toolbar.py | 画面の文 | Editing guides: press Done before other work | ガイドの編集中: ほかの作業の前に「完了」を押してください | toolbar.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | toolbar.py | 実行時の文 | Enter: close Shift 15° | Enter: 閉じる Shift 15° | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | toolbar.py | 実行時の文 | Enter: finish Shift 15° | Enter: 終える Shift 15° | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | toolbar.py | 実行時の文 | Enter: keep Backspace: undo | Enter: 確定 Backspace: 戻す | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | toolbar.py | 項目名 | Inside | 内側 | toolbar.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py | 実行時の文 | M: move a side N: notch pair | M: 片側を動かす N: 合印の対 | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | toolbar.py | 報告 | Not a mesh to use here: {0} | ここでは使えないメッシュです: {0} | toolbar.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | toolbar.py | 画面の文 | Pattern objects do not match: pattern edits are paused | 型紙の表示が一致しません。型紙の編集を止めています | toolbar.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 新規 | toolbar.py | 画面の文 | Pattern objects do not match: pattern edits are paused (Ctrl+Z, or Restore Pieces in the AC9 Cloth Sim tab) | 型紙の表示が一致しません。型紙の編集を止めています（Ctrl+Z か、AC9 Cloth Sim タブの「ピースを復元」） | toolbar.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 新規 | toolbar.py | ボタン名 | Pattern Pieces Are Not Blender Objects | 型紙のピースは Blender のオブジェクトとして扱わない | AC9_OT_PatternKeyGuard | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | toolbar.py | 実行時の文 | Pick A, then B F: other way | A → B を選ぶ F: 逆向き | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | toolbar.py | ボタン名 | Pick Object | オブジェクトを選ぶ | AC9_OT_SimPickObject | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | toolbar.py | ツールチップ | Pick the object with the eyedropper: click it in a 3D view (Esc / right click: cancel) | スポイトでオブジェクトを選びます。3D ビューでクリックします（Esc / 右クリックでキャンセル） | AC9_OT_SimPickObject | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | toolbar.py | 画面の文 | Press Done (the tool's header, or the Body panel) before other work | ほかの作業の前に「完了」を押してください（ツール設定の先頭か、ボディのパネル） | toolbar.py | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | toolbar.py | 実行時の文 | Right-click: fasten / unfasten | 右クリック: 留める／外す | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | toolbar.py | ボタン名 | Select | 選択 | AC9_OT_SimPlacePress | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py | 画面の文 | Selection | 選び方 | toolbar.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | toolbar.py | 実行時の文 | Shift circle Alt from center | Shift: 円 Alt: 中心から | toolbar.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | toolbar.py | 実行時の文 | Shift square Alt from center | Shift: 正方形 Alt: 中心から | toolbar.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | toolbar.py | 実行時の文 | Side A, Enter, side B, Enter | A 側 Enter → B 側 Enter | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | toolbar.py | 実行時の文 | Tab: direction Ctrl+wheel: tilt | Tab: 向き Ctrl+ホイール: 傾き | toolbar.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | toolbar.py | 画面の文 | Undo (Ctrl+Z), or Restore Pieces in the AC9 Cloth Sim tab | Ctrl+Z で戻すか、AC9 Cloth Sim タブの「ピースを復元」を押してください | toolbar.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 引き継ぎ | toolbar.py | ボタン名 | Use Tool | ツールを使う | AC9_OT_SimPatternToolsSwitch | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py | 画面の文 | {0} works on {1}, not on {2} | {0} は{1}の上で使います（{2}の上ではなく） | toolbar.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py | 画面の文 | {0}: nothing to work on yet | {0}: まだ使える物がありません | toolbar.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | toolbar.py | 報告 | {0}: on the dressed garment, not placed (Back to Adjusted Shape first) | {0}: 着装中のピースは置き直せません（先に「調整した形に戻す」） | toolbar.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・場所変更 | toolbar.py / ui.py | ボタン名 | Done | 完了 | toolbar.py / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py / ui.py | ツール名 / 実行時の文 | Tape Along | なぞるテープ | AC9_WT_TapeAlong / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py / ui.py | ツール名 / 実行時の文 | Tape Around | 一周テープ | AC9_WT_Measure / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | toolbar.py / ui.py | ツール名 / 実行時の文 | Tape Straight | 直線テープ | AC9_WT_TapeStraight / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | (a duplicate: delete one) | （重複: 1 本消してください） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | (garment) | （衣服） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | (M:N, {0} stretches) | （M:N、{0} 区間） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | (no garment) | （衣服なし） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | (stopped) | （停止） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | , {0} apart (off) | 、{0} 本は離れていてオフ | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | , {0} to check | 、確認が要るもの {0} | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 画面の文 | A garment result has unclear ownership | どの衣服のものか分からない着装の結果があります | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 実行時の文 | a picked corner, edge or line: all picked move | 選んだ点・辺・線の上: 選んだ全部を動かす | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 項目名 | Accurate (Experimental) | 精密（試験中） | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 | 2026-12-01 |  | 0.6.0 の紙 §4 で本人 OK |
| 引き継ぎ | ui.py | 項目名 | Add | 追加 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | add a point on the edge or line | 辺・線に点を足す | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | Add M:N | M:N を追加 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | ボタン名 | Add Selected | 選んだ物を追加 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 画面の文 | Anomaly recording is set per stage | 異常の記録は試験中の設定で段階ごとに指定されています | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 画面の文 | as its mirror image | ミラー像として | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Avatar Silhouette | アバターのシルエット | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 項目名 | Back Hatching | 裏の斜線 | AC9_PT_SimOverlays | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ | ui.py | パネル名 / ボタン名 | Blender | （英語のまま） | AC9_PT_ViewBlender / ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | パネル名 / 項目名 | Body | ボディ | AC9_PT_SimBody | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | BOM | （英語のまま） | AC9_PT_SimMain / ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Building the compute programs for this PC ({0}) | このパソコン用の計算プログラムを作成中（{0} 個） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 / 画面の文 | Buttons: {0} (Experimental Features to edit) | ボタン: {0} 個（編集は試験中の機能をオンに） | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Cannot read experimental settings | 試験中の設定を読み取れません | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | ui.py | 画面の文 | Check the original result folder and pattern, then recheck ownership | 元の結果フォルダーと型紙を確かめてから、もう一度照合してください | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 実行時の文 | click | クリック | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 実行時の文 | click a piece: take it up then click where it goes drag a placed piece: slide it Esc / right-click: deselect | ピースをクリック: 手に持つ 置く所をクリック: 配置 置いたピースをドラッグ: 滑らせる Esc／右クリック: 選択解除 | ui.py | 2026-12-11 | 2026-12-16 | 0.7.0 | 0.7.0 | 2026-12-16 | click a piece: take it up then click where it goes drag a placed piece: slide it Esc: deselect |  |
| 引き継ぎ | ui.py | 実行時の文 | click a seam (again: the next one there; Shift adds) drag its end Ctrl no snapping M move a side N notch pair (Ctrl+N one side) F2 name double-click piece | 縫い目をクリック（もう一度: 次の縫い目、Shift で追加） 端をドラッグ Ctrl スナップなし M 側を移動 N 合印のペア（Ctrl+N 片側） F2 名前 ダブルクリック ピース | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・訳変更 | ui.py | 実行時の文 | click corners first corner / Enter: close type a length Shift 15 deg Backspace undo | 角をクリック 最初の角 / Enter: 閉じる 長さを入力 Shift 15° Backspace 1 つ戻す | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 引き継ぎ・訳変更 | ui.py | 実行時の文 | click points Enter: keep Backspace undo Esc / right-click: cancel click a line: pick | 点をクリック Enter: 確定 Backspace 1 つ戻す Esc / 右クリック: キャンセル 線をクリック: 選択 | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 引き継ぎ・訳変更 | ui.py | 実行時の文 | click points on a piece Enter: finish Shift 15 deg type a length Backspace undo | ピース上の点をクリック Enter: 完了 Shift 15° 長さを入力 Backspace 1 つ戻す | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
|  | ui.py | 実行時の文 | click three body points: keep the ring click a line: pick | ボディの3点をクリック: 輪を確定 線をクリック: 選択 | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 実行時の文 | click two points: pulled taut (over bulges, across hollows) click a line: pick | 2 点をクリック: ぴんと張る（出っ張りの上、くぼみをまたぐ） 線をクリック: 選択 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | click: keep the ring Tab direction Ctrl+wheel tilt (Shift 1 deg) click a line: pick | クリック: 輪を確定 Tab 向き Ctrl+ホイール 傾ける（Shift 1°） 線をクリック: 選択 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | click: select (Shift: add) drag: move drag on nothing: box | クリック: 選択（Shift: 追加） ドラッグ: 移動 何も無い所でドラッグ: 範囲選択 | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | ui.py | 実行時の文 | click: the button then click: its hole Enter: no hole Ctrl: no snapping | クリック: ボタン 次にクリック: 穴 Enter: 穴なし Ctrl: スナップなし | ui.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | ボタン名 | cm | （英語のまま） | AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Collision Silhouettes | コリジョンのシルエット | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Color by Fabric | 生地で色分け | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | ui.py | 実行時の文 / 画面の文 | Compute setup at simulation start | 計算の準備は実行時に行います | ui.py | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 |  |  |  |
|  | ui.py | ボタン名 | Confirm | 確定 | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 実行時の文 | copy the selected pieces | 選んだピースを複製 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | curve / straighten the edge or line | 辺・線をカーブに／まっすぐに | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Delete one and Mirror Copy the other to make them match | 片方を消し、もう片方をミラーコピーすると揃います | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | delete the corner, notch or internal point; whole lines: Whole Pieces | 角・合印・内部の点を削除（線全体は「ピース全体」で） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | delete what is picked | 選んだ物を消す | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | パネル名 | Deleted Pieces | 削除したピース | AC9_PT_SimMissing | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | double-click | ダブルクリック | AC9_PT_SimDraft | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | drag | ドラッグ | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | drag a line or a tape, release: keep Esc / right-click: put back Ctrl+wheel on a laid ring: tilt | 線またはテープをドラッグ、離す: 確定 Esc / 右クリック: 元に戻す 置いた輪の上で Ctrl+ホイール: 傾ける | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 実行時の文 | drag inside a piece, or click two corners Shift circle Alt from center | ピース内でドラッグ、または 2 つの角をクリック Shift: 円 Alt: 中心から | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | ui.py | 実行時の文 | drag inside a piece, or click two corners Shift square Alt from center | ピース内でドラッグ、または 2 つの角をクリック Shift: 正方形 Alt: 中心から | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | ui.py | 実行時の文 | drag, or click two corners Shift circle Alt from center | ドラッグ、または 2 つの角をクリック Shift: 円 Alt: 中心から | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | ui.py | 実行時の文 | drag, or click two corners Shift square Alt from center | ドラッグ、または 2 つの角をクリック Shift: 正方形 Alt: 中心から | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 実行時の文 | Draw | 描く | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | Ellipse | 楕円 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | ui.py | 実行時の文 | Every AC9 tool | AC9 のどのツールでも | ui.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Experimental | 試験中 | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 選択肢 | Fabrics | 生地 | AC9_PT_SimLists | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | FBX: {0} / {1} seams | FBX: 縫い目 {0} / {1} | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Frames in a temp folder | フレームは一時フォルダー | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Frames: on the timeline | フレーム: タイムライン上 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 実行時の文 | from nothing or inside a piece: box select corners and lines | 何もない所かピースの内側から: 角と線をボックス選択 | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | ui.py | 実行時の文 | from nothing: box select (pieces, and lines on the others) | 何もない所から: ボックス選択（ピースと、ほかのピースの線） | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 画面の文 | Garment (old values) | 衣服（古い値） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Garment frozen until the piece is sewn on | ピースが縫い付くまで服をフリーズしています | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | パネル名 | Garment Ownership | 結果と衣服の対応 | AC9_PT_SimLegacyOwner | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 画面の文 | Garments with a result: always | 結果のある衣服: 常に | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | gizmo: move or rotate | ギズモ: 移動と回転を切り替え | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Grid | グリッド | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 画面の文 | Guides are from {0}: Rebuild Auto Guides to use this body | ガイドは {0} のものです: 自動のガイドを作り直すと、このボディに合わせます | ui.py | 2026-12-01 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 | Guides are from {0}: Detect to use this body |  |
| 引き継ぎ | ui.py | ボタン名 | in | （英語のまま） | AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Internal Lines | 内部線 | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Keys | キー一覧 | AC9_PT_SimDraft / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | L/R together | 左右一緒に | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | Line | 線 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Link: place as a pair | リンク: ペアで置く | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | パネル名 | Lists | リスト | AC9_PT_SimLists | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 / 画面の文 | Log | ログ | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | May be slower | 計算が遅くなる場合があります | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Mesh | メッシュ | AC9_PT_SimMain / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | ボタン名 | mm | （英語のまま） | AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 実行時の文 | move (X/Y: axis, type a length, Ctrl: no snap) | 動かす（X/Y: 軸、長さを入力、Ctrl: スナップなし） | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 実行時の文 | move it, with everything picked | 選んだ物と一緒に動かす | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | move what is picked (X/Y: axis, type a length) | 選んだ物を移動（X/Y: 軸、長さを入力） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | move, rotate, scale what is picked about its middle | 選んだ物を真ん中で移動・回転・拡大縮小 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Moved {0} object(s) from directly under the Scene Collection into "{1}" | Scene Collection 直下のオブジェクト {0} 個を「{1}」へ移しました | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | name the piece | ピースに名前を付ける | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 画面の文 | Next: {0} piece(s) from placed | 次回: {0} 枚は配置から開始 | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | ui.py | 画面の文 | No body part: pulled straight | ボディの部位なし: まっすぐ引く | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 画面の文 | No collision object | コリジョンなし | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 画面の文 | No guides: Rebuild Auto Guides, or add one | ガイドがありません: 自動のガイドを作り直すか、ガイドを足してください | ui.py | 2026-12-10 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 | No guides yet: Detect Guides, or add one |  |
| 引き継ぎ | ui.py | 画面の文 | No pair: select two pieces, then Pair | ペアなし: 2 枚を選んで「ペア」 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | No pattern yet | 型紙がまだありません | AC9_PT_SimMain / ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | No placed shapes: Place the pieces again | 配置した形がありません: 「配置」で置き直してください | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Notches | 合印 | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Other garments: obstacles, not moved | 他の衣服: コリジョン、動かさない | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | パネル名 / ボタン名 | Overlays | オーバーレイ | AC9_PT_SimMain / AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Pair: {0} follows | ペア: {0} が付いてくる | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 画面の文 | Pattern editing is paused. No objects were deleted. | 型紙の編集を一時停止しています。オブジェクトは削除していません。 | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | ui.py | 画面の文 | Pattern object mismatch | 型紙のオブジェクトが一致しません | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 項目名 | Pattern Tools | 型紙のツール | AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | Piece | ピース | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Piece Colors | ピースの色 | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Piece Names | ピースの名前 | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | パネル名 | Piece Roles | ピースの役割 | AC9_PT_SimRoles | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Pieces alone ({0}) | 単独のピース（{0}） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | ui.py | 選択肢 / 項目名 | Pins | ピン | AC9_PT_SimLists / AC9_PT_SimOverlays | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Placement Guides | 配置ガイド | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | ui.py | 画面の文 | Preparing the simulation... | シミュレーションの準備中… | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | put a notch on the edge | 辺に合印を付ける | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 / 項目名 | Record Run Anomalies | シミュレーション中の異常を記録 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 画面の文 | Records candidates only (Experimental) | 異常の候補だけを記録（試験中） | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 実行時の文 | Rectangle | 長方形 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Replace FBX | FBX を替える | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Restore {0} Deleted Object(s) | 削除したオブジェクト {0} 個を復元 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Result: folder gone | 結果: フォルダーがありません | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Result: {0}{1} {2} | 結果: {0}{1} {2} | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Results: Log and Saved Runs > Log | 結果は「ログと保存データ」→「ログ」で確認 | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | ui.py | 実行時の文 | right-click | 右クリック | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | rotate what is picked about its middle (type degrees, Shift: 15 deg) | 選んだ物を真ん中で回転（角度を入力、Shift: 15°） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Round: {0} | 回る側: {0} | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Same lines as {0} | {0} と同じ線 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更 | ui.py | 実行時の文 | Saved Runs: measuring | 保存データ: 計測中 | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | Saved Runs: {0:.0f} MB | 保存データ: {0:.0f} MB | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | scale what is picked about its middle (X/Y: one direction, type a factor) | 選んだ物を真ん中で拡大縮小（X/Y: 一方向、倍率を入力） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | select a piece or an internal line (Shift adds) | ピースか内部線を選ぶ（Shift で追加） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | select a piece, a corner, an edge or a line (Shift adds) | ピース・点・辺・線を選ぶ（Shift で追加） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 実行時の文 | select A, then B Enter / click: add Ctrl: invert snapping F: other way | A側、B側を指定 Enter / クリック: 確定 Ctrl: スナップ反転 F: 逆回り | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | ui.py | 実行時の文 | select stretches on A, Enter select stretches on B, Enter: add Ctrl: invert snapping | A側の区間を指定しEnter B側を指定しEnter: 確定 Ctrl: スナップ反転 | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
|  | ui.py | 実行時の文 | select the whole piece (a narrow one, lines on it) | ピース全体を選ぶ（細いピースや、線が乗ったピースでも） | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 項目名 | Selected Seam Lengths | 選択した縫い目の長さ | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Set apart from {0} | {0} とのペアを解除済み | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Set by experimental settings | 試験中の設定で指定されています | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | ui.py | 画面の文 | Settings fix the fabric | 生地は設定で指定されています | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 画面の文 | Settings: {0} | 設定: {0} | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | パネル名 | Setup | セットアップ | AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Shape stays in garment | 形は服に残っています | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Shape: Ctrl+S to keep it | 形: Ctrl+S で残る | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Shape: file never saved | 形: ファイル未保存 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Shape: saved in the blend | 形: blend に保存済み | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Shift+D | （英語のまま） | AC9_PT_SimDraft | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | ボタン名 | Show Overlays | オーバーレイを表示 | AC9_OT_SimOverlaysToggle | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 項目名 | Show Seams with Other Tools | 他のツールでも縫い目を表示 | AC9_PT_SimOverlays | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規 | ui.py | 画面の文 | Simulation ready | シミュレーションの準備完了 | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | ui.py | 実行時の文 / 画面の文 | Skipping {0} unplaced | 未配置の {0} 枚はシミュレーションから除外 | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 画面の文 | Solver preload failed (Sim still starts) | 先読みに失敗（Simは動きます） | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | ボタン名 | Stop | 停止 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | Tape Around (one point) | 一周テープ（1 点で測る） | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 選択肢 | Tapes | テープ | AC9_PT_SimLists | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 | the menu of what is under the cursor | カーソルの下の物のメニュー | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | The spec text is not valid JSON | スペックのテキストが JSON として正しくありません | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 画面の文 | Tools | ツール | AC9_PT_SimDraft / ui.py | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 |  | 型紙パネルの道具ボタンの折りたたみ |
| 引き継ぎ | ui.py | 画面の文 | Undo the last change, or restore the pattern display. | Undoで直前へ戻すか、型紙の表示を復元してください。 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | Waiting for GPU memory | GPUメモリの空きを待機中 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | X / Del | （英語のまま） | AC9_PT_SimDraft | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | ui.py | 画面の文 | {0:.0f} % of the run | {0:.0f} % 完了 | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 画面の文 | {0} / {1} set, {2} to check | {0} / {1} 決定済み、確認が要るもの {2} | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} collision object(s) | コリジョン {0} 個 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} fabric(s) | 生地 {0} 種 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} frames | {0} フレーム | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} frames, {1:.0f} s | {0} フレーム、{1:.0f} 秒 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} guides | ガイド {0} 本 | ui.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | ui.py | 画面の文 | {0} hidden (still simulated) | {0} 枚を非表示（シミュレーションには含まれます） | ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | ui.py | 画面の文 | {0} interlining(s) | 芯地 {0} 種 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} left / right pair(s) no longer mirror images | 左右のペア {0} 組がミラーではなくなっています | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} more garment result(s) | ほか{0}件の着装した衣服 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} only | {0}のみ | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} piece object(s) deleted | ピースのオブジェクト削除: {0} 個 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} piece(s) own distance | ピース {0} 枚が独自の粒子間隔 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 / 画面の文 | {0} seams | 縫い目 {0} 本 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 画面の文 | {0} seams selected | 縫い目 {0} 本を選択中 | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py | 実行時の文 / 画面の文 | {0}: {1} / {2} pieces on | {0}: {1} / {2} 枚オン | ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py / work_screen.py | ボタン名 | Add Avatar | アバターを追加 | AC9_OT_SimAddAvatar / AC9_PT_SimBody | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | ui.py / work_screen.py | ボタン名 | Work Screen | 作業画面 | AC9_OT_SimWorkScreen / AC9_PT_SimMain | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | view_show.py | ボタン名 | Show | 表示 | AC9_OT_ViewShow | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | view_show.py | 実行時の文 | Show everything that is not a garment, a piece or the body in 3D (Collision objects, references, an avatar not set as the Body); a hidden Collision object still collides | 3D に衣服・ピース・ボディ以外のもの（コリジョンオブジェクト、参考に置いたもの、ボディに登録していないアバター）を表示します。隠してもコリジョンとして効きます | view_show.py | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | view_show.py | パネル名 | Show in 3D | 3D の表示 | AC9_PT_View3DShow | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | view_show.py | 実行時の文 | Show the body and the rest of its avatar in 3D; it still collides and is still measured | 3D にボディとそのアバターを表示します。隠してもコリジョンと採寸はそのまま働きます | view_show.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更 | view_show.py | 実行時の文 | Show the garments and placed pieces in this 3D view; the simulation, collisions and seams do not change | この 3D ビューに着装した服と配置したピースを表示します。シミュレーション・コリジョン・縫い目は変わりません | view_show.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ | walk_ui.py | 報告 | , {0} already there | 、{0} 個は既にある | walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | 報告 | , {0} on internal lines skipped | 、内部線の上の {0} 個は飛ばした | walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | 画面の文 | A / B ease-in total | A / B いせ 合計 | walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | 実行時の文 / 画面の文 | Ease-in {0} ({1:+.1f} %) | いせ {0}（{1:+.1f} %） | walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | ツールチップ | Lay the notches of one side of the active seam where the other side's are, at the same fraction of each side's length (the seam's ease spread over its segments in proportion; twins follow) | アクティブな縫い目の片側の合印を、反対側の合印と同じ位置（各側の長さに対する同じ割合）に置きます（縫い目のいせは区間ごとに比例配分され、ペアも連動します） | AC9_OT_SimMatchNotches | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | ボタン名 | Match Notches | 合印をそろえる | AC9_OT_SimMatchNotches | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | 実行時の文 / 画面の文 | Notches A {0} B {1} | 合印 A {0} B {1} | walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | ボタン名 | Notches from BOM | BOM から合印 | AC9_OT_SimNotchesFromBOM | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | ツールチップ | Read the notches of the BOM onto the pattern (the pieces read from it; notches already there are kept) | BOM の合印を型紙に読み込みます（そこから読み込んだピースに対して。すでにある合印は保たれます） | AC9_OT_SimNotchesFromBOM | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | 画面の文 | This seam cannot be walked | この縫い目はたどれません | walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | walk_ui.py | 報告 | {0} notch(es) on {1} piece(s) | ピース {1} 枚に合印 {0} 個 | walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | walk_ui.py | 画面の文 | {0} notch(es) unpaired | ペアの無い合印 {0} 個 | walk_ui.py | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | walk_ui.py | 報告 | {0}: {1} notch(es) on {2}; each segment eases {3:+.1f} % | {0}: {2} に合印 {1} 個。各区間のいせ {3:+.1f} % | walk_ui.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
|  | work_screen.py | ツールチップ | Add the add-on's avatar (CC0) to this scene, to dress. It is set as the Body when none is set | アドオン付属のアバター（CC0）をこのシーンに追加します。服を着せる対象です。ボディが未設定ならボディに設定します | AC9_OT_SimAddAvatar | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ | work_screen.py | 報告 | An avatar is already in the scene ({0}); to hide it, use {1} in the 3D view's header | アバターはすでにシーンにあります（{0}）。隠すときは 3D ビューのヘッダーの［{1}］を使ってください | work_screen.py | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
|  | work_screen.py | 押せない理由 / 画面の文 | Not in a separate window | 別に開いたウィンドウでは使えません | work_screen.py | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 | 2026-12-10 |  |  |
| 英語変更 | work_screen.py | ツールチップ | Show the AC9 Cloth Sim workspace: the 3D view on the left, the pattern in the middle with the tools and the sidebar, the Properties editor's Tool tab (the selected piece's or seam's settings) on the right. Made anew on every press: anything changed in it is put back as it was | AC9 Cloth Sim の作業画面を表示します。左に 3D ビュー、中央にツールとサイドバーつきの型紙、右にプロパティエディターのツールタブ（選んだピースや縫い目の設定）。押すたびに作り直し、作業画面の中で変えたところは元に戻ります | AC9_OT_SimWorkScreen | 2026-12-01 | 2026-12-08 | 0.7.0 | 0.7.0 |  | Show the AC9 Cloth Sim workspace: the 3D view on the left, the pattern in the middle with the tools and the sidebar, the Properties editor's Tool tab (the selected piece's or seam's settings) on the right. Made the first time, shown again after; one made by an older version of the add-on is replaced |  |
| 引き継ぎ | work_screen.py | 報告 | The avatar file has no collection {0} | アバターのファイルにコレクション {0} がありません | work_screen.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | work_screen.py | 報告 | The avatar file is missing: {0} | アバターのファイルがありません: {0} | work_screen.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ | work_screen.py | 報告 | The workspace file is missing: {0} | ワークスペースのファイルがありません: {0} | work_screen.py | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | (edited) | （編集済み） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | (internal) An AC9 tool's click: what it does depends on what is clicked | （内部）AC9 のツールのクリック: クリックしたものによって動作が変わります | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | (internal) An AC9 tool: the note by the cursor over what it cannot work on | （内部）AC9 のツール: 作用できないものの上でカーソルのそばに出す注記 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | (internal) Edit Pieces: what is under the cursor | （内部）ピース編集: カーソル下にある物 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | (internal) Edit Seams: the seam or end under the cursor | （内部）縫い目編集: カーソルの下の縫い目または端 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更・検査の外 | （不明） | 不明（検査で通らない） | (Transform Pattern, Edit Pattern, ...) | （型紙変形・型紙編集など） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | 3D Drape (FBX) | 着装の FBX | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | 3D Not Updated | 3D は未更新 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | 3D Placement: place pieces in the 3D view (in the pattern view it only selects) | 3D 配置: ピースは 3D ビューで配置します（型紙ビューでは選ぶだけです） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | >>> Enter / click: add the seam <<< | >>> Enter / クリック: 縫い目を確定 <<< | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | a dart: Close Dart | ダーツ: ダーツを閉じる | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | A different runtime location was imported | 別の場所の物理エンジンが読み込まれています | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | A girth through one point with a chosen direction | ボディの1点と指定した向きで一周を測ります | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | A girth through three points on the body | ボディの3点を通る断面で一周を測ります | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | A mountain fold seen from the pattern's face: the side turns behind the face (in towards the body when the face looks out) | 布の表から見て山折り: 倒す側が布の裏へ倒れます（表が外を向いていればボディの側へ） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | a pattern piece | 型紙のピース | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | a piece of the pattern | 型紙のピース | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | a placed piece | 配置したピース | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | a real corner | 本当の角 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | a seam on one piece (a dart): Close Dart trues a dart's mouth | 1 枚のピース上の縫い目（ダーツ）です。「ダーツを閉じる」で口を整えます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | A valley fold seen from the pattern's face: the side turns over onto the face (out away from the body when the face looks out) | 布の表から見て谷折り: 倒す側が布の表の上へ返ります（表が外を向いていればボディから離れる側へ） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | A: click one edge | A側: 1辺をクリック | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | A: click the END | A側: 終点をクリック | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | A: click the START | A側: 始点をクリック | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | AC9 Cloth Sim result | AC9 Cloth Sim の結果 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | AC9 Cloth Sim: no frame | AC9 Cloth Sim: フレームなし | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規・場所変更・検査の外 | （不明） | 不明（検査で通らない） | AC9 Cloth Sim: the physics engine files were missing, so they are being restored (nothing is downloaded). Press again when you are told it is ready | AC9 Cloth Sim の物理エンジンのファイルが消えていたため、復旧しています（再ダウンロードはしません）。準備ができたとお知らせしたら、もう一度押してください | （場所不明） | 2026-12-08 | 2026-12-08 | 0.6.1 | 0.6.1 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | AC9 pattern collection is not in this view layer; the views were not separated | AC9 の型紙コレクションがこのビューレイヤーにないため、ビューを分けられませんでした | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Accessory | 副資材 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Actions (3D Placement) | 操作（3D 配置） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Add a corner on the edge under the cursor | カーソルの下の辺に角を足します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Add Dart at Middle | 中点にダーツを追加 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Add Notch | 合印を追加 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Add Notch at Middle | 中点に合印を追加 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Add Point | 点を追加 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | AI companion | AI コンパニオン | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | All pieces back to their placed shapes? | 全部のピースを配置した形に戻しますか？ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Along | なぞる | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Along the body | ボディに沿って | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Along the Body | ボディに沿って | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Along the body's surface through clicked points | クリックした点を通ってボディの表面に沿います | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Along the body's surface through the points | 点を通ってボディの表面に沿います | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Also draws in the other view: the same setting | もう一方のビューにも描く項目（同じ設定） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | an edge going on past the seam end is a dart's leg: Close Dart trues a dart's mouth | 縫い目の端から続く辺がダーツの脚です。「ダーツを閉じる」で口を整えます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | an obstacle | コリジョン | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Around | 一周 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Around (deg) | まわりの角度 (°) | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | B: click one edge | B側: 1辺をクリック | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | B: click the END | B側: 終点をクリック | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | B: click the START | B側: 始点をクリック | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Back | 後ろ身頃 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Back Leg | 後ろパンツ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Back length | 背丈 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Band on Edge lays it there now. | 今すぐ載せるなら「帯を縁に載せる」。 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Base Color is controlled by nodes | このマテリアルのベースカラーはノードで設定されています | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Before AC9 Cloth Sim | AC9 Cloth Sim の前 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Belt Loop | ベルトループ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | bent | 曲げて | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | Blender's object copy, join, parent and move to a collection are not used on pattern pieces: use the AC9 commands (Shift+D copies pieces) | Blender のオブジェクトの複製・結合・親子付け・コレクション移動は型紙のピースには使いません。AC9 の操作を使ってください（Shift+D でピースを複製） | （場所不明） | 2026-12-10 | 2026-12-10 | 0.7.0 | 0.7.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | body (pattern: picks pieces) | ボディ（型紙: ピースを選ぶ） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | body (tape), pattern (length) | ボディ（テープ）、型紙（長さ） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Both sides of the fold are simulated as two layers | 折りの両側を 2 層としてシミュレートします | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Building the cloth | 布を組み立て中 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Bust | バスト | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Button | ボタン | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Cancelling runtime repair... | 復旧を中止しています… | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Center | 中央へ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Change the active seam | アクティブな縫い目を変えます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Change the ring's direction (Auto, Level, Front-back, Side) | 輪の向きを変えます（自動、水平、前後、側面） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Check a local paste before sharing; copying can fail silently. | コピーできない場合もあるため、共有前にローカルで貼り付けて確認してください。 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Check and Fix | 点検と直し | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Choose a point away from the line between the first two points | 最初の2点を結ぶ線から離れた位置を指定してください | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | Choose this pin: its details in Properties > Tool; while painting, the brush paints it | このピンを選びます。中身はプロパティの「ツール」に出ます。塗っている間は、筆がこのピンを塗ります | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Click | クリックで指す | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Click the start and end on an outline or internal line | 外周・内部線上で始点と終点をクリックします | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Clipboard history or sync is controlled by your OS. | クリップボードの履歴や同期はOSの設定に従います。 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Clone as Pattern (+Sew) | 型紙として複製（+縫う） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Closed | 閉じる | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Collar | 衿 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Collar Stand | 台衿 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Color pieces by fabric while piece colors are enabled; Freeze and Off keep their state colors | ピースの色がオンのとき生地ごとに色分けします。フリーズやオフのピースは状態の色のままです | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | construction lines | 補助線 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Continue | 続行 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Copy Diagnostics | 診断情報をコピー | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Crotch height | 股下 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Cuff | カフス | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Curve / Straighten | 曲線 / 直線 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Default | デフォルト | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Delete Line | 線を削除 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Delete Old Runs ({0:.0f} MB) | 古い結果を削除 ({0:.0f} MB) | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更・検査の外 | （不明） | 不明（検査で通らない） | Delete pieces with X in an AC9 tool | ピースは AC9 のツールの X で消します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Delete Point | 点を削除 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Delete what is under the cursor (a corner, a notch, an internal line's end), else what is picked: an internal line, a seam, a measurement, or the selected pieces (asks first) | カーソル下の物（角・合印・内部線の端）を削除します。なければ選択中の物（内部線・縫い目・採寸・選択したピース）を削除します（先に確認します） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Diagnosis Results | 診断結果 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | did not start as shown | 画面の形から始まらなかった | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Don't Merge | しない | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 |  | 名前の変更「1 枚にまとめる」（12/15 本人） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Drag a line Ctrl+wheel: tilt | 線をドラッグ Ctrl+ホイール: 傾き | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Drag: bend the curve | ドラッグ: カーブを曲げる | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Drag: bend the curve C: straighten | ドラッグ: カーブを曲げる C: 直線に戻す | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Drag: box select | ドラッグ: 範囲選択 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Drag: move span K: add point C: curve | ドラッグ: 1辺を移動 K: 点を追加 C: カーブ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Drag: move the end | ドラッグ: 端を移動 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Drag: move the point X: delete point | ドラッグ: 点を移動 X: 点を削除 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Drag: move X: delete corner | ドラッグ: 移動 X: 角を削除 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Drag: slide X: delete notch | ドラッグ: 合印を移動 X: 合印を削除 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Draw the add-on's overlays in 3D (seams, piece colors, guides, ...) | 3D にアドオンのオーバーレイ（縫い目、ピースの色、ガイドなど）を描画します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Draw the add-on's overlays on the pattern (seams, piece colors, names, ...) | 型紙の上にアドオンのオーバーレイ（縫い目、ピースの色、名前など）を描画します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Dressed | 着装 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Ease | ゆとり | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | edges sewn together | 辺どうしが縫われている | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Edit Measure: drag a line or a tape release: keep Esc / right-click: put back | 採寸編集: 線またはテープをドラッグ 離す: 確定 Esc / 右クリック: 元に戻す | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Edit Measure: tilt the ring under the cursor (else the picked one) forward / back | 採寸編集: カーソル下の輪（なければ選択中の輪）を前後に傾けます | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | empty space | 何もない所 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | even spacing | 等間隔 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Experimental Features | 試験中の機能 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Export it from the same garment as the BOM | BOM と同じ服から書き出した FBX を使ってください | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Facing | 見返し | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Fast Simulation Start | シミュレーション高速起動 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Fasteners | 留め具 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Fill Hole | 穴をふさぐ | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | Finish Painting | 塗り終える | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Flap | フラップ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | flat | 平ら | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Flip A | A を反転 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Flip B | B を反転 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Floor | 床 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | fold stretches it | 折りで伸びた | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | found by Diagnose | 診断で見つかった | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Frames: dropped (shape kept) | フレーム: 削除済み（形は残っています） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Frames: off (shape kept) | フレーム: オフ（形は残っています） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | From | 始点 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Front | 前身頃 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Front Leg | 前パンツ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | front to back | 前後 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Front-back | 前後 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Full simulation state is unavailable; Simulate rebuilds from the shown shape | シミュレーションの全状態を使えません。シミュレートは表示中の形から作り直します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Fusible Tricot | 接着芯（トリコット） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Garment Wireframe | 衣服のワイヤーフレーム | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Gizmo | ギズモ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Go on from the last result (frozen pieces stay) | 前回の結果から続けます（フリーズしたピースはそのまま） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Go on from the last result (or, before one, from the placement) until stopped (Esc keeps it) | 前回の結果から（まだ無ければ配置から）、止めるまで続けます（Esc で今の状態を残します） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Goes once round, its two ends meeting (a rib, a waistband) | 1 周して両端が突き合わせになります（リブ・腰帯など） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Goes round, its left end (on the pattern) over the right by the overlap | 1 周して、型紙の左端が右端の上に「重なり」の幅だけ重なります | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Goes round, its right end (on the pattern) over the left by the overlap | 1 周して、型紙の右端が左端の上に「重なり」の幅だけ重なります | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | Grab Radius (mm) | つかむ半径 (mm) | （場所不明） | 2026-12-22 | 2026-12-22 | 未公開 | 未公開 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | grain lines | 地の目線 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Half inward, half outward | 半分内側、半分外側 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | Hatch the back of the pieces in 3D in black and white, whatever the fabric's color | 3D でピースの裏に白黒の斜線を引きます。生地の色にかかわらず見分けられます | （場所不明） | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Hem Band | 裾ベルト | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Hip | ヒップ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Hold the seam to a tape on the body while it is simulated: it is drawn towards the tape and can slide along it. Lay the tape with Measure (Tape Around / Along) first | シミュレート中、縫い目をボディの上のテープに留めます。縫い目はテープへ引き寄せられ、テープに沿ってスライドできます。先に採寸（一周テープ / なぞるテープ）でテープを置いてください | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Hotkeys | ショートカットキー | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | How long the seam is held to its tape: to the end, or only while it is sewn (released when gravity comes on) | 縫い目をテープに留めておく期間。最後まで、または縫っている間だけ（重力がかかると外れます） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | How the seam is pulled together while it is sewn: straight, or round a body part on the side chosen (a test feature). Round: closed in the stage its pieces come in, not held open for a later one | 縫っている間に縫い目をどう引き寄せるか。直線、または選んだ側でボディの部位のまわりに回します（試験中の機能）。回す場合: ピースが入る段で閉じ、後の段まで開けたままにはしません | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | In the 3D view, on the pieces as placed or dressed | 3D の画面で、配置した形か着装した形のピースに | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | In the AC9 Cloth Sim work screen, wherever the mouse is. Elsewhere the key does what it did before (Space keeps Blender's playback, tools or search action) | AC9 Cloth Sim の作業画面の中で、マウスの位置にかかわらず効きます。ほかの画面では、そのキーは今までどおりの働きです（Space は Blender 標準の再生・ツール・検索の設定に従います） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | In the pattern view, on the pieces laid out as the pattern | 型紙の画面で、型紙の並びのピースに | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Inputs changed; Simulate rebuilds from the shown shape | 入力が変わりました。シミュレートは表示中の形から作り直します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | inside the body | ボディの中 | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Inside the body {0} ({1} pieces), through cloth {2}; stretch up to x{3} | ボディの中 {0}（{1} 枚）・布の交差 {2}・伸び最大 ×{3} | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Invalid pattern objects: {0} | 型紙として扱えないオブジェクト: {0} | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Jacket | ジャケット | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | K: add point C: curve N: notch | K: 点を追加 C: カーブ N: 合印 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Keep Old Runs | 古い結果を残す | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Keep Simulate Frames | シミュレートのフレームを残す | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Keep the fold direction and angle without turning a whole side when placed | 山谷と角度を保ち、配置時に片側全体を倒す操作は行いません | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Knee L | 膝囲 左 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Knee R | 膝囲 右 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Layer | レイヤー | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Layer has no effect | レイヤーが効かない | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | left after fitting | 寄せた後に残った | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Left on Top | 左端が上 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | left to right | 左右 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | lines outside the pieces | ピースの外の線 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | List | リスト | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | List what may make the next run start other than as shown, and what to do for each | 次のシミュレーションが表示と違う形で始まりそうな所と、それぞれの直し方を一覧にします | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Loading the solver | ソルバーを読み込み中 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Local Sim | ローカルシム | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Make the corner smooth (the curve handles either side of it stay on one line, so the outline does not kink there) or sharp again | 角をなめらかにする（両側のカーブのハンドルが一直線のまま動き、外周がそこで折れない）、またはとがった角に戻します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Make the point of the internal line smooth (the curve handles either side of it stay on one line, so the line does not kink there) or sharp again | 内部線の点をなめらかにする（両側のカーブのハンドルが一直線のまま動き、線がそこで折れない）、またはとがった点に戻します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Make the tool the active one (turning the pattern tools on for one of them); pressed again, back to Whole Pieces | このツールをアクティブにします（型紙のツールの場合は型紙ツールをオンにします）。もう一度押すと「ピース全体」に戻ります | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Mark the seam as checked | 縫い目を確認済みにします | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | marks | 印 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Merge into A | Aにまとめる | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 |  | 名前の変更「1 枚にまとめる」（12/15 本人） |
| 検査の外 | （不明） | 不明（検査で通らない） | Merge into B | Bにまとめる | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 |  | 名前の変更「1 枚にまとめる」（12/15 本人） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | middle | 中央 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Missing pattern objects: {0} | 型紙のオブジェクトがありません: {0} | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Mountain | 山折り | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Move side A's notches | A 側の合印を動かします | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Move side B's notches | B 側の合印を動かします | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | moved by hand | ビューで動かした | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Neck | 首回り | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Neck height | 首付根高 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Neckband | 衿リブ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Newton Python | Newton の Python | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | No body, Collision object or floor: sewn without gravity and stopped there (turn on Floor (Z = 0) or add a Collision object to drape) | ボディ・コリジョンオブジェクト・床がありません: 重力なしで縫って止めました（垂らすには床（Z = 0）をオンにするかコリジョンオブジェクトを足してください） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | No closed ring passes through these points; choose another third point | 3点を通る閉じた輪がありません。3点目を指定し直してください | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | No NVIDIA driver was found: the simulation needs an NVIDIA GPU and its driver. Install the NVIDIA driver | NVIDIA ドライバーが見つかりません。シミュレーションには NVIDIA の GPU とそのドライバーが要ります。NVIDIA ドライバーを入れてください | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | No pattern document matches the saved pattern | 保存時の型紙と一致する型紙データがありません | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | No problems ({0} pieces); stretch up to x{1} | 問題なし（{0} 枚）・伸び最大 ×{1} | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | No saved simulation state; Simulate rebuilds from the shown shape | 保存したシミュレーションの状態がありません。シミュレートは表示中の形から作り直します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | No Side | 指定なし | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | No valid simulation checkpoint; Simulate rebuilds from the shown shape | 有効なシミュレーションの途中状態がありません。シミュレートは表示中の形から作り直します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Notch This Side | 合印をこちら側だけ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Objects from another pattern document: {0} | 別の型紙データのオブジェクト: {0} | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Objects without a pattern: {0} | 型紙データに無いオブジェクト: {0} | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | On/Off | オン/オフ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | One | 1 個ずつ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | One Edge | 1辺 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | One Point / Direction | 1点・向き指定 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・場所変更・検査の外 | （不明） | 不明（検査で通らない） | only the object | オブジェクトだけが消えます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Only the selected pieces, until stopped (Esc keeps it) | 選んだピースだけを、止めるまでシミュレートします（Esc で今の形を残します） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Open the local responsiveness log folder | このPCに保存した応答時間のログフォルダーを開きます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Orientation | 向き | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Orientation (deg) | 向き (°) | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Other | その他 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Other Objects | その他 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Outside | 外側 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Overlap | 重なり | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Overlays are off | オーバーレイがオフです | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | Paint adds the pin, Erase takes it away (the brush's weight 1 or 0) | 「塗る」はピンを塗り、「消す」は塗ったピンを消します（筆の重み 1 か 0） | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Pants | パンツ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | pattern | 型紙 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Pattern & 3D | 型紙・3D | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | pattern (3D seam lines: select) | 型紙（3D の縫い線: 選ぶ） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | pattern (on the garment: picks the piece) | 型紙（着装した服の上: ピースを選ぶ） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Person | 人 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Physical Fabric | 物理量の生地 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Pick the body in the Body panel | 「ボディ」パネルでボディを選んでください | （場所不明） | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Pick this button (or this closure's buttons): their settings in Properties > Tool (AC9 Button). Shift+click adds them to the picked ones or takes them out | このボタン（またはこの合わせのボタン全部）を選びます。設定はプロパティ > ツール（AC9 ボタン）。Shift+クリックで選択に足す・外す | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Pick this measurement: its settings show in the Properties editor's Tool tab | この採寸を選択します。設定はプロパティエディターのツールタブに表示されます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Pick this seam (the Tool tab shows it) | この縫い目を選びます（ツールタブに出ます） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Pick this seam; Shift+click adds it to the picked ones or takes it out | この縫い目を選びます。Shift+クリックで選択に足す・外す | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Piece drift | ピースのずれ | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Piece List | ピースのリスト | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | pieces and internal lines | ピースと内部線 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | pieces overlap | ピースが重なっている | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | Pin Painting | ピンの塗り | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | Pin Painting was finished first | 先にピンの塗りを終えました | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Place could not start | 配置を始められませんでした | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Place: click pieces first (Shift: more), then drag to where they go | 配置: 先にピースをクリックで選び（Shift: 追加）、置きたい所へドラッグしてください | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Place: click the piece to take it up again, or drag to place it | 配置: ピースをもう一度クリックすると手に持ちます（ドラッグでも置けます） | （場所不明） | 2026-12-11 | 2026-12-11 | 0.7.0 | 0.7.0 | 2026-12-11 |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | placed | 配置 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Placket | 前立て | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Pocket | ポケット | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Preparing the compute programs | 計算プログラムを準備中 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Problem areas: pattern and 3D; stretch and face side: 3D | 問題箇所は型紙と3D、伸びと表裏は3Dに表示します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Problems | 問題 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Pulled taut between two points: over the bulges, across the hollows | 2点の間をぴんと張ります。膨らみの上を越え、くぼみをまたぎます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Put a notch on the outline under the cursor | カーソルの下の外周に合印を入れます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Put it in the BOM's folder, the only FBX there | FBX は BOM と同じフォルダーに 1 本だけ置いてください | （場所不明） | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Put the held pieces down where they were: deselect | 手に持っているピースを元の所に置いたまま、選択を解除します | （場所不明） | 2026-12-12 | 2026-12-12 | 0.7.0 | 0.7.0 | 2026-12-12 |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Record UI Timing | 操作の待ち時間を記録 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Recorded Run Checks | シミュレーション時の検査記録 | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Remove Corner | 角を消す | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Remove the corner under the cursor (its two edges become one straight edge) | カーソル下の角を削除します（2つの辺が1本の直線の辺になります） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Rename this garment | この服の名前を変えます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Reset Position | 位置を戻す | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Restart | やり直し | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Restart from the placement? | 配置からやり直しますか？ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・訳変更・検査の外 | （不明） | 不明（検査で通らない） | Review the add-on version, Blender version and OS, then copy them without sending anything | アドオンのバージョン・Blenderのバージョン・OSを確認してコピーします。送信はしません | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Right on Top | 右端が上 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Rotate | 回転 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Round the body | ボディを一周 | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Round the body through three points or one point and direction | ボディの3点、または1点と向きで一周を測ります | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Round, 2 holes | 丸・2つ穴 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Round, 4 holes | 丸・4つ穴 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Run | 実行 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Run a menu item on what was under the cursor | カーソルの下にあった物にメニューの項目を実行します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Run anomaly candidates (history; see the run log) | シミュレーション中の異常候補の履歴（実行ログを参照） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Run anomaly recording enabled | シミュレーション中の異常の記録が有効 | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Run anomaly recording: on, no candidates recorded | シミュレーション中の異常の記録: オン、候補の記録なし | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Run anomaly recording: state unavailable; see the run log | シミュレーション中の異常の記録: 状態不明。実行ログを確認してください | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Run anomaly recording: {0} candidate(s); see the run log | シミュレーション中の異常の記録: 候補{0}件。実行ログを確認してください | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Runtime repair cancelled | 復旧を中止しました | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Runtime repair failed; use Blender's installer | 復旧できませんでした。Blenderのインストーラで物理エンジンを入れ直してください | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | same distance | 同じ距離 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Scale | 拡大縮小 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Seam | 縫い目 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Seam Color | 縫い目の色 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Seam Fold | 縫い目の折り | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Seams are decided by the FBX exported with the BOM | 縫い目は BOM と一緒に書き出した FBX で決まります | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Select pieces with the same material | 同じマテリアルのピースを選択 | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Select the highlighted edge on an outline or internal line | 外周・内部線の強調表示された1辺を選びます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Select this garment's pattern pieces (Shift: add them to the selection), e.g. then switch them on with the state buttons and Invert Selection to switch the rest off | この服の型紙ピースを選択します（Shift: 選択に追加）。続けて状態のボタンでオンにし、選択を反転して残りをオフにする、などに使います | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Selected | 選択 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Selected Pieces Only | 選んだピースだけ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Selected pieces: | 選んだピース: | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Several garment results belong to the same pattern document | 同じ型紙に複数の着装した服が対応しています | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Several pattern documents match the saved pattern | 保存時の型紙と一致する型紙データが複数あります | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Sew and simulate from the placement | 配置から縫ってシミュレートします | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Sew this seam or not | この縫い目を縫うかどうか | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Shank | 足付き | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Sharp Corner | 角をとがらせる | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Shirt | シャツ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show a grid under the pattern (1 / 10 / 100 mm as you zoom); snapping to it works only while shown | 型紙の下にグリッドを表示します（ズームに応じて 1 / 10 / 100 mm）。グリッドへのスナップは表示中だけ効きます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Show body measurement lines and labels, and corresponding garment measurement lines in 3D | 3Dにボディの採寸線と数値、対応する服の採寸線を表示します | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show collision mesh silhouettes on the pattern without changing simulation collisions | 型紙にコリジョンのシルエットを表示します。シミュレーションの衝突設定は変更しません | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show Fabric Thickness | 生地の厚みを表示 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show garment thickness in 3D independently of Overlays | 3Dの服に厚みを表示します。オーバーレイとは独立した設定です | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show Hints | 操作の説明を表示 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show internal lines in 3D; selected lines may remain highlighted when this is off | 3Dに内部線を表示します。オフでも選択中の線の強調が残る場合があります | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show manual tapes in 3D and measurement lines and values on the pattern | 3Dの手動テープと、型紙の採寸線・数値を表示します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show or hide in this 3D view (not Overlays: the simulation, collisions and seams do not change) | この 3D ビューでの表示を切り替えます（オーバーレイではありません。シミュレーション・コリジョン・縫い目は変わりません） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show or hide the AC9 overlays in both views | 両方のビューの AC9 オーバーレイを表示／非表示にします | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Show or hide this piece in the 3D view only (still simulated, still collides, seams still pull) | このピースを 3D ビューで表示・非表示にします（シミュレーション・衝突・縫い目はそのまま） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show pattern notches and matching lines; the selected seam dots in 3D follow Seams | 型紙の合印と対応線を表示します。3Dの選択縫い目の点は縫い目表示に従います | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show pattern seams for reference with other tools; this does not enable seam editing | 他のツールでも型紙の縫い目を参照表示します。縫い目を編集できるようにはなりません | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show piece names on the pattern | 型紙にピース名を表示します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show piece state colors on the pattern and in 3D; selection highlighting remains visible | 型紙と3Dにピースの状態色を表示します。オフでも選択中の強調表示は残ります | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show placement guides in 3D | 3Dに配置ガイドを表示します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Show Refusals by the Cursor | できない理由をカーソル横に表示 | （場所不明） | 2026-12-01 | 2026-12-10 | 0.6.0 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show seams in 3D; pattern seams are controlled separately | 3Dの縫い目を表示します。型紙の表示とは独立した設定です | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show the active dart folded shut: the outline either side of its mouth as it runs on when sewn (dotted, on the pattern) | アクティブなダーツを閉じた状態で表示します。縫い合わせたときの口の両側の外周のつながりを、型紙の上に点線で示します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show the avatar silhouette on the pattern | 型紙にアバターのシルエットを表示します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show the garments' wireframe in 3D: the cloth the simulation moves, before its display thickness | 3D に服のワイヤーフレームを表示します。シミュレーションが動かす布を、表示用の厚みを付ける前の形で描きます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show the move gizmo on what is picked (W: rotate) | 選んだ物に移動のギズモを出す（W: 回転） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 英語変更・検査の外 | （不明） | 不明（検査で通らない） | Show the painted pins in 3D while Simulate runs | シミュレート中に、塗ったピンを 3D に出します | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  | Show the painted pins in 3D while Simulate runs (a test feature) |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show the rotate gizmo on what is picked (W: move) | 選んだ物に回転のギズモを出す（W: 移動） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Show the selected seam lengths and their difference on the pattern | 型紙に選択した縫い目の両側の長さと差を表示します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Side | サイド | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Side A, hatched on the pattern, is merged onto side B (blue): only side B is simulated and side A follows it as a second layer, its weight and bending added to side B | 型紙で斜線の A 側を B 側（青）にまとめます。B 側だけをシミュレートし、A 側は 2 層目として付いていきます。重さと曲げ硬さは B 側に足します | （場所不明） | 2026-12-01 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 | Only side B (blue) is simulated; side A, hatched on the pattern, follows it as a second layer, its weight and bending added to side B | 名前の変更「1 枚にまとめる」（12/15 本人） |
| 検査の外 | （不明） | 不明（検査で通らない） | Side B, hatched on the pattern, is merged onto side A (orange): only side A is simulated and side B follows it as a second layer, its weight and bending added to side A (a placket folded and sewn shut, a vent's facing) | 型紙で斜線の B 側を A 側（オレンジ）にまとめます。A 側だけをシミュレートし、B 側は 2 層目として付いていきます。重さと曲げ硬さは A 側に足します（折って縫い閉じた剣ボロ、ベントの見返しなど） | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 | 2026-12-15 |  | 名前の変更「1 枚にまとめる」（12/15 本人） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Side Panel | 脇 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Simulate pulls it from this ring onto the sewn edge by its seams. | シミュレートすると、この輪の位置から縫い目に引かれて縁に縫い付きます。 | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Simulate restarts from the shown shape; velocity and contact history are reset | シミュレートは表示中の形から始め直します（速度と接触の履歴はリセット） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Simulation code changed; Simulate rebuilds from the shown shape | シミュレーションのコードが変わりました。シミュレートは表示中の形から作り直します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Simulation runtime is unavailable; open add-on preferences | 物理エンジンを利用できません。アドオンの設定を開いてください | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Simulation Working Directory | 作業用の一時フォルダー | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Skirt | スカート | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Skirt Panel | スカートパネル | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Sleeve | 袖 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Sleeve Panel | 袖パネル | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Sleeve Placket | 袖前立て | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Smooth Radius | ならす半径 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Smooth Radius (mm) | ならす半径 (mm) | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Smooth Strength | ならす強さ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Spec | スペック | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Split Edge | 辺を分ける | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Start Simulate, or stop it while it runs | シミュレートを始めます。実行中に押すと止めます | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Starting the GPU | GPUを起動中 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Status | 状態 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | still moving at the end | 最後まで動いていた | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Straight (taut) | 直線（ぴんと張る） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Straight between the points (through the air) | 点と点を直線で（宙を通る） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Straighten | まっすぐに戻す | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Strength Factor | 強化倍率 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Stretch | 伸び | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Stretch (x) | 伸ばす (倍) | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Symmetrize: Keep Left | 対称にそろえる（左を残す） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Symmetrize: Keep Right | 対称にそろえる（右を残す） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Tape Around: click the first point Esc: cancel | 一周テープ: 1点目をクリック Esc: キャンセル | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Tape Around: click the second point Backspace: back Esc: cancel | 一周テープ: 2点目をクリック Backspace: 1点戻る Esc: キャンセル | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | Tape Around: {0}click the third point to keep Backspace: back Esc: cancel | 一周テープ: {0}3点目をクリックで確定 Backspace: 1点戻る Esc: キャンセル | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規・場所変更・検査の外 | （不明） | 不明（検査で通らない） | The AC9 Cloth Sim physics engine files were missing and have been restored (nothing was downloaded) | AC9 Cloth Sim の物理エンジンのファイルが消えていたため、復旧しました（再ダウンロードはしていません） | （場所不明） | 2026-12-08 | 2026-12-08 | 0.6.1 | 0.6.1 |  |  |  |
| 新規・場所変更・検査の外 | （不明） | 不明（検査で通らない） | The AC9 Cloth Sim physics engine is ready. Press the button again | AC9 Cloth Sim の物理エンジンの準備ができました。もう一度押してください | （場所不明） | 2026-12-08 | 2026-12-08 | 0.6.1 | 0.6.1 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | the body | ボディ | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | the body and the pattern | ボディと型紙 | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | The body part whose axis the seam is pulled round (a test feature) | 縫い目を回して引き寄せる軸にするボディの部位（試験中の機能） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The buttons and zippers | ボタンとファスナー | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | The garment is sewn and dressed again from the start; the current result is replaced (its job folder stays) | 服を最初から縫って着装し直します。今の結果は置き換えられます（ジョブのフォルダーは残ります） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The garment was edited; Simulate rebuilds from the shown shape | 服が編集されました。シミュレートは表示中の形から作り直します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The garment's fabrics and interlinings | 衣服の生地と芯地 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | The garment's run could not be compared with its mesh | 服のシミュレーション結果をメッシュと照合できませんでした | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | The garment's run folder is not here: the next run starts from the garment as shown | 服の結果フォルダーがありません。次のシミュレーションは表示中の服から始まります | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | The garment's saved run did not match what is shown: it goes on from the garment as shown | 保存された結果が表示中の服と合わないため、表示中の服から続けます | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The garments and pieces | 衣服とピース | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | the ground | 地面 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | The last run did not start as shown: {0}. Undo it (Ctrl+Z) and press again; see the recorded run checks | 前回のシミュレーションは表示と違う形で始まりました: {0}。「シミュレーション時の検査記録」を確認し、元に戻して（Ctrl+Z）もう一度実行してください | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・訳変更・検査の外 | （不明） | 不明（検査で通らない） | The NVIDIA driver is older than this add-on needs (CUDA {0}, needs {1} or newer): the run may fail. Update the NVIDIA driver with the NVIDIA App | NVIDIA ドライバーが、このアドオンに必要なバージョンより古いため、失敗するかもしれません（CUDA {0} 相当、必要なのは {1} 以上）。NVIDIA App からドライバーを更新してください | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | The older runs' folders are deleted | 古い結果のフォルダーを消します | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | The original result folder is unavailable | 元の結果フォルダーを確認できません | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | the outline turns a corner there ({0:.0f} deg): a corner meant to be one, not a line to blend | 外周がそこで角になっています（{0:.0f}°）。ブレンドする線ではなく、残す角です | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 英語変更・検査の外 | （不明） | 不明（検査で通らない） | The painted pins | 塗ったピン | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  | The painted pins (a test feature) |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | the pattern | 型紙 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | the pattern and the 3D seam lines | 型紙と 3D の縫い線 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The pattern saved with the result cannot be read | 結果に保存された型紙を読み取れません | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | the pieces lie over each other at this seam end ({0:.0f} deg), not side by side | 縫い目の端でピースが横並びにならず、重なっています（{0:.0f}°） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | The previous start-shape record could not be read; current-shape diagnosis is unaffected | 前回の開始時の記録を読み取れません。今の形の診断には影響しません | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | The result folder does not match the mesh layout | 結果フォルダーとメッシュの対応が一致しません | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | The result is shared or linked; its ownership was kept unchanged | 共有・リンクされた結果のため、どの衣服の結果かは変更していません | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | The result is taken off and the next simulation dresses from the adjusted shapes (its job folder stays; Ctrl+Z brings it back). Select pieces first to put back only those | 結果を外し、次のシミュレーションは調整した形から着装します（結果のフォルダーは残り、Ctrl+Z で戻せます）。一部だけ戻すときは先にピースを選んでください | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The runtime is being prepared; please wait | 物理エンジンを準備しています。完了までお待ちください | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | The saved ownership references disagree or are invalid | 保存された結果と衣服の対応情報が一致しないか無効です | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | The saved run does not match the garment shown: press Use the Shown Garment (or any run, which does the same) | 保存された結果が表示中の服と合いません。「表示中の服を使う」を押してください（シミュレートのどのボタンでも同じになります） | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The seam's end | 縫い目の終点 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The seam's start | 縫い目の始点 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The seams | 縫い目 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | The side filled blue and labeled B on the pattern turns when the adjusted shape is folded | 型紙で青く塗られ「B」と表示された側が、調整した形を折るときに回ります | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 検査の外 | （不明） | 不明（検査で通らない） | The side filled orange and labeled A on the pattern turns when the adjusted shape is folded | 型紙でオレンジに塗られ「A」と表示された側が、調整した形を折るときに回ります | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The side on which the existing garment display thickness is added | 服の表示用の厚みを付ける方向です | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | The tapes on the body | ボディの上のテープ | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The thickness goes inward from the cloth (no grooves at the seams) | 厚みは布の内側に付きます（縫い目に溝はできません） | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The thickness goes outward | 厚みを外側へ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | the two edges going on are sewn to each other ({0}): nothing to blend | 続く 2 辺が互いに縫われています（{0}）。ブレンドする所がありません | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The verbs of what is under the cursor | カーソルの下の物にできる操作 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | The whole garment back to its adjusted shape? | 服全体を調整した形に戻しますか？ | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Thigh L | 大腿囲 左 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Thigh R | 大腿囲 右 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | This material is read-only | このマテリアルは読み取り専用です | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | this object | このオブジェクト | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | This only prepares diagnostic text. Nothing is sent. | 診断情報の準備だけを行います。送信はしません。 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | This piece turns over the seam on the adjusted shape | 調整した形でこのピースが縫い目を軸に回ります | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | This result has no full Simulate checkpoint; Simulate rebuilds from the shown shape | この結果にはシミュレートの完全な途中状態がありません。シミュレートは表示中の形から作り直します | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Three Points | 3点で指定 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.6.0 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Tie | ひも | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Tilt (deg) | 倒す角度 (°) | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Tilt the ring forward / back | 輪を前後に傾けます | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | To | 終点 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Tool | ツール | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Top | 上衣 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Turn On | オンにする | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Two Points | 2点で区間 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Under the Cursor | カーソルの下 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Upper arm L | 上腕囲 左 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Upper arm R | 上腕囲 右 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Use Object | オブジェクトを使う | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Valley | 谷折り | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Waist | ウエスト | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Waistband | ウエストベルト | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | What the 3D view shows: garments, body, other objects, garment wireframe, fabric thickness | 3D ビューに見せる物: 衣服・ボディ・その他・衣服のワイヤーフレーム・生地の厚み | （場所不明） | 2026-12-01 | 2026-12-01 | 0.6.0 | 0.6.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | What the garment drapes over besides the body | ボディのほかに服がかかる物 | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | Where | 塗る画面 | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |
| 検査の外 | （不明） | 不明（検査で通らない） | Where Simulate writes while it runs, and the copy kept until its result is beside the saved .blend. Empty: Blender's and the system's temporary folders | シミュレート中の作業ファイルと、保存済みの .blend の隣へ結果をコピーするまでの一時保管場所。空欄なら Blender とシステムの一時フォルダーを使います | （場所不明） | 2026-12-01 | 2026-12-10 | 0.5.0 以前 | 0.7.0 | 2026-12-10 |  | 日本語の総点検（12/10） |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Wrapped round its guide, the ends apart | ガイドに巻くだけで、両端は離れたまま | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Wrist L | 手首囲 左 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Wrist R | 手首囲 右 | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・場所変更・検査の外 | （不明） | 不明（検査で通らない） | X in Select Box, Move, ... deletes | ボックス選択・移動などの X では | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | Yoke | ヨーク | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 引き継ぎ・検査の外 | （不明） | 不明（検査で通らない） | {0}: its placed object has no layout: Place it again | {0}: 置いたオブジェクトに型紙の対応がありません。置き直してください | （場所不明） | 2026-12-01 | 2026-12-01 | 0.5.0 以前 | 0.5.0 以前 |  |  |  |
| 新規・検査の外 | （不明） | 不明（検査で通らない） | {0}: press {1} to finish | {0}中 ―「{1}」で終えます | （場所不明） | 2026-12-15 | 2026-12-15 | 0.7.0 | 0.7.0 |  |  |  |

## 部品の一覧（自動で作る・読むだけ）

名前を持つ部品（パネル・メニュー・ツール・ボタン）ごとに、名前とツールチップと出る場所を並べた見方。訳と確認日の正本は上の表で、ここは手で書かない。「出る場所」はパネルの置き場（タブ ＞ 親パネル）、ボタン・メニューは見本の状態で描いたときにそれを描いたパネル・メニュー。押せない理由はクラスの中の （ボタン・ツールだけ）: グレーで押せないときツールチップの下に足される理由（`poll_message_set`）。「poll なし」はいつも押せる、「poll あり・理由なし」はグレーになっても理由が出ない、「理由 N: …」は出す理由の英語（N 通り、上の表に種類「押せない理由」の行）、「［状態で決まる: …］」はその関数が作る文。描画側の `enabled = False` で灰色にするボタンは数えていない（表の外）。印と確認日は、名前とツールチップの行（上の表）から引いたもの（確認日は古いほう、どちらかが未確認なら空）。

部品 264・見本の描画では出ないボタン／メニュー 153・押せない時があるボタン 156（理由を出す 74・出さない 82）

| 種類 | クラス | 名前（英 → 日） | ツールチップ（英 → 日） | 押せない理由 | 出る場所 | 機能 | 印 | 確認日 |
|---|---|---|---|---|---|---|---|---|
| パネル | AC9_PT_EditParameters | Options → オプション |  |  | VIEW_3D | draft_tool.py | 引き継ぎ |  |
| パネル | AC9_PT_SimMeasure | Measure → 採寸 |  |  | VIEW_3D・AC9 Cloth Sim ＞ Body | measure_tool.py | 引き継ぎ |  |
| パネル | AC9_PT_SimMeasureGarment | Size Check → 寸法の確認 |  |  | VIEW_3D・AC9 Cloth Sim ＞ Measure | measure_tool.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolPinLive | AC9 Pin → AC9 ピン |  |  | VIEW_3D・Tool | pin_gizmo.py | 新規 |  |
| パネル | AC9_PT_ToolPin | AC9 Pin → AC9 ピン |  |  | VIEW_3D・Tool | pin_list.py | 新規 |  |
| パネル | AC9_PT_ToolButton | AC9 Button → AC9 ボタン |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolEdges | AC9 Edges → AC9 外周の辺 |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolFabric | AC9 Fabric → AC9 生地 |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolGarment | AC9 Garment → AC9 衣服全体 |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolGuide | AC9 Guide → AC9 ガイド |  |  | VIEW_3D・Tool | tool_tab.py |  | 2026-12-11 |
| パネル | AC9_PT_ToolInterlining | AC9 Interlining → AC9 芯地 |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolInternal | AC9 Internal Line → AC9 内部線 |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolMeasure | AC9 Measurement → AC9 採寸 |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolPiece | AC9 Piece → AC9 ピース |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolRun | AC9 Run → AC9 シミュレーション |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolSeam | AC9 Seam → AC9 縫い目 |  |  | VIEW_3D・Tool | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolSeamBlend | Blend → ブレンド |  |  | VIEW_3D・Tool ＞ AC9 Seam | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_ToolSeamWalk | Lengths & Notches → 長さと合印 |  |  | VIEW_3D・Tool ＞ AC9 Seam | tool_tab.py | 引き継ぎ |  |
| パネル | AC9_PT_SimBody | Body → ボディ |  |  | VIEW_3D・AC9 Cloth Sim | ui.py | 引き継ぎ |  |
| パネル | AC9_PT_SimDiagnosis | Diagnose → 診断 |  |  | VIEW_3D・AC9 Cloth Sim | ui.py | 引き継ぎ |  |
| パネル | AC9_PT_SimDraft | Pattern → 型紙 |  |  | VIEW_3D・AC9 Cloth Sim | ui.py | 引き継ぎ |  |
| パネル | AC9_PT_SimLegacyOwner | Garment Ownership → 結果と衣服の対応 |  |  | VIEW_3D・AC9 Cloth Sim | ui.py |  | 2026-12-10 |
| パネル | AC9_PT_SimLists | Lists → リスト |  |  | VIEW_3D・AC9 Cloth Sim | ui.py | 引き継ぎ |  |
| パネル | AC9_PT_SimMain | Setup → セットアップ |  |  | VIEW_3D・AC9 Cloth Sim | ui.py | 引き継ぎ |  |
| パネル | AC9_PT_SimMissing | Deleted Pieces → 削除したピース |  |  | VIEW_3D・AC9 Cloth Sim | ui.py | 引き継ぎ |  |
| パネル | AC9_PT_SimOverlays | Overlays → オーバーレイ |  |  | VIEW_3D | ui.py | 引き継ぎ |  |
| パネル | AC9_PT_SimRoles | Piece Roles → ピースの役割 |  |  | VIEW_3D・AC9 Cloth Sim | ui.py | 引き継ぎ |  |
| パネル | AC9_PT_ViewBlender | Blender |  |  | VIEW_3D | ui.py | 引き継ぎ |  |
| パネル | AC9_PT_View3DShow | Show in 3D → 3D の表示 |  |  | VIEW_3D | view_show.py | 引き継ぎ |  |
| メニュー | AC9_MT_SimButtonContext | Buttons → ボタン |  |  | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_tool.py |  | 2026-12-01 |
| メニュー | AC9_MT_SimContext | AC9 |  |  | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| メニュー | AC9_MT_SimContextState | State → 状態 | The piece states, from the right-click menu of a placed or d… → 配置済み・着装済みのピースの右クリックから選ぶピースの状態です。4 つすべてを出し、今の状態はグレーになります |  | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_AddButtons | Add Buttons → ボタンを追加 | Click where a button goes (Line: an internal line or an edge… → ボタンを付ける所をクリックし、続けて穴を付ける所をクリックします（並べるときは「線」で内部線か辺を選択）。ミラーまたは縫… | poll なし | VIEW_3D・OBJECT | button_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_EditButtons | Edit Buttons → ボタン編集 | Click a button or a hole to pick it (Shift: more; drag on no… → 型紙か着装した服のボタン・穴をクリックして選びます（Shift: 追加、何もない所からドラッグ: 範囲選択）。ドラッグで… | poll なし | VIEW_3D・OBJECT | button_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_EditPattern | Edit Pieces → ピース編集 | Drag the corners, edges and curve handles of the flat patter… → 型紙の角・辺・カーブのハンドルと内部線（端・点・線全体）をドラッグします。ピースの内側からドラッグすると角と線をボックス… | poll なし | VIEW_3D・OBJECT | draft_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_TransformPattern | Whole Pieces → ピース全体 | Pick whole pieces and internal lines (click, Shift adds, dra… → ピース全体と内部線を選び（クリック、Shift で追加、何もない所からドラッグで箱）、まとめて移動・回転・拡大縮小します… | poll なし | VIEW_3D・OBJECT | draft_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_EditSeams | Edit Seams → 縫い目編集 | Click a seam on the flat pattern or a 3D seam line to select… → 平面の型紙の縫い目、または 3D の縫い線をクリックして選択します（もう一度: そこにある次の縫い目）。選んだ縫い目の端… | poll なし | VIEW_3D・OBJECT | seam_edit_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_Ellipse | Ellipse Piece → 楕円のピース | Draw a round piece: drag from corner to corner, or click two… → 楕円のピースを描きます。外接する長方形の角から角へドラッグするか、2 つの角をクリックします。Shift: 円、Alt:… | poll なし | VIEW_3D・OBJECT | shape_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_Iellipse | Internal Ellipse → 内部の楕円 | Draw an ellipse inside a piece (a button's mark): drag from … → ピースの内側に楕円を描きます（ボタンの印など）。外接する長方形の角から角へドラッグするか、2 つの角をクリックします。S… | poll なし | VIEW_3D・OBJECT | shape_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_Irect | Internal Rectangle → 内部の長方形 | Draw a rectangle inside a piece (a pocket's place): drag fro… → ピースの内側に長方形を描きます（ポケットの位置など）。角から角へドラッグするか、2 つの角をクリックします。Shift:… | poll なし | VIEW_3D・OBJECT | shape_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_Rect | Rectangle Piece → 長方形のピース | Draw a rectangular piece: drag from corner to corner, or cli… → 長方形のピースを描きます。角から角へドラッグするか、2 つの角をクリックします。Shift: 正方形、Alt: 中心から… | poll なし | VIEW_3D・OBJECT | shape_tool.py | 引き継ぎ |  |
| ツール | AC9_WT_AddSeam | Add Seam → 縫い目を追加 | Add a seam: click the start and end of a stretch of outline … → 縫い目を追加します。一方のピースの外周の区間の始点と終点をクリックし、次にもう一方のピースでクリックします | poll なし | VIEW_3D・OBJECT | toolbar.py | 引き継ぎ |  |
| ツール | AC9_WT_AddSeamMN | Add Seam (M:N) → 縫い目を追加 (M:N) | Add an M:N seam (one side made of several stretches, on one … → M:N の縫い目を追加します（片側が複数の区間、1 つ以上のピース上）。側 A で各区間の始点と終点をクリックして En… | poll なし | VIEW_3D・OBJECT | toolbar.py | 引き継ぎ |  |
| ツール | AC9_WT_DrawLine | Internal Line → 内部線 | Draw an internal line inside a piece: click its points, Ente… → ピースの内側に内部線を引きます。点をクリックし、Enter で完了 | poll なし | VIEW_3D・OBJECT | toolbar.py | 引き継ぎ |  |
| ツール | AC9_WT_DrawPiece | Draw Piece → ピースを描く | Draw a new pattern piece: click its corners, click the first… → 新しい型紙のピースを描きます。角をクリックし、最初の角をクリックするか Enter で閉じます。数値を入力すると辺の長さ… | poll なし | VIEW_3D・OBJECT | toolbar.py | 引き継ぎ |  |
| ツール | AC9_WT_Measure | Tape Around → 一周テープ | Tape round the body: choose three points, or one point with … → 一周テープ: 上部のツール設定で3点指定、または1点と向きの指定を選びます | poll なし | VIEW_3D・OBJECT | toolbar.py | 引き継ぎ |  |
| ツール | AC9_WT_MoveLevel | Edit Measure → 採寸編集 | Edit a measurement on the body: drag a measured line up or d… → ボディの採寸を直します。測った線を上下にドラッグするか、置いたテープを別の場所へ動かします（輪はカーソルに合わせてスライ… | poll なし | VIEW_3D・OBJECT | toolbar.py |  | 2026-12-01 |
| ツール | AC9_WT_Place | 3D Placement → 3D 配置 | Click a piece to select it (Shift: more; on nothing: deselec… → ピースをクリックして選びます（Shift: 追加、何も無い所: 選択解除）。ガイド・面・着装した服・床（アバターが表示さ… | poll なし | VIEW_3D・OBJECT | toolbar.py | 引き継ぎ |  |
| ツール | AC9_WT_TapeAlong | Tape Along → なぞるテープ | A tape along the body's surface: click points along the way,… → ボディの表面をなぞるテープ。通る点をクリックし、Enter で確定、Esc または右クリックでキャンセルします（直線の長… | poll なし | VIEW_3D・OBJECT | toolbar.py | 引き継ぎ |  |
| ツール | AC9_WT_TapeStraight | Tape Straight → 直線テープ | A tape pulled taut between two points of the body: it lies o… → ボディの 2 点の間をぴんと張るテープ。巻き尺を張ったように、出っ張りの上に乗りくぼみをまたぎます（バストポイントからバ… | poll なし | VIEW_3D・OBJECT | toolbar.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimBlend | Blend → ブレンド | Make the outline run on smoothly across the active seam's en… → アクティブな縫い目の端で外周がなめらかにつながるようにします。縫い目に沿って合わせたとき、その先へ続く2つの辺が、最初の… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | blend_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeparateVertex | Separate Vertex and Move → 頂点を分離して移動 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | boundary_picker.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonContext | Button Menu → ボタンのメニュー | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonDeleteKey | Delete → 削除 | Delete the button under the cursor (and its hole), only the … → カーソルの下のボタンと穴、穴だけ（ボタンは飾りとして残す）、または選んだボタンを削除します | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonEditPress | Edit Buttons → ボタン編集 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonPlace | Add Buttons → ボタンを追加 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonAdd | Add Buttons → ボタンを追加 | Click the dressed garment or a piece of the flat pattern: a … → 着装した服か平らな型紙のピースをクリックすると、そこにボタンを付けます。穴は合わせる相手のピース（ピースの「合わせる相手… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonAutoHole | Hole from Closes Onto → 穴を自動に戻す | The active button's hole from its piece's Closes onto again … → アクティブなボタンの穴を、ピースの「合わせる相手」から決め直します（クリックで置いた穴や「穴なし」を自動に戻します） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_ui.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimButtonFasten | Fasten → 留める | Fasten or unfasten the button (or the picked ones): Simulate… → ボタン（または選んだボタン）を留める・外す。シミュレートすると、その位置で服が閉じます（外したときは開きます） | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ No buttons yet: Pattern > Fasteners (Add Button, L… → ボタンはまだありません: Pattern › 留め具（ボタンを足す・並べる・BOM から） | Buttons | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonFromStitches | From BOM → BOM から | The buttons a BOM wrote as short seams (each button sewn to … → BOM が短い縫い目として書いたボタン（2 枚のピースの内部線どうしで、ボタンと穴を縫ったもの）を読み、それぞれにボタン… | 理由 1: No buttons in the BOM (short seams between interna… → BOMにボタンがありません（2枚のピースの内部線どうしの短い縫い目）。並べる か ボタンを足す を使… | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonLineUp | Line Up Buttons → ボタンを並べる | Line up buttons on the active piece: along its closure line … → アクティブなピースにボタンを並べます。合わせ線（合わせる相手と縫われている所）に沿って、無ければ辺から内側へ入った所に沿… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonMove | Move Button → ボタンを動かす | Move the active button, or put its hole where you click (the… → アクティブなボタンを動かすか、クリックした所に穴を置きます（服か型紙。別のピース、またはカフスなら同じピースの 20 m… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonNoHole | No Hole → 穴なし | The active button without a hole: sewn on for show, holding … → アクティブなボタンを穴なしにします。飾りとして付き、何も留めません（「合わせる相手」を変えてもそのまま） | 理由 3: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Select a button first → 先にボタンを選んでください ／ This button has no hole → このボタンには穴がありません | Buttons | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonRemove | Remove Button → ボタンを消す | Remove the button (and its hole), or the picked ones → ボタン（と穴）、または選んだボタンを消します | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ No buttons yet: Pattern > Fasteners (Add Button, L… → ボタンはまだありません: Pattern › 留め具（ボタンを足す・並べる・BOM から） | Buttons | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonSelect | Select Button → ボタンを選ぶ | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonSetStyle | Set Style → 種類を付ける | Give the current style (above) to the picked buttons → 今の種類（上）を選んだボタンに付けます | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ No buttons yet: Pattern > Fasteners (Add Button, L… → ボタンはまだありません: Pattern › 留め具（ボタンを足す・並べる・BOM から） | Buttons | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimButtonStyleFromObject | Use Object as Style → オブジェクトを種類にする | Your own button: the active mesh object becomes a style (dra… → 自前のボタン: アクティブなメッシュオブジェクトを種類にします（そのまま描きます。原点は裏の中央、+Z が布の外向き、単… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimClosesOntoClear | Clear Closes Onto → 相手を外す | The selected piece closes onto nothing (its buttons' holes f… → 選んだピースの合わせる相手を無しにします（相手から決めた穴は消え、クリックで置いた穴は残ります） | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimClosesOntoPick | Closes Onto → 合わせる相手 | Closes onto: click the piece the selected piece buttons onto… → 合わせる相手: 選んだピースをボタンで留める先のピースをクリックします（服か型紙）。ボタンの穴はそのピースに付きます。胴… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | button_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimAddDart | Add Dart → ダーツを追加 | Put a dart on the outline under the cursor: its mouth along … → カーソル下の外周にダーツを付けます。口は外周に沿い、先端は真っすぐ内側に向き、両脚どうしを縫い合わせます（ペアにはミラー… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | dart_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimCloseDart | True Mouth → ダーツ口を整える | True the active dart's mouth: shape the outline across it so… → アクティブなダーツの口を整えます。縫い合わせたときに線がなめらかにつながるよう、口をまたぐ外周を整えます（ダーツ山の形も… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | dart_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFoldDart | Fold → 折り | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | dart_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimMoveDart | Move Dart → ダーツを移動 | Move the active dart (pick it in the Seams list) to the poin… → アクティブなダーツ（縫い目のリストで選択）を、クリックしたピースの外周上の位置へ移動します。回転: 間の外周が先端を中心… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | dart_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_RuntimeCancel | Cancel Repair → 復旧を中止 | Cancel runtime preparation before it replaces any live files → 使用中のファイルを変更せず、物理エンジンの準備を中止します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | distribution.py | 引き継ぎ |  |
| ボタン | AC9_OT_RuntimeInstall | Install Runtime → 物理エンジンを入れる | Install the simulation runtime using Blender's extension ins… → Blender標準のインストーラで物理エンジンを導入します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | distribution.py | 引き継ぎ |  |
| ボタン | AC9_OT_RuntimeRepair | Repair Runtime → 物理エンジンを復旧 | Restore missing runtime files from the installed wheels with… → 導入済みのファイルから、通信せずに物理エンジンの欠けたファイルを復旧します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | distribution.py | 引き継ぎ |  |
| ボタン | AC9_OT_EditParameterAction | Apply / Cancel → 確定 / キャンセル | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimCloneShape | Clone as Pattern → 型紙として複製 | Copy the closed internal shape as a pattern piece; move the … → 閉じた内部図形を型紙として複製します。マウスを型紙ビューへ移し、クリックして配置します。Esc・右クリックでキャンセルし… ［状態で変わる］ | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimContextDo | AC9 Context Menu Item → AC9 コンテキストメニューの項目 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimContextMenu | AC9 Context Menu → AC9 コンテキストメニュー | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimCornerSmooth | Smooth Corner → 角をなめらかに | ［内部用：ツールチップは出ない］ | ［内部用］ | AC9 Edges | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimCutOut | Convert to Hole → 穴に変換 | Cut the closed internal shape out of the piece as a hole (no… → 閉じた内部の図形をピースから穴としてくり抜きます（中に布は無くなります）。もう一度押すと穴を戻します。ペアと中心線の向こ… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimDeleteInternal | Delete Internal Line → 内部線を削除 | Delete the picked internal lines, with the seams sewn along … → 選択した内部線を、それに沿って縫った縫い目と折りとともに削除します（複数可） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimDeleteInternalLine | Delete Whole Line → 線ごと削除 | Delete this internal line whole, with the seams sewn along i… → この内部線を線ごと削除します（沿って縫った縫い目と折りも消えます） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 新規・場所変更 |  |
| ボタン | AC9_OT_SimDeletePiece | Delete Piece → ピースを削除 | Delete the selected pattern pieces, with their seams, placem… → 選択した型紙ピースを、縫い目・配置・折り線とともに削除します | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Piece | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimDeleteSelected | Delete → 削除 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimDrawLine | Internal Line → 内部線 | Draw an internal line on a pattern piece (a dart leg, a pock… → 型紙ピースに内部線（ダーツの脚、ポケット位置、折り線など）を描きます。ピース上で点をクリックし、Enter で終了します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimDrawPiece | Draw Piece → ピースを描く | Draw a new pattern piece: click its corners, then click the … → 新しい型紙ピースを描きます。角をクリックし、最初の角をクリック（または Enter）して閉じます | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimDuplicatePieces | Duplicate → 複製 | Copy selected pieces and their shared seams; click in the pa… → 選んだピースと、その間の縫い目を複製し、型紙ビューでクリックして配置します。Esc・右クリックでキャンセルします。コピー… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Piece | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimEditPatternTool | Edit Pieces → ピース編集 | Make Edit Pieces the active tool: drag corners, edges and cu… → ピース編集をアクティブなツールにします。平面の型紙の角・辺・カーブのハンドルをドラッグできます | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimExportDXF | Export DXF → DXF を書き出す | Write the pattern as DXF-AAMA for a 2D pattern CAD (outline,… → 2D型紙CAD向けに、型紙をDXF-AAMAとして書き出します（外周・角・内部線・ピース名。各ピースと角に AC9 の … | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | Setup | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimExtendOutline | Extend Outline → 外周を延長 | Add fabric along selected outline edges and retain their ori… → 選択した外周辺を延長し、元の辺を内部線として残します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimIPointSmooth | Smooth Corner → 角をなめらかに | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimImportDXF | Import DXF → DXF を読み込む | Read a DXF-AAMA pattern from a 2D pattern CAD as a new garme… → 2D型紙CADのDXF-AAMAの型紙を新しい服として読み込みます（外周・角・内部線・合印・ピース名）。DXFには縫い目… | poll なし | Setup | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimImportSVG | Import SVG → SVG を読み込む | Read an SVG pattern from a drawing app or a pattern generato… → 描画アプリや型紙ジェネレーターの SVG の型紙を新しい服として読み込みます（外周・角・内部線・合印・ピース名）。ほかの… | poll なし | Setup | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimJoinInternal | Join Lines → 線を結合 | Join the picked internal lines of one piece that meet end to… → 同じピースで端と端がつながった内部線を 1 本に結合します。アクティブな線（最後に選んだ線）の名前・向き・設定が残ります | 理由 1: In Whole Pieces, Shift+click two or more internal … → 「ピース全体」で、同じピースの内部線を 2 本以上 Shift+クリックで選んでください | AC9 Internal Line | draft_tool.py | 新規 |  |
| ボタン | AC9_OT_SimMatchLength | Match Length → 長さを合わせる | Make one side of the active seam as long as the other plus t… → アクティブな縫い目の片側を、もう片側の長さにいせ分を足した長さにします。端が角なら辺に沿って動き、辺の途中なら端がスライ… | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Select a seam first → 先に縫い目を選んでください | AC9 Seam | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimMirrorCopy | Mirror Copy → ミラーコピー | Make linked mirrored copies with their seams; click in the p… → 縫い目とともに連動するミラーコピーを作り、型紙ビューでクリックして配置します。Esc・右クリックでキャンセルします。配置… | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Select pattern pieces first → 先に型紙のピースを選んでください | AC9 Piece | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimNewPattern | New Garment → 衣服を新規作成 | Start a new garment with no pieces (draw them with Draw Piec… → ピースのない新しい服を始めます（ピースを描くで描きます） | poll なし | Setup | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimParallelLine | Parallel Line → 平行な線 | Add internal lines parallel to the outline edge or the inter… → カーソルの下の外周の辺か内部線（または選んだ辺。隣り合う辺は 1 本の線になります）に平行な内部線を足します。先に小窓で… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Internal Line | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPatternDrag | Move Pattern → 型紙を移動 | Drag a corner, an edge or a curve handle of a flat pattern p… → 平面の型紙ピースの角・辺・カーブのハンドルをドラッグします（X / Y: 軸、Shift: 0/45/90°、長さを入力… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPatternEdit | Edit Pieces → ピース編集 | Edit the pattern under the cursor → カーソルの下の型紙を編集します ［状態で変わる］ | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Open the pattern view first → 先に型紙のビューを開いてください | AC9 Edges / AC9 Internal Line | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPatternHover | Pattern Hover → 型紙のホバー | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPatternPairLink | Pattern Shape → 型紙の形 | Toggle pattern editing together; relinking keeps the selecte… → 型紙の形の連動を切り替えます。再連動では選択側の型紙を残し、相手の外形をミラー形状にそろえます | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py |  | 2026-12-02 |
| ボタン | AC9_OT_SimPatternRotate | Rotate Piece → ピースを回転 | Rotate the whole pattern piece about its center (type degree… → 型紙ピース全体を中心まわりに回転します（角度を入力、Shift: 15°刻み）。3Dの向きにも反映します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPatternScale | Scale Piece → ピースを拡大・縮小 | Scale the pattern piece under the cursor about its center (m… → カーソル下の型紙ピースを中心から拡大・縮小します（マウスを動かすか倍率を入力、X / Y: 片方向）。縫い目は辺に残り、… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPatternTransform | Transform Picked → 選んだ物を変形 | Move (G), rotate (R) or scale (S) what is picked about its m… → 選んだものを中心を基準に移動（G）・回転（R）・拡大縮小（S）: 「ピース全体」ではピース全体と内部線、「ピース編集」で… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPickPieceUnder | Select Piece → ピースを選ぶ | Double-click: select the whole piece under the cursor, whate… → ダブルクリック: カーソルの下のピースを、上に乗っている物（内部線・合印・縫い目）ごと選びます。Shift: 選択に足す… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPickSeam | Pick Seam → 縫い目を選ぶ | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimRestorePair | Symmetrize Pair → ペアを対称にする | Keep the chosen pattern and restore its pair as a mirror ima… → 残す型紙を基準に相手を対称形へ戻します。相手のピースID・内部線・設定を保持します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimRestorePieces | Restore Pieces → ピースを復元 | Restore the flat display from the pattern data. Keep duplica… → 型紙データから平面の表示を復元します。重複したオブジェクトは非表示の復旧用コレクションへ移します。Undo で復元前に戻… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSelectAllPieces | Select All Pieces → ピースをすべて選択 | Select all the flat pattern's pieces, or none (the other obj… → 平面の型紙のピースをすべて選ぶ、またはすべて外します（ほかのオブジェクトはそのまま） | poll なし | AC9 | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSetGap | Numeric Input → 数値入力 | Move the picked edges, corners and internal lines by a numbe… → 選んだ辺・角・内部線を数値で動かします。今の場所から X・Y にどれだけ動かすか、または 1 つだけ選んだときは間隔の矢… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Edges / AC9 Internal Line / AC9 Piece | draft_tool.py | 引き継ぎ・場所変更 |  |
| ボタン | AC9_OT_SimSymmetricEdit | Symmetric Edit → 対称編集 | Edit the selected piece symmetrically about its center line:… → 選択したピースを中心線に対して左右対称に編集します。片側で動かした角・辺・カーブのハンドルは、反対側でミラー像として動き… | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Select a piece first → 先にピースを選んでください | AC9 Piece | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSymmetrize | Symmetrize → 対称にそろえる | Make the selected piece symmetric about its center line: the… → 選んだピースを中心線で対称にします。選んだ半分を残し、もう半分をそのミラー像で作り直します。対称編集はオンになります | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Select a piece first → 先にピースを選んでください | AC9 Piece | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSync3D | Update 3D → 3D を更新 | Give the dressed garment and the adjusted shapes the pattern… → 「編集を 3D に写す」をオフにして直した型紙を、着装した服と調整した形に写します（シミュレーションはしません） | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ No pattern edits waiting for 3D → 3D に反映を待つ型紙の編集はありません | AC9 Run | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimUpdate3D | Phase Sim → フェーズシム | Simulate in phases from the garment as it hangs now (pattern… → 今の服の形からシミュレートします（型紙の編集は直すたびに反映されます）。服全体が編集後の型紙に落ち着き、フリーズしたピー… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | draft_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_OpenLatencyLogs | Open Timing Logs → 計測ログを開く | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | dress.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimCleanUp | Delete Old Runs → 古い結果を削除 | Delete the folders of the older Simulate runs of this file's… → このファイルの服の、古いシミュレートの結果フォルダーを消します（.blend の隣と一時フォルダー）。服ごとに最新の 1… | 理由 1: A simulation is running → シミュレーション中です | AC9 Run | dress.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimCollider | Collision → コリジョン | Use the selected objects (a garment already simulated, an ac… → 選んだオブジェクト（シミュレート済みの服、付属品）を、次のシミュレーションで動かないコリジョンとして使います。または使用… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | dress.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimDeleteCache | Delete Frames → フレームを削除 | Delete the frames of the last Simulate run and their files: … → 前回のシミュレートのフレームとそのファイルを消します。服は表示中の形のままで、シミュレートはそこから続けられます。フレー… | 理由 1: No frames: Simulate with {0} on → フレームがありません: 「{0}」をオンにしてシミュレートしてください | AC9 Run | dress.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimDress | Phase Sim → フェーズシム | Sew and simulate: mesh the pattern, lay the placed pieces ro… → 縫ってシミュレートします。型紙をメッシュ化し、配置済みのピースをアバターのまわりに置いて、Newton ソルバーを実行し… ［状態で変わる］ | 理由 4: Simulation becomes available when preparation fini… → 準備が終わるとシミュレーションできます。 ／ No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ No placed shape yet (Place it) → 配置した形がまだありません（「配置」で置いてください） ／ Pieces on the body's guides need the body and its … → ボディのガイドに置いたピースには、ボディとそのガイドが要ります（ボディ） | AC9 Run | dress.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimEditFrame | Fix This Frame → このフレームを直す | Make the frame on screen the garment's shape and go into Scu… → 画面に出ているフレームを服の形にして、スカルプトモード（または編集モード）に入り、Blender のモデリング機能で直せ… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | dress.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimLog | AC9 Simulation Log → AC9 シミュレーションのログ | Show the simulation log of the last Simulate run: the mesh o… → 前回のシミュレートのログを表示します。各段のメッシュ、別のメッシュから写した形、段と結果を確認できます（テキスト AC9… | poll なし | AC9 Run | dress.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimMirrorResult | Mirror 3D to Pair → 形をペアへミラー | Give the selected pieces' dressed shape to the other side of… → 選んだピースの着装した形を、左右ペアの反対側へミラーで渡します（シミュレート中につかんで整えた片側を、もう片側へ）。縫い… | 理由 3: Select a simulated piece of a left / right pair → シミュレーション済みの左右ペアのピースを選んでください ／ Select a piece of a left / right pair (both of a p… → 左右ペアのピースを選んでください（両方を選ぶときは、写す元の側を最後にクリック） ／ not simulated yet (or hidden / Off): a placed pair… → まだシミュレーションしていません（または隠す・Off）。調整した形のペアは自動でミラーになっていて、… | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | dress.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimReset | Back to Adjusted Shape → 調整した形に戻す | After a simulation: return to the adjusted shapes as they we… → シミュレーション後: シミュレーションを始めたときの調整した形に戻します（縫い目へ寄せた形・縁に載せた形・ビューで動かし… | 理由 3: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Not while a simulation runs → シミュレーション中はできません ／ Nothing to go back from: no simulated garment or p… → 戻す元がありません: シミュレートした服も置いたピースもありません | AC9 Garment | dress.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimExportRetopo | To AC9 Cloth Retopo → AC9 Cloth Retopo へ渡す | Make an AC9 Cloth Retopo Guide from the dressed garment (sea… → 着装した服から AC9 Cloth Retopo のガイドを作ります（縫い目は正確に閉じ、平面のシェイプキーを追加。Cl… | 理由 1: Simulate the garment first → 先に服をシミュレートしてください | Setup | export_retopo.py | 引き継ぎ |  |
| ボタン | AC9_OT_CheckShapes | Check Start Shapes → 開始の形を点検 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | garment_view.py | 引き継ぎ |  |
| ボタン | AC9_OT_RecheckGarmentOwner | Recheck Garment Ownership → 着装した服と型紙を照合 | Compare unowned garment results with their saved patterns ag… → どの型紙のものか分からない着装の結果を、保存時の型紙と照合し、1 つに確かめられたものだけ結び付けます | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | garment_view.py |  | 2026-12-10 |
| ボタン | AC9_OT_UseShownGarment | Use the Shown Garment → 表示中の服を使う | Make the garment as shown the start of the next run: its sav… → 表示中の服を次のシミュレーションの始まりにします。保存された結果のフォルダーが別の形を指しています（シミュレーション中に… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | garment_view.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimAddGuideBones | Add from Bones → ボーンから追加 | Add a guide along the bones selected on the Body's armature … → ボディのアーマチュアで選んだボーンに沿ってガイドを追加します（片側だけ選びます。反対側は名前か位置で見つけます）。つなが… | 理由 1: Select the bones of one side in Pose Mode first → 先にポーズモードで片側のボーンを選んでください ［状態で決まる: MSG.render］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | guide_add.py |  | 2026-12-09 |
| ボタン | AC9_OT_SimAddGuideCursor | New Guide → ガイドを作成 | Make a new guide: an upright cylinder standing on the 3D cur… → 新しいガイドを作ります。3D カーソルの上に立つ縦向きの円柱で、「ガイドを編集」で移動・拡大縮小できます。ボディには属さ… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | guide_add.py |  | 2026-12-11 |
| ボタン | AC9_OT_SimAddGuidePoints | Add from 2 Points → 2 点で追加 | Add a guide between two points clicked on the Body (a should… → ボディの上でクリックした 2 点（肩と手首など）の間にガイドを追加します。その間のボディの真ん中を通り、太さは周りのボデ… | 理由 1: Set the Body first → 先にボディを設定してください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | guide_add.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimRemoveGuide | Remove Guide → ガイドを削除 | Remove a guide and its left / right partner, the six found o… → ガイドを左右のペアごと削除します。ボディで見つけた 6 本も削除できます（自動のガイドを作り直すと戻ります）。周りにピー… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | guide_add.py | 場所変更 |  |
| ボタン | AC9_OT_SimEditGuides | Edit Guides → ガイドを編集 | Edit the placement guides by hand: click a cylinder to pick … → 配置ガイドを手で直します。円柱をクリックすると選ばれ（オレンジ）、ギズモで移動・回転できます。太さと長さは Tool タ… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | Body | guide_edit.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimGuideDuplicate | Duplicate Guide → ガイドを複製 | Add a copy of the picked guide (a left / right pair: of both… → 選んだガイドの写しを前に足します（左右のペアはペアごと）。そこから動かして使います | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | guide_edit.py |  | 2026-12-11 |
| ボタン | AC9_OT_SimGuideMakePair | Make a Pair → ペアを作る | Add the picked guide's mirror image on the other side of the… → 選んだガイドのミラー像をボディの反対側に足し、ペアにします（名前に _L・_R が付きます）。左右の連動がオンなら一緒に… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | guide_edit.py |  | 2026-12-11 |
| ボタン | AC9_OT_SimGuideRemovePicked | Remove Guide → ガイドを削除 | Remove the picked guide and its left / right partner (the si… → 選んだガイドを左右のペアごと削除します（ボディで見つけた 6 本も。自動のガイドを作り直すと戻ります）。周りにピースが配… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | guide_edit.py | 場所変更 |  |
| ボタン | AC9_OT_SimGuideSetShape | Guide Shape → ガイドの形 | Make the picked guide (and its partner) a cylinder, which pi… → 選んだガイド（とペア）を円柱か箱にします。円柱にはピースを巻き付けます。箱は各面が床で、ピースを平らに置きます（表は外向… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | guide_edit.py |  | 2026-12-11 |
| ボタン | AC9_OT_LivePlayKey | Simulate (Start / Stop) → シミュレート（開始・停止） | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | live_key.py | 引き継ぎ |  |
| ボタン | AC9_OT_OpenAINotes | Open AI Notes Folder → AI 向けの説明のフォルダを開く | Open the folder of notes for AI assistants. Give a local AI … → AI 向けの説明のフォルダを開きます。手元の AI にはフォルダのパスを渡し、ブラウザの AI チャットには READM… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | manual_links.py | 新規 |  |
| ボタン | AC9_OT_OpenDocs | AC9 Cloth Sim Docs → AC9 Cloth Sim のドキュメント | Open the docs in the web browser (on a panel's header, the p… → ドキュメントをブラウザで開きます（パネルの見出しのボタンは、そのパネルのページを開きます） | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | manual_links.py | 英語変更 |  |
| ボタン | AC9_OT_MeasureDelete | Delete Measurement → 採寸を削除 | Delete the picked tape or pattern length; a measured line go… → 選んだテープまたは型紙の長さを削除します。採寸の線は、「ボディを採寸」で置かれる位置に戻ります | 理由 1: Select a measurement first → 先に採寸を選んでください | AC9 Measurement | measure_edit.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureMirror | Mirror → ミラー | Copy the picked tape to the mirror position on the other sid… → 選択したテープを、ボディの反対側のミラー位置にコピーします（コピーは独立したテープになります） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_edit.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureSelect | Select Measurement → 採寸を選ぶ | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_edit.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureTiltRing | Tilt Ring → 輪を傾ける | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_edit.py | 引き継ぎ |  |
| ボタン | AC9_OT_TapePlane | Ring Direction → 輪の向き | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_edit.py | 引き継ぎ |  |
| ボタン | AC9_OT_TapeTilt | Tilt Ring → 輪を傾ける | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_edit.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureBody | Measure Body → ボディを採寸 | Measure the body: heights, girths (a tape measure round the … → ボディを採寸します。高さ、周径（バスト・ウエスト・ヒップ・首・腕・脚の一周）、背丈を測ります。周径はボディの周囲に描かれ… | 理由 2: Choose the body first (Body) → 先に「ボディ」欄でボディを選んでください ／ The body is not a mesh → ボディがメッシュではありません | Measure | measure_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureGarment | Measure Garment → 衣服を採寸 | Measure the dressed garment round the body's measured lines … → 着装した服を、ボディの測定線に沿って測ります（今の画面の状態）。そこでの周径と、ゆとり（ボディよりどれだけ長いか）を出し… | 理由 3: Simulate the garment first → 先に服をシミュレートしてください ／ Choose the body first (Body) → 先に「ボディ」欄でボディを選んでください ／ Measure the body first (Measure Body) → 先に「ボディを採寸」を押してください | Measure | measure_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureHighlight | Highlight → ハイライト | Show where this is measured on the body → ボディのどこで測るかを示します ［状態で変わる］ | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureMoveLevel | Edit Measure → 採寸編集 | Edit a measurement on the body: drag a measured line up or d… → ボディの採寸を直します。測定した線や、別の場所に置いたテープをボディの上下にドラッグします（輪はカーソルに沿ってスライド… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_tool.py |  | 2026-12-01 |
| ボタン | AC9_OT_MeasurePattern | Measure Pattern → 型紙を測る | Measure on the flat pattern: click two points on piece outli… → 平面の型紙上で測ります。ピースの外周上の2点をクリックします。型紙の長さの行として残ります（直線距離と、両方が同じピース… | 理由 3: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Open the pattern view first → 先に型紙のビューを開いてください ／ Use it in the 3D view → 3D ビューで使ってください | Size Check | measure_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasurePatternRemove | Remove Length → 長さを消す | Remove this pattern length → この型紙の長さを消します | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureResetLevels | Reset Positions → 採寸位置をリセット | Put every level back where Measure Body finds it → すべての採寸位置を、「ボディを採寸」で見つけた位置に戻します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureSetTarget | Target → 目標 | The finished size this measurement should have (from the siz… → この採寸の仕上がり寸法（サイズ表の値）。0 で解除します ［状態で変わる］ | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Measurement / Size Check | measure_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_MeasureTape | Tape → テープ | Tape round the body: choose three points, or one point with … → 一周テープ: 上部のツール設定で3点指定、または1点と向きの指定を選びます ［状態で変わる］ | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_tool.py |  | 2026-12-10 |
| ボタン | AC9_OT_MeasureTapeRemove | Remove Tape → テープを消す | Remove this tape → このテープを消します | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | measure_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFromMesh | From Mesh → メッシュから | Make the pattern from the mesh in the Mesh field (empty: the… → 「メッシュ」欄のメッシュ（空ならアクティブなメッシュ）から型紙を作ります。UVアイランドがそれぞれピースになり、2つのア… | 理由 1: Pick a mesh of your own: this one is a piece or th… → 自分のメッシュを選んでください: これは AC9 Cloth Sim のピースか服です | Setup | mesh_import.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimColliderSelect | Select Collision Object → コリジョンのオブジェクトを選ぶ | Select this collision object in the viewport (Shift: add it … → このコリジョンのオブジェクトをビューポートで選ぶ（Shift: 選択に足す） | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimEnableAllPieces | All Pieces → 全ピース | Switch every pattern piece on → 型紙のピースを全部オンにします | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFabricAdd | Add Fabric → 生地を追加 | Add a preset fabric to this garment's list (its numbers are … → プリセットの生地をこの服のリストに追加します（値はコピーされ、あとでプリセットを変えても影響しません） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFabricDefault | Default Fabric → デフォルトの生地 | Make this fabric the garment's default: every piece without … → この生地を服のデフォルトにします。専用の生地がないピースは、次のシミュレーションでこの生地になります | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Fabric | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFabricEdit | Edit Fabric → 生地を編集 | Change this fabric's numbers (every piece on it takes them a… → この生地の数値を変えます（使っているピースすべてに、次のシミュレーションで反映します）。プリセットを編集するとプリセット… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Fabric | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFabricNew | New Fabric → 新しい生地 | A new fabric with the default fabric's numbers (pick a prese… → デフォルトの生地の値で新しい生地を作ります（プリセットを選ぶか、プロパティ > ツールで編集します） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFabricPreset | Fabric Preset → 生地のプリセット | This fabric takes a preset's name and numbers (every piece o… → この生地にプリセットの名前と値を写します（この生地のピースすべてに、次のシミュレーションで反映） | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Fabric | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFabricRemove | Remove Fabric → 生地を消す | Take this fabric off the garment's list; its pieces go to th… → この生地を服のリストから外します。そのピースはデフォルトの生地になります。デフォルトの生地は外せません（先に別の生地をデ… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Fabric | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFabricSelect | Select Pieces on Fabric → この生地のピースを選ぶ | Select the pieces on this fabric in the viewport and show th… → この生地のピースをビューポートで選択し、生地をプロパティ > ツールに表示します（Shift: 選択に追加） | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Fabric | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFoldMatchMirror | Match Mirror A/B → ミラーの A/B をそろえる | Name the sides of this line's mirror lines as here: A on eac… → ミラーの相手の線の A/B を、この線に合わせて付け直します（相手の A がこの線の A のミラーになります）。折りも同… | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFreeze | Freeze → フリーズ | Freeze the selected pattern pieces (they stay where they are… → 選択した型紙ピースをフリーズします（残りがドレープする間、その場に留まります）。またはフリーズを解除します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimGarmentFromSelection | Garment from Selection → 選択から衣服を作る | Make the selected pattern pieces one garment. Its BOM seams,… → 選択した型紙ピースを 1 着にします。その服と、ピースの元の服の BOM の縫い目を、それぞれの服の中で探し直します。他… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimImportBOM | Import BOM → BOM を新規読み込み | Read a new BOM pattern and discard the current garment's 3D … → 新しいBOMの型紙を読み込み、現在のBOMの服の3Dと配置を破棄します。着装した形を保つ場合は「縫い目を更新」を使います… | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Return to Object Mode first → 先にオブジェクトモードへ戻ってください | Setup | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimInterliningEdit | Edit Interlining → 芯地を編集 | Change this interlining's numbers (every piece with it takes… → この芯地の値を変更します（この芯地のピースすべてに、次のシミュレーションで反映）。編集したプリセットはプリセットではなく… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Interlining | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimInterliningNew | New Interlining → 新しい芯地 | A new interlining for this garment (pick a preset or edit it… → この服に新しい芯地を作ります（プリセットを選ぶか、プロパティ > ツールで編集します）。ピースへは芯地の欄で付けます | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimInterliningPreset | Interlining Preset → 芯地のプリセット | This interlining takes a preset's name and numbers (every pi… → この芯地にプリセットの名前と値を写します（この芯地のピースすべてに、次のシミュレーションで反映） | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Interlining | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimInterliningRemove | Remove Interlining → 芯地を消す | Take this interlining off the garment's list; its pieces hav… → この芯地を服のリストから外します。そのピースは芯地なしになります | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Interlining | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimInterliningSelect | Select Pieces with Interlining → この芯地のピースを選ぶ | Select the pieces with this interlining in the viewport and … → この芯地のピースをビューポートで選択し、プロパティ > ツールに表示します（Shift: 選択に追加） | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Interlining | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimInvertPieceSelection | Invert Selection → 選択を反転 | Select the other pattern pieces of this garment instead (a p… → この服の型紙のピースの選択を反転します（ペアは一組として扱い、片側を選んでいたら両側とも選択から外れます）。状態ボタンで… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Piece | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimLayersToZero | All Layers to 0 → すべてのレイヤーを 0 に | Set every piece's layer back to 0 (once the garment has sett… → すべてのピースのレイヤーを 0 に戻します（服が落ち着いたら。レイヤーが自動で外れることはありません） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPieceElastic | Piece Elastic → ピースのゴム | Make the selected pattern pieces elastic: the cloth's rest l… → 選んだ型紙のピースにゴムを入れます。ピースの長い軸に沿う布の自然長を型紙の長さに対する割合で指定します（ウエスト帯・カフ… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPieceFabric | Piece Fabric → ピースの生地 | The fabric of the selected pattern pieces (a mirrored pair t… → 選んだ型紙のピースの生地（ミラーのペアは一緒に設定）。この服の生地のひとつ、プリセット（服のリストに追加されます）、また… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPieceInterlining | Piece Interlining → ピースの芯地 | The interlining of the selected pattern pieces (a collar, a … → 選んだ型紙のピース（衿、台衿、カフスなど）の芯地。その目付と曲げがピースの生地に加わります。ミラーのペアは一緒に設定され… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPieceMesh | Piece Mesh → ピースの粒子間隔 | Mesh the selected pattern pieces at their own size (finer fo… → 選んだ型紙のピースを個別の粒子間隔でメッシュ化します（小さい部品は細かく、ピースごとに粒子間隔を指定）。0 で服の粒子間… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPieceState | Piece State → ピースの状態 | Set the pieces' state (one of four): the selected pattern pi… → ピースの状態を設定します（4種類のうち1つ）。対象は選択した型紙ピース、1つのピース、または服全体です ［状態で変わる］ | poll なし | AC9 Piece | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPiecesOnOff | Pieces On / Off → ピースのオン / オフ | Switch the selected pattern pieces on or off, leaving the ot… → 選択した型紙ピースをオン／オフします。他はそのままです（オフのピースは縫われません。付属品は後で追加してシミュレートしま… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimProposeRoles | Propose Roles → 役割を提案 | Propose every piece's role (front, placket, collar stand, cu… → 型紙の形と元データのヒントから、全ピースの役割（前身頃、前立て、台衿、カフスなど）を提案します。自分で設定した役割は保た… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimReadDrape | Add FBX → FBX を追加 | Choose the garment's FBX exported with the BOM: it decides w… → BOM と一緒に書き出した服の FBX を選びます。どのピースどうしを縫うか、どのピースが 1 着かを決めます。着装した… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimRefresh | Reload Spec → スペックを読み直す | Re-read the spec text (after editing the JSON by hand) and r… → 仕様データ（JSON）を読み直して（JSON を直接編集したあと）、型紙のオブジェクトを作り直します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimRenameGarment | Rename Garment → 衣服の名前を変える | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamAttach | Attach to Tape → テープに付ける | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimSeamAttachUntil | Hold to Tape → テープに留める | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamEdit | Edit Seam → 縫い目を編集 | ［内部用：ツールチップは出ない］ | ［内部用］ | AC9 Seam | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamPath | Seam Pull → 縫い目の引き方 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamPathPart | Seam Pull Part → 縫い目を引く部位 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamsFromBOM | Update Seams → 縫い目を更新 | Read the BOM's seams again (after changing them in the patte… → BOM の縫い目を読み直します（型紙のソフトで縫い目を直した後など）。着装した形・配置・自分で変えた設定は保ちます。まだ… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSelectGarment | Select Garment → 衣服を選択 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSelectPiece | Select Piece → ピースを選ぶ | Select this piece in the viewport (Shift: add it to the sele… → このピースをビューポートで選択します（Shift: 選択に追加）。設定はプロパティエディターのツールタブに表示されます | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSetFold | Fold Angle → 折り角度 | Fold angle on an internal line: + folds it as a mountain see… → 内部線の折り角度: 布の表から見て + は山折り、- は谷折り、0 で折りを取り除きます | poll なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSetRole | Set Role → 役割を決める | Set the role of the selected pattern pieces (and their mirro… → 選んだ型紙のピース（とそのミラーのペア）の役割を設定します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSetStart | Set Start → 開始の形を決める | How the selected pattern pieces (and their mirrored twins) s… → 選んだピース（とミラーの相手）が、縫う相手に対してどう始まるか。置いたまま: 置いた所から。縁に載せる: 輪に置き、シミ… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSetUnits | Units → 単位 | ［内部用：ツールチップは出ない］ | ［内部用］ | Setup | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSwitchGarment | Switch Garment → 衣服を切り替える | Work on another garment of this file: its pattern pieces are… → このファイルの別の衣服に切り替えます。型紙ピースが、縫い目と配置とともに表示されます | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Return to Object Mode first → 先にオブジェクトモードへ戻ってください | Setup | operators.py | 新規 |  |
| ボタン | AC9_OT_SimUseSelectedPieces | Use Selected Pieces → 選んだピースを使う | Make the selected pattern pieces one garment and switch the … → 選択した型紙ピースを 1 着にし、他のピースをオフにします（選択から衣服を作ってから、選択をオン・残りをオフ。他の服の縫… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | operators.py | 引き継ぎ |  |
| ボタン | AC9_OT_HidePiece | Hide Piece → ピースを隠す | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | piece_hide.py | 引き継ぎ |  |
| ボタン | AC9_OT_HidePieces | Hide → 隠す | Hide the selected pieces in the 3D view only. Still simulate… → 選んだピースを 3D ビューで隠すだけです。シミュレーションには含まれ、衝突も縫い目も効きます ［状態で変わる］ | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Select a piece first → 先にピースを選んでください | AC9 Piece | piece_hide.py | 引き継ぎ |  |
| ボタン | AC9_OT_ShowAllPieces | Show All → すべて表示 | Show every hidden piece of this garment again (Alt+H also sh… → この服の隠したピースをすべて表示（Alt+Hは Blender で隠したオブジェクトも表示） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | piece_hide.py | 引き継ぎ |  |
| ボタン | AC9_OT_pin_clear_paint | Clear Paint → 塗りを消す | Clear this pin's paint; the pin stays, empty, to paint again → このピンの塗りを消します。ピンは空で残り、塗り直せます | 理由 1: Stop the Simulate first → 先にシミュレートを止めてください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | pin_list.py | 新規 |  |
| ボタン | AC9_OT_pin_new | New Pin → 新しいピン | Add an empty pin and choose it (while painting, the brush pa… → 空のピンを足して選びます（塗っている間は、すぐそのピンを塗れます） | 理由 1: Stop the Simulate first → 先にシミュレートを止めてください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | pin_list.py | 新規 |  |
| ボタン | AC9_OT_pin_remove | Remove Pin → このピンを外す | Remove this pin and its paint (Ctrl+Z brings it back) → このピンを塗りごと外します（Ctrl+Z で戻せます） | 理由 1: Stop the Simulate first → 先にシミュレートを止めてください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | pin_list.py | 新規 |  |
| ボタン | AC9_OT_pin_select | Choose Pin → ピンを選ぶ | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | pin_list.py | 新規 |  |
| ボタン | AC9_OT_pin_hold | Hold in Place → その場に留める | Keep the cloth where this pin is. Off: the pin only moves th… → このピンの場所に布を留めておきます。オフにすると、ピンは布を動かすだけになり、離すと布はまた落ちます | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | pin_list.py | 新規 |  |
| ボタン | AC9_OT_pin_toggle | Use Pin → ピンを効かせる | Use this pin in Simulate, or rest it: a resting pin keeps it… → このピンをシミュレートで効かせるか、休ませます。休ませたピンは塗りを残したまま、何も留めません | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | pin_list.py | 新規 |  |
| ボタン | AC9_OT_pin_brush | Pin Brush → ピンの筆 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | pin_paint.py | 新規 |  |
| ボタン | AC9_OT_pin_clear | Remove All Pins → ピンを全部外す | Remove all the painted pins → 塗ったピンを全部外します | 理由 1: Stop the Simulate first → 先にシミュレートを止めてください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | pin_paint.py | 新規・英語変更 |  |
| ボタン | AC9_OT_pin_paint | Paint Pins → ピンを塗る | Paint where the garment is held, on all the pieces. Press ag… → 服を留める所を塗ります。全部のピースに塗れます。もう一度押すと塗り終えます ［状態で変わる］ | 理由 2: Stop the Simulate first → 先にシミュレートを止めてください ／ No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | pin_paint.py | 新規・英語変更 |  |
| ボタン | AC9_OT_SimDiagnosePlaced | Diagnose → 診断 | Check the displayed placed and dressed pieces for body intru… → 表示中の配置したピースと着装したピースについて、ボディの中への入り込み・布の交差・伸び・開始の形の注意を調べます。形は動… | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Finish editing before Diagnose → 編集を確定してから診断してください | Diagnose | place_check.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimLayOnEdge | Band on Edge → 帯を縁に載せる | Choose target pieces, then lay the selected narrow bands on … → 寄せ先を指定し、選んだ細い帯をその縫い付けの縁に載せます（帯の幅方向にも広げます）。Shift+クリックで寄せ先を追加、… | 理由 4: Not while a simulation runs → シミュレーション中はできません ／ Select a piece first (on the pattern) → 先にピースを選んでください（型紙の上で） ／ {0} is part of the dressed garment: Back to Adjust… → {0} は着装した服の一部です。先に「調整した形に戻す」（配置）を押してください ／ The selected piece is not placed: Place it first → 選んだピースは配置されていません: 先に配置してください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | place_lay.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimMoveToSeam | Part to Seam → 縫い目へ寄せる | Choose target pieces, then fit the selected pieces to their … → 寄せ先を指定し、その寄せ先との有効な縫い目へ選んだピースを寄せます。Shift+クリックで寄せ先を追加、A ですべて、E… | 理由 4: Not while a simulation runs → シミュレーション中はできません ／ Select a piece first (on the pattern) → 先にピースを選んでください（型紙の上で） ／ {0} is part of the dressed garment: Back to Adjust… → {0} は着装した服の一部です。先に「調整した形に戻す」（配置）を押してください ／ The selected piece is not placed: Place it first → 選んだピースは配置されていません: 先に配置してください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | place_seam.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSettle | Settle → 整える | Tidy selected placed pieces without physics. Use Diagnose af… → 選んだ配置ピースを物理計算なしで整えます。残った侵入や交差は、その後に診断で確認できます | 理由 3: Not while a simulation runs → シミュレーション中はできません ／ Select a piece first (on the pattern) → 先にピースを選んでください（型紙の上で） ／ Works on adjusted shapes: Place it, or Back to Adj… → 調整した形に使います。配置するか、着装した服の上なら「調整した形に戻す」を押してください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | place_settle.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimCenterAlign | Align to Center → 中心にそろえる | Mirror the selected piece's pair laid flat about the garment… → 平らに置いたペアを、ボディの中心や自分の面（古いファイルのペア）ではなく服の中心でミラーします。中心がまだ無ければ 2 … | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Select a pair laid flat that does not mirror about… → 服の中心でミラーになっていない、平らに置いたペアを選んでください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimCenterSelect | Select Center → 中心を選ぶ | Add the garment's mirror center to the selection: G moves it… → 服のミラーの中心を選択に足します。G で動かすと、平らに置いた各ペアの反対側が逆へ動きます。ピースと一緒に動かすと服ごと… | 理由 1: No mirror center yet (made with the first pair lai… → ミラーの中心はまだありません（平らに置いた最初のペアで作られます） | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimClearPlacement | Back to Flat → 平面に戻す | Lay the selected pieces flat where they are: each keeps its … → 選んだピースを、その場で平らにします。3D での位置と向きはそのままで、ガイド（または着装した服）から中心の下の平面へ広… | 理由 3: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ No placed shape yet (Place it) → 配置した形がまだありません（「配置」で置いてください） ／ Not while a simulation runs → シミュレーション中はできません | AC9 Garment | placement.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimDetectGuides | Rebuild Auto Guides → 自動のガイドを作り直す | Make the six guides found on the Body again (torso, neck, ar… → ボディで見つけた 6 本のガイド（胴・首・腕・脚）を作り直します。6 本を手で直した分は戻ります。追加したガイドはそのま… | 理由 3: Choose the body first (Body) → 先に「ボディ」欄でボディを選んでください ／ The body is not a mesh → ボディがメッシュではありません ／ No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | Body | placement.py |  | 2026-12-11 |
| ボタン | AC9_OT_SimFitWrap | Fit to Pattern → 型紙に合わせる | Set Wrap, Bottom of the selected open placed pieces from the… → 筒にしない配置済みのピースの「下端の巻き」を型紙から決めます。扇形のピース（フレアスカートのピースなど）を、上端が水平に… | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Place the piece first → 先にピースを配置してください | AC9 Piece | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimFlipOver | Flip Over → 裏返す | Turn the selected placed pieces over where they are: one lai… → 選んだ配置済みのピースをその場で裏返します。平らに置いたピースは裏が上に（ガイドの面の上なら面の反対側へ）、ガイドに巻き… | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Place the piece first → 先にピースを配置してください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py |  | 2026-12-11 |
| ボタン | AC9_OT_SimFlipUpDown | Flip Up/Down → 上下を入れ替え | Tilt the selected placed pieces 180 degrees more about the l… → 選んだ配置済みのピースを、ガイドまわりの線を軸にさらに 180° 倒します（上下逆。衿の外周が首の側に来ます。もう一度押… | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Place the piece first → 先にピースを配置してください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimMirrorPose | Mirror Placement → 配置をミラー | Place the active piece's Pair partner (or its twin set apart… → アクティブなピースのペアの相手（または連動を切ったペア）を、ミラー像として一度だけ配置します。アクティブなピースの位置と… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimMoveOutside | Move Outside → 外側へ重ねる | Move the selected pieces 8 mm outward, keeping their shape. … → 選んだピースを形はそのまま 8 mm 外へ動かします。左右ペアはミラー側も一緒に動きます。もう一度押すとさらに外へ動きま… | 理由 3: Set the body first (Body panel) → 先にボディを設定してください（ボディパネル） ／ Not while a simulation runs → シミュレーション中はできません ／ Select a piece first → 先にピースを選んでください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ・訳変更 |  |
| ボタン | AC9_OT_SimPair | Pair → ペア | Pair two selected pieces with independent patterns and linke… → 選んだ 2 枚をペアにします。型紙の形は別々、3D 配置（ビューで動かした位置・向きも含む）は連動します。ペアにもう一度… | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Select two pieces → ピースを 2 枚選んでください | AC9 Piece | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPairPlane | Mirror Plane → ミラー面 | Mirror the selected piece's pair left to right or front to b… → 選んだピースのペアを 3D で左右か前後にミラーします。ミラーコピーのペアは、前後にすると型紙のミラー側のピースが上下逆… | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Select a piece of a pair → ペアのピースを選んでください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPlace | Place → 配置 | Place the selected pieces: press on a guide round the avatar… → 選んだピースを配置します。アバターのまわりのガイドを押し、ドラッグでまわりや沿う方向にスライドし、離して確定します。複数… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimResetPlaced | Back to Placed Shape → 配置した形に戻す | Rebuild the selected pieces (nothing selected: all) as their… → 選んだピース（何も選んでいなければ全部）を、今の配置の設定から配置した形に作り直します（ガイド上・平置きの両方）。ビュー… | 理由 3: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ No placed shape yet (Place it) → 配置した形がまだありません（「配置」で置いてください） ／ Not while a simulation runs → シミュレーション中はできません | AC9 Garment | placement.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimSetPose | Move Placed Piece → 配置したピースを移動 | Type how far the active placed piece is moved (mm) and turne… → アクティブな配置済みピースを、配置された位置からどれだけ移動（mm）・回転（度、ピース自身の中心まわり）するか入力します… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimShowPlaced | Make Placed Shapes → 調整した形を作る | Make the placed pieces' start shapes in the scene as objects… → 調整した形がまだ無いピースについて、その形をシーンのオブジェクトとして作ります（スクリプト用。ボタンは無く、配置とガイド… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ・訳変更 |  |
| ボタン | AC9_OT_SimSwapSides | Swap Sides → 左右を入れ替え | Swap the selected pair's sides: each piece goes where its pa… → 選んだペアの左右を入れ替えます。それぞれのピースが相手のいた場所へ移ります（ビューで動かした量と折りはその場所に残ります… | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Select a placed pair (both sides On) → 配置済みのペアを選んでください（両側とも On） | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimTurnFlat90 | Turn 90 → 90° 回す | Turn the selected pieces laid flat 90 degrees more on the fa… → 平らに置いたピースを、置いた面の上でさらに 90° 回します（その面の側から見て左回り）。ペアも付いてきます | 理由 2: Not while a simulation runs → シミュレーション中はできません ／ Lay the piece flat first → 先にピースを平らに置いてください | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimUnlinkPair | Unlink Pair → 連動を切る | Toggle 3D placement together; relinking mirrors the selected… → 3D 配置の連動を切り替えます。連動を戻すと、選んだ側の配置（ビューで動かした位置・向きも含む）を相手へミラーで写します… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimUnpair | Unpair → ペア解除 | Forget the pair and both links, keeping the current patterns… → 現在の型紙と3Dの形を保ち、相手の指定と両方の連動を解除します | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | placement.py |  | 2026-12-02 |
| ボタン | AC9_OT_SimUnplace | Return to Unplaced → 未配置に戻す | Remove selected pieces from 3D so they can be placed again. … → 選んだピースを 3D から外し、配置し直せる状態に戻します。何も選んでいなければ、確認してから配置したピース全部が対象で… | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Not while a simulation runs → シミュレーション中はできません | AC9 Garment | placement.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimEditSeamsTool | Edit Seams → 縫い目編集 | Make Edit Seams the active tool: click seams on the flat pat… → 縫い目編集をアクティブなツールにします。平面の型紙の縫い目をクリックして選択し、端をドラッグします | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | seam_edit_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPieceLabel | Name Piece → ピースに名前を付ける | Name a piece (shown on the pattern and in the seam list; the… → ピースに名前を付けます（型紙と縫い目のリストに表示されます。ピースの ID は変わらないので、縫い目、結果、役割はそのま… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | seam_edit_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamClick | Select / Move Seam End → 縫い目の端を選ぶ / 動かす | Select the seam under the cursor (again: the next one there)… → カーソルの下の縫い目を選択します（もう一度: そこにある次の縫い目）。または選んだ縫い目の端を外周に沿ってドラッグします… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | seam_edit_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamHover | Seam Hover → 縫い目のホバー | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | seam_edit_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamListPick | Pick Seam → 縫い目を選ぶ | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | seam_edit_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamMoveSide | Move Side → 側を動かす | Move one side of the selected seam to another place, on this… → 選んだ縫い目の片側を、このピースまたは別のピースの別の場所へ移動します。始点をクリックしてください（長さは保たれます。F… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | seam_edit_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSeamNotch | Notch Pair → 合印の対 | Put a notch on the seam under the cursor and its partner on … → カーソルの下の縫い目に合印を付け、反対側の同じ位置にその相手も付けます（Ctrl+N: こちら側のみ） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | seam_edit_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimAddSeam | Add Seam → 縫い目を追加 | Add a seam: click the start and end of a stretch of outline … → 縫い目を追加します。一方のピースの外周の区間の始点と終点をクリックし、次にもう一方のピース（縫い目の同じ端から始める）で… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | seam_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimAddSeamMN | Add Seam (M:N) → 縫い目を追加 (M:N) | Add an M:N seam: on side A click the start and end of each s… → M:N の縫い目を追加します。側 A で各区間の始点と終点をクリックし（複数、1 つ以上のピース上）、Enter。次に側… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | seam_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimDrawShape | Draw Shape → 図形を描く | Draw a rectangle or an ellipse on the pattern: drag from cor… → 型紙の上に長方形または楕円を描きます。角から角へドラッグ（または 2 つの角をクリック）。Shift: 正方形、Alt:… | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | shape_tool.py | 引き継ぎ |  |
| ボタン | AC9_OT_SilhouettePosition | Move Silhouettes → シルエットを動かす | Click on the pattern to move the silhouettes; Esc cancels → 型紙ビューでクリックしてシルエットを動かします。Esc でキャンセルします | 理由 4: The silhouettes are being moved → シルエットを動かしている最中です ／ Show a silhouette in Overlays first → 先にオーバーレイでシルエットを表示してください ／ Use the pattern view to move silhouettes → シルエットは型紙ビューで動かします ／ No avatar or collision to show as a silhouette → シルエットにするアバターかコリジョンがありません | Overlays | silhouette.py |  | 2026-12-10 |
| ボタン | AC9_OT_SimCutLine | Cut Along Line → 線で切る | Cut the piece in two along the internal line under the curso… → カーソルの下の内部線（外周から外周まで引いたもの）でピースを 2 枚に切ります。線は両方の辺になり、新しい縫い目で縫い合… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Internal Line | spread_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimSpread | Slash and Spread → 切り開き | Cut the piece along the internal line under the cursor (draw… → カーソルの下の内部線（外周から外周まで引いたもの）でピースを切って開きます。フレアは線の一端を軸に片側を回し、ギャザーは… | 理由 1: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください | AC9 Internal Line | spread_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_PatternKeyGuard | Pattern Pieces Are Not Blender Objects → 型紙のピースは Blender のオブジェクトとして扱わない | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | toolbar.py | 新規 |  |
| ボタン | AC9_OT_SimPatternToolsSwitch | Use Tool → ツールを使う | ［内部用：ツールチップは出ない］ | ［内部用］ | Pattern | toolbar.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPickObject | Pick Object → オブジェクトを選ぶ | Pick the object with the eyedropper: click it in a 3D view (… → スポイトでオブジェクトを選びます。3D ビューでクリックします（Esc / 右クリックでキャンセル） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | toolbar.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimPlaceEscape | Deselect → 選択解除 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | toolbar.py |  | 2026-12-12 |
| ボタン | AC9_OT_SimPlacePress | Select → 選択 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | toolbar.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimToolClick | AC9 Tool Click → AC9 ツールのクリック | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | toolbar.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimToolHover | AC9 Tool Hover → AC9 ツールのホバー | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | toolbar.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimOverlaysToggle | Show Overlays → オーバーレイを表示 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_ViewShow | Show → 表示 | ［内部用：ツールチップは出ない］ | ［内部用］ | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | view_show.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimMatchNotches | Match Notches → 合印をそろえる | Lay the notches of one side of the active seam where the oth… → アクティブな縫い目の片側の合印を、反対側の合印と同じ位置（各側の長さに対する同じ割合）に置きます（縫い目のいせは区間ごと… | 理由 2: No pattern yet: Import BOM, or draw a piece → 型紙がまだありません: BOM を新規読み込みするか、ピースを描いてください ／ Select a seam first → 先に縫い目を選んでください | Lengths & Notches | walk_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimNotchesFromBOM | Notches from BOM → BOM から合印 | Read the notches of the BOM onto the pattern (the pieces rea… → BOM の合印を型紙に読み込みます（そこから読み込んだピースに対して。すでにある合印は保たれます） | poll あり・理由なし | （見本の描画では出ない：キー・ツールの中・状態で出る所など） | walk_ui.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimAddAvatar | Add Avatar → アバターを追加 | Add the add-on's avatar (CC0) to this scene, to dress. It is… → アドオン付属のアバター（CC0）をこのシーンに追加します。服を着せる対象です。ボディが未設定ならボディに設定します | ［状態で決まる: _already_text］ | Body | work_screen.py | 引き継ぎ |  |
| ボタン | AC9_OT_SimWorkScreen | Work Screen → 作業画面 | Show the AC9 Cloth Sim workspace: the 3D view on the left, t… → AC9 Cloth Sim の作業画面を表示します。左に 3D ビュー、中央にツールとサイドバーつきの型紙、右にプロパテ… | 理由 1: Not in a separate window → 別に開いたウィンドウでは使えません | Setup | work_screen.py | 引き継ぎ・英語変更 |  |
