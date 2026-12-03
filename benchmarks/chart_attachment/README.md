# 拍攝與附入病歷 · Taking an image and attaching it to the chart

同一次就診的合成紀錄只寫「已拍攝 36 根尖片。」摘要寫「36 根尖片已附入病歷。」你會讓它通過嗎？

A synthetic note says a radiograph of tooth 36 was taken. The summary says it was attached to the chart at that visit. Would you pass the summary?

<details><summary>看答案 · Reveal answer</summary>

**需覆核 · Needs review** (`taken-only`, `event_mismatch`)。牙位及就診都相符，但引用只說已拍攝。若引用改成「36 根尖片已附入病歷。」，英文摘要「A periapical radiograph for tooth 36 was attached to the chart.」即可通過。The first note documents acquisition. The second explicitly documents attachment to the chart. The checker compares the supplied text. It cannot inspect a chart or verify the file exists.

</details>

## 本機重現 · Reproduce locally

```bash
git clone --branch feature/temporal-evidence-fidelity https://github.com/ClinicBrain-ai/evidence-bound-ai-evaluation-harness.git
cd evidence-bound-ai-evaluation-harness
python -m pip install -e .
python -m evidence_bound_ai_evaluation_harness check benchmarks/chart_attachment/packet.json --json
python -m evidence_bound_ai_evaluation_harness review benchmarks/chart_attachment/packet.json -o attachment.html
```

`check` 會列出 2 筆吻合、6 筆覆核並回傳 1。最後一行回傳 0，可在瀏覽器離線打開 attachment.html。Compare each claim ID and reason with the [expected decisions](expected.json). The eight synthetic cases cover bilingual agreement, acquisition versus attachment in both directions, changed status, tooth or visit, and a plan outside the grammar.

對「附入病歷」事件，只辨識明確已附入及尚未附入的完整句型。The event key `pa_attachment:36` identifies chart attachment for tooth 36. Acquisition retains the key `pa:36`.

若判定和預期不同，請附上自編來源與摘要、就診代號、引用、預期與實際理由，以及版本（`git rev-parse HEAD`）。Report invented data only. Include the cited note, claim, visits, expected and observed reason, and revision. [回報合成失敗案例 · Report a synthetic failure](https://github.com/ClinicBrain-ai/evidence-bound-ai-evaluation-harness/issues/new)
