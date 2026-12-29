# Anonix — Core Library Demo Videos

Narrated walkthroughs of the standalone **`anonix`** Python library and zero-disk CLI (`pip install anonix`) — covering all 10 built-in masking techniques, 4 serialization formats (`JSON`, `XML`, `YAML`, `CSV`), role matrices, subtree scopes, `k`-anonymity enforcement, fail-closed safety, and custom technique plugins.

> **Watch on YouTube:** [youtube.com/@Anonix-j4n](https://www.youtube.com/@Anonix-j4n) · **PyPI:** [`pip install anonix`](https://pypi.org/project/anonix/) · **Gateway Companion:** [`lovepop1/Anonix-gateway`](https://github.com/lovepop1/Anonix-gateway)

---

## Video Index

| # | Video | Focus | Duration | Watch |
| :-: | :--- | :--- | :-: | :-: |
| **01** | [All 10 Masking Techniques & 4 Formats (`JSON`, `XML`, `YAML`, `CSV`)](#01--all-10-masking-techniques--4-formats-json-xml-yaml-csv) | `pip install anonix`, CLI (`techniques`, `formats`, `validate`, `schema`), Python SDK, stdin/stdout pipe, `--dry-run` & `--report` | `3:04` | [▶ YouTube](https://www.youtube.com/watch?v=W1f_0BPLolQ) |
| **02** | [Roles, Subtree Scopes, `k`-Anonymity, Fail-Closed Safety & Plugins](#02--roles-subtree-scopes-k-anonymity-fail-closed-safety--plugins) | Phase 0 scopes, `k_anonymity` (`verify` vs `enforce`), `on_error: raise`, `unmatched_fields: redact`, `@register_technique` + CLI `--plugin` | `2:35` | [▶ YouTube](https://www.youtube.com/watch?v=uTFL2aluqsY) |

---

## 01 — All 10 Masking Techniques & 4 Formats (`JSON`, `XML`, `YAML`, `CSV`)

[![Anonix Core Library — All 10 Masking Techniques & 4 Formats](thumbnails/08_thumb.jpg)](https://www.youtube.com/watch?v=W1f_0BPLolQ)

* **Watch:** [https://www.youtube.com/watch?v=W1f_0BPLolQ](https://www.youtube.com/watch?v=W1f_0BPLolQ) (`3:04`)
* **What it demonstrates:**
  * Installing `anonix` in a clean virtual environment (zero server, zero database) and exploring `anonix techniques`, `anonix formats`, `anonix validate`, and `anonix schema` (Draft 2020-12 JSON Schema export).
  * Applying all 10 built-in techniques (`redact`, `suppress`, `nullify`, `mask_pattern`, `pseudonymize`, `format_preserve`, `generalize`, `noise`, `synthesize`, `deep_redact`) + all 4 hierarchies (`date`, `zip`, `age`, `icd10`) in a single pass via `MaskingEngine.mask(...)`.
  * Masking **JSON**, **XML** (XPath), **YAML**, and **CSV** with one format-blind policy producing identical deterministic HMAC pseudonyms across formats.
  * Zero-disk CLI piping (`anonix mask -i - -f xml`), `--dry-run` `[WOULD APPLY: ...]` preview, and structured `--report report.json`.

```bash
pip install anonix
anonix techniques
anonix formats
anonix validate -p policy.yaml
anonix mask -i sample.csv -p policy.yaml -s my-hmac-salt --dry-run --report report.json
```

---

## 02 — Roles, Subtree Scopes, `k`-Anonymity, Fail-Closed Safety & Plugins

[![Anonix Core Library — Roles, Subtree Scopes, k-Anonymity & Plugins](thumbnails/09_thumb.jpg)](https://www.youtube.com/watch?v=uTFL2aluqsY)

* **Watch:** [https://www.youtube.com/watch?v=uTFL2aluqsY](https://www.youtube.com/watch?v=uTFL2aluqsY) (`2:35`)
* **What it demonstrates:**
  * Role matrices & Phase 0 subtree scopes (`operator` `passthrough: true`, `analyst`, `auditor`, and fail-closed unlisted `default:` dropping 3 of 4 subtrees) with full `PipelineResult` telemetry.
  * Built-in record-level `k`-anonymity (`record_root: "$.patients[*]"`): comparing `strategy: verify` (`k_achieved=False`, 4 violating classes) vs `strategy: enforce` (climbing `date` level 2 + `zip` level 1 in 4 iterations → `k_achieved=True`, 0 suppressed records).
  * Fail-closed safety: `on_error: raise` blocking malformed input with `TechniqueExecutionError`, strict allowlist (`unmatched_fields: redact`), and Python SDK `mode="dry_run"`.
  * Zero-fork extensibility: a 25-line custom `@register_technique("mask_iban")` plugin loaded straight via `anonix mask --plugin iban_plugin.py`.

```bash
anonix mask --plugin iban_plugin.py -i wire.json -p iban_policy.yaml
```

---

## Looking for a Self-Hosted Reverse Proxy & Web Admin Console?

Check out the 7-video deployment & operations series for **[`anonix-gateway`](https://github.com/lovepop1/Anonix-gateway/blob/main/demo_videos/README.md)** (PyPI CLI & TLS, Docker Compose, Caddy HTTPS, Enterprise BYOD Postgres, Split Control/Data Plane, OIDC/JWT + Reverse Proxy, and Multi-Tenant Admin Console).
