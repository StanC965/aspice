---
name: aspice-lookup
description: Query exact Automotive SPICE PRM/PAM v4.1 processes, base/generic practices, Annex B information item characteristics, and BGB 2.1 rating rules ([*.RL.*]) from the local ASPICE documentation. Use whenever answering ASPICE questions, verifying work products, or performing assessments so citations match the local standards verbatim.
---

# ASPICE Standard & Rating Rules Lookup

Use the bundled helper script [aspice_query.py](scripts/aspice_query.py) instead of reading multi-thousand-line reference chapters manually. Always cite the exact process/practice/rule IDs and file locations returned.

## Commands

Run from the repository root (or pass `--root <path-to-aspice-repo>` when inspecting an external project workspace):

```powershell
# List all 32 PRM/PAM v4.1 processes
python .github/skills/aspice-lookup/scripts/aspice_query.py list-processes

# Inspect a process (PAM purpose/outcomes/BPs/IICs + BGB 2.1 guidelines & rating rules)
python .github/skills/aspice-lookup/scripts/aspice_query.py process SWE.3
python .github/skills/aspice-lookup/scripts/aspice_query.py process SYS.2 --rules-only
python .github/skills/aspice-lookup/scripts/aspice_query.py process MAN.3 --source guidelines --max-lines 300

# Inspect a Process Attribute (PA 1.1..PA 5.2) or Generic Practice (GP x.y.z)
python .github/skills/aspice-lookup/scripts/aspice_query.py pa "PA 2.1"
python .github/skills/aspice-lookup/scripts/aspice_query.py pa "GP 2.2.4"

# Search [*.RL.*] rating rules across BGB 2.1
python .github/skills/aspice-lookup/scripts/aspice_query.py rule SPL.2.RL.3
python .github/skills/aspice-lookup/scripts/aspice_query.py rule traceability
python .github/skills/aspice-lookup/scripts/aspice_query.py rule PA2.2

# Look up Annex B Information Item Characteristics (work products)
python .github/skills/aspice-lookup/scripts/aspice_query.py iic 04-04
python .github/skills/aspice-lookup/scripts/aspice_query.py iic "verification measure"

# Search key concepts, assessment process (DAP), or rating framework
python .github/skills/aspice-lookup/scripts/aspice_query.py concept agile
python .github/skills/aspice-lookup/scripts/aspice_query.py concept sampling
```

## Primary Source Documents

- **PRM / PAM v4.1**: `automotive-spice-prm-pam-v41/docs/`
  - `03-process-capability-determination.md`: Measurement framework, N/P/L/F scale, ISO/IEC 33020 rating & aggregation methods, Capability Level model (Table 9).
  - `04-process-reference-model.md`: All 32 processes, outcomes, Base Practices (BPs), and output Information Items.
  - `05-process-capability-levels.md`: PA 1.1–PA 5.2 and Generic Practices (GPs).
  - `annex-b-information-item-characteristics.md`: Expected content/characteristics for Information Items.
- **BGB 2.1 Guidelines (Yellow Volume)**: `automotive-spice-guidelines/docs/`
  - `01-application.md` & `02-key-concepts.md`: `[GEN.RL.*]`, traceability (`TAC.RL`), communication (`COM.RL`), MBD (`MBD.RL`), agile (`AGE.RL`), distributed development (`DEX.RL`), application parameters (`APA.RL`).
  - `03-process-performance.md` – `07-capability-level-5.md`: Level 1–5 rating guidelines and `[*.RL.*]` rules.
  - `08-assessment-process.md`, `10-assessment-recommendations.md`, `11-assessor-qualification.md`: Documented Assessment Process (DAP), validity, and assessor rigor.

## Lookup Rules

1. Never guess a BP/GP number, rating rule ID, or Annex B Information Item ID—verify with `aspice_query.py` first.
2. When output is truncated by `--max-lines`, rerun with a higher `--max-lines` or view the cited line range directly.
3. For rating rule Q&A, check both within-process rules (`X.Y.2`) and cross-process rules (`X.Y.3`), plus `02-key-concepts.md` if domain concepts (e.g., Agile, MBD, Reuse, Application Parameters) apply.
