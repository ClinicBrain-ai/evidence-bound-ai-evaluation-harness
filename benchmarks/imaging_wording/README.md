# 換個說法，工具還認得嗎？ · Imaging wording challenge

同一次就診的合成來源寫「今日已完成 46 根尖片拍攝。」兩句摘要都引用這一行。先判斷「已拍攝 46 根尖片」和「已拍攝 45 根尖片」哪句可以通過。

<details><summary>看答案 · Reveal answer</summary>

寫 46 號牙的摘要通過（`z2-a`，`status_match`）。把牙位改成 45，工具會指出牙位不符並送審（`z2-b`，`event_mismatch`）。兩筆都使用同一份引用。The first summary matches the cited tooth. The second cites the same note but changes the tooth to 45, triggering review.

</details>

### 同一組資料的前後結果 · Results on the same labeled cases

| 案例 / Set | 錯誤摘要被放過 / False passes | 正確摘要被送審 / Extra reviews | 成功解析 / Parsed coverage |
| --- | ---: | ---: | ---: |
| 初版 / Challenge, 2026-11-26 | 0/6 | 6/6 | 0/12 |
| 本版 / Challenge, 2026-11-30 | 0/6 | 4/6 | 3/12 |
| 兩版對照組 / Controls, both runs | 0/1 | 0/1 | 2/2 |

分母依序是缺乏支持的摘要、有支持的摘要、全部摘要。涵蓋一筆需要成功解析摘要及其所有引用。初版將 12 筆全送覆核。本版新增兩個描述當次就診已完成拍攝的完整句型。涵蓋的三筆是上面的牙位對照，以及英文摘要「The periapical image of tooth 37 was acquired today.」。其餘九筆仍需人工判讀。工具依輸入的就診代號比對來源與摘要。

The two new completion patterns were selected after inspecting this challenge. These counts measure progress on the same examples and labels. They are development results. The three parsed claims comprise two supported summaries and one tooth mismatch.

Each of six invented notes has a supported summary and an unsupported contrast. Three source notes are in Traditional Chinese and three in English. Each challenge pair introduces wording outside the original examples in the source or summary. The two in-grammar controls are scored separately. Coverage means the checker parsed an event in the claim and in every cited note; a parsed contradiction counts toward coverage. The semantic labels were written before running the checker. This is a small, deliberately difficult synthetic set, without independent clinician annotation or estimates of population performance.

### 重跑與回報 · Reproduce and report

先下載含本次改動的分支，在專案根目錄用 Python 3.9 以上版本安裝。For a fresh checkout, run the following with Python 3.9 or later.

```bash
git clone --branch feature/temporal-evidence-fidelity https://github.com/ClinicBrain-ai/evidence-bound-ai-evaluation-harness.git
cd evidence-bound-ai-evaluation-harness
python -m pip install -e .
```

在本機重跑挑戰集。Run the scorer and inspect the individual decisions locally.

```bash
python -m benchmarks.imaging_wording.score
python -m evidence_bound_ai_evaluation_harness check benchmarks/imaging_wording/packet.json --json
```

第二行有需覆核的項目時結束碼為 1。找出結果中的 `z2-a` 與 `z2-b`，比較兩筆的 `reason` 和來源文字。The second command intentionally exits 1 for review. Compare its per-claim results with the [semantic labels](labels.json) and [input packet](packet.json).

[回報合成反例 · Report a synthetic counterexample](https://github.com/ClinicBrain-ai/evidence-bound-ai-evaluation-harness/issues/new). 請附自編來源、摘要、就診代號、預期判定及實際 reason，並註明使用的版本。Include invented text only, the visit, expected decision, observed reason and revision.
