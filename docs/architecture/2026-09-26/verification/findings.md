# Independent verification findings

Seven findings: three P1 and four P2. Severity describes the correction priority
before relying on the affected design boundary; no deployed exploit is claimed.
The [JSON register](findings-register.json) owns exact evidence, locations, owner,
closure and runtime limits. Original reviewer reports are preserved as inspection
records; all seven are corrected and independently rechecked at the design level under
DEC-0008/ADR-008. Runtime qualification remains not established for every row.

| ID / independent source | Severity | Finding | Correction / remaining qualification |
|---|---|---|---|
| VNV-01 / VW-01 | P1 | Planning code lacks an independently enforced bootstrap admission | [Selected correction](design-corrections.md#VNV-01); [VP-01](follow-up.md#VP-01) |
| VNV-02 / VW-02 | P2 | Deduplication lifetime is disconnected from purge and admission | [Selected correction](design-corrections.md#VNV-02); [VP-02](follow-up.md#VP-02) |
| VNV-03 / VT-01 | P1 | A restored ledger cannot prove current authority or restrictions | [Selected correction](design-corrections.md#VNV-03); [VP-03](follow-up.md#VP-03) |
| VNV-04 / VT-02 | P1 | Publication and deletion lack a shared authoritative transition | [Selected correction](design-corrections.md#VNV-04); [VP-04](follow-up.md#VP-04) |
| VNV-05 / VA-01 | P2 | Suite trust adoption inherits unrelated family/Octon gates | [Selected correction](design-corrections.md#VNV-05); [VP-05](follow-up.md#VP-05) |
| VNV-06 / VA-02 | P2 | Local S2 prerequisites are ambiguous across mature infrastructure | [Selected correction](design-corrections.md#VNV-06); [VP-06](follow-up.md#VP-06) |
| VNV-07 / VA-03 | P2 | First-workflow comparison omits a credible narrower conformance preview | [Selected correction](design-corrections.md#VNV-07); [VP-07](follow-up.md#VP-07) |

Every correction is a local design obligation. Actual bootstrap enforcement,
key/admission retention, recovery authority, storage adapters, cryptography,
workflow benefit and all-mode release qualification remain unproven until the
specified owner-scoped tests and gates pass. No Accepted question disposition
is promoted by a model, source inspection or reviewer agreement.
