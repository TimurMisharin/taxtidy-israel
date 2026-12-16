# Try a fictional 2025 refund

Two employers paid a total of ₪120,000 and withheld ₪12,000 in tax. Three records describe the same ₪1,000 donation. TaxTidy counts it once. The expected refund estimate is **₪5,448.80**.

## Check the figures

| Item | Amount |
| --- | ---: |
| Tax on ₪80,000 plus ₪40,000 in wages | ₪13,435.20 |
| Personal credits for 2.25 points | −₪6,534.00 |
| Credit for one donation | −₪350.00 |
| Estimated tax | ₪6,551.20 |
| Tax withheld | ₪12,000.00 |
| Estimated refund | **₪5,448.80** |

The sample assumes an unmarried male resident under 60 with full-year residency and complete, reviewed records. The payroll donation credit already affects the amount withheld. Counting that credit again would overstate the refund. These assumptions and the exact decimal result apply only to this example. [Calculation limits](VERIFICATION.md) · [Input format](https://github.com/TimurMisharin/taxtidy-israel/blob/main/taxtidy-israel/skills/taxtidy-israel/references/case-format.md)

## Run the example

<details>
<summary>Copy the practice commands and check the result</summary>

1. Follow [Your first local case](SETUP.md#your-first-local-case) to create an empty practice case. Keep that terminal open.
2. Paste the whole block below. It downloads [fictional data for version 0.1.8](https://github.com/TimurMisharin/taxtidy-israel/blob/c5edb4b078e65f37de76ac078c163fbc1adf793e/tests/fixtures/cases.json) with `curl`, prepares the input and runs the calculation. It uses the Python included with the CLI or your active Python environment for a source install.

```sh
(
  set -eu
  py=python3
  if [ -z "${taxtidy_source:-}" ]; then
    py="$(dirname "$(command -v taxtidy)")/runtime/bin/python3"
  fi
  curl -fsSL https://raw.githubusercontent.com/TimurMisharin/taxtidy-israel/c5edb4b078e65f37de76ac078c163fbc1adf793e/tests/fixtures/cases.json \
    -o "$practice/cases.json"
  "$py" -I - "$practice" <<'PY'
import json, sys
from pathlib import Path
folder = Path(sys.argv[1])
sample = json.loads((folder / "cases.json").read_text())
case = json.loads((folder / "case/checkpoint.json").read_text())
if not case["synthetic"] or case["taxpayer_id"] != "fictional-taxpayer":
    raise SystemExit("Start with a fictional practice case.")
(folder / "reviewed.json").write_text(json.dumps({
    "case_id": case["case_id"],
    "expected_revision": case["revision"],
    "observations": sample["baseline"] + sample["phase2"]["donations"],
    "eligibility": [sample["phase2"]["profile"]]
}))
PY
  taxtidy import-evidence --case-root "$case_root" --input "$practice/reviewed.json" >/dev/null
  taxtidy calculate --case-root "$case_root" --tax-year 2025 > "$practice/result.json"
  "$py" -I -c 'import json, sys
e = json.load(sys.stdin)["estimate"]
print(e["direction"], e["balance"], e["currency"])' < "$practice/result.json"
)
```

The last line should read `estimated_refund 5448.80 ILS`. The full result in `$practice/result.json` includes `"filing_ready": false`. No return was filed.

### Reopen the saved case

In the same terminal, run this command to save Russian as the preferred language. The CLI returns structured data. TaxTidy uses the language preference when it explains the result in chat.

```sh
taxtidy resume --case-root "$case_root" --language ru
```

Look for the same estimate and an unverified filing status. A draft or accepted attachment alone cannot confirm filing. Check the acknowledgment for the exact taxpayer, year, form and version.

</details>

<details>
<summary>What else did the earlier demonstration test?</summary>

On 20 November 2026, a separate fictional case also tested a protected PDF, Hebrew document review and a draft with a rejected attachment and an accepted replacement. The original stayed unchanged. Today only the standalone CLI bundle supports protected PDFs. Local document review does not establish that a recipient accepted a copy.

The saved case reopened in Russian and Arabic with the same estimate. It still showed a draft because there was no filing acknowledgment. No live account was used.

For spouses, separate tax calculation within a joint return differs from separate submissions. A checked box or signed Form 4430 alone leaves the route unresolved. Verify the recorded election, family file and instructions for the specific year. If the office directs a correction to a filed return, preserve the original. Check receipt of the attachment, acceptance of the correction and the revised assessment separately.

</details>
