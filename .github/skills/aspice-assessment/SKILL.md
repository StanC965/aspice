---
name: aspice-assessment
description: Methodology, rating rules, V-Model traceability checks, artifact compliance checklists, and interview standards for Automotive SPICE v4.1 / BGB 2.1 assessments. Use when reviewing artifacts for ASPICE compliance, performing V-Model gap checks, running mock assessor interviews, or answering rating questions.
---

# Automotive SPICE Assessment & Compliance Methodology

Always pair this methodology with `aspice-lookup` (`aspice_query.py`) to verify exact Base Practices (BPs), Generic Practices (GPs), Information Item Characteristics (Annex B), and `[*.RL.*]` rules.

## 1. Measurement Framework (ISO/IEC 33020 / PAM v4.1 Section 3.2)

### Rating Scale
| Rating | Meaning | Achievement % | Refined Scale (optional) |
|---|---|---|---|
| **N** | Not achieved | 0% to <= 15% | — |
| **P** | Partially achieved | > 15% to <= 50% | `P-` (>15–32.5%), `P+` (>32.5–50%) |
| **L** | Largely achieved | > 50% to <= 85% | `L-` (>50–67.5%), `L+` (>67.5–85%) |
| **F** | Fully achieved | > 85% to <= 100% | — |

### Capability Level Achievement Rules (Table 9)
- **Level 1**: `PA 1.1` = **L or F**
- **Level 2**: `PA 1.1` = **F**, `PA 2.1` = **L or F**, `PA 2.2` = **L or F**
- **Level 3**: `PA 1.1`, `PA 2.1`, `PA 2.2` = **F**; `PA 3.1`, `PA 3.2` = **L or F**
- **Level 4**: CL3 attributes = **F**; `PA 4.1`, `PA 4.2` = **L or F**
- **Level 5**: CL4 attributes = **F**; `PA 5.1`, `PA 5.2` = **L or F**

### Core Cross-Cutting Rules
- **`[GEN.RL.1]` (Process Independence)**: A `P` or `N` rating of `PA 1.1` for process X shall **not** automatically downrate `PA 1.1` of process Y. Downrate Y only when an explicit cross-process rule (e.g., `[SPL.2.RL.3]`) or direct evidence failure in Y justifies it.
- **No Unverified Compliance**: Distinguish strictly between:
  1. **Observed Artifact Evidence** (files, tests, traceability links, reviews, baselines actually inspected),
  2. **Missing / Contradictory Evidence** (concrete gaps), and
  3. **Interview / Process-Context Evidence Required** (things a repo alone cannot prove—e.g., team competence, live review execution, verbal customer agreements, escalation practices).

## 2. V-Model & Supporting Traceability Map

When checking V-Model code/docs, verify **bidirectional traceability** AND **consistency** (content alignment, not just ID links):

- **System V**:
  - `SYS.1` (Stakeholder Req) ↔ `SYS.2` (System Req) ↔ `SYS.3` (System Arch) ↔ `SYS.4` (Sys Integration & Int. Verification) ↔ `SYS.5` (Sys Verification) ↔ `VAL.1` (Validation vs. Stakeholder expectations)
- **Software V**:
  - `SYS.2`/`SYS.3` ↔ `SWE.1` (SW Req) ↔ `SWE.2` (SW Arch) ↔ `SWE.3` (SW Detailed Design & Units) ↔ `SWE.4` (SW Unit Verification) ↔ `SWE.5` (SW Component & Integration Verification) ↔ `SWE.6` (SW Verification)
  - Check `[SWE.1.RL.*]` (no redundant traceability paths unless justified; release mapping; impact on operating environment).
- **Hardware / ML Extensions (if in scope)**:
  - `HWE.1` ↔ `HWE.2` ↔ `HWE.3` (vs. Design) & `HWE.4` (vs. Req)
  - `MLE.1` ↔ `MLE.2` ↔ `MLE.3` ↔ `MLE.4` + `SUP.11` (ML Data Management)
- **Supporting & Management Spine (essential for CL2+)**:
  - `SUP.8` (Configuration Management: baselines, CIs, version control) ↔ `PA 2.2`
  - `SUP.1` (Quality Assurance: independent checks, non-conformance escalation) ↔ `PA 2.2`
  - `SUP.9` (Problem Resolution) & `SUP.10` (Change Request Management) ↔ failed verifications / CR impact analysis
  - `MAN.3` (Project Management) ↔ `PA 2.1`

## 3. Workflow Playbooks

### A. Artifact Compliance Review (on creation/edit)
1. Identify the artifact type and map it to its ASPICE process(es) and Annex B Information Item ID(s) using `aspice_query.py iic`.
2. Inspect the artifact against:
   - Applicable **Base Practices** (`*.BP*`) and **Annex B characteristics** (structure, identifiers, rationale, interfaces, dynamic/non-functional aspects, verification criteria).
   - Applicable **BGB 2.1 rating rules** (`[*.RL.*]`) and **PA 2.2** work product requirements (unique ID/version, change history, review evidence, baseline status).
3. Report **Compliant**, **Gaps / Risk of Downrating** (citing exact BP/GP/RL), and **Concrete Fix Suggestions**.

### B. Pre-Assessment V-Model Gap Check
1. Confirm **Scope** using the **Recommended VDA Scope** (`automotive-spice-guidelines/docs/01-application.md`, Section 1.3.2 / Figure 1-1):
   - **Base (always included):** `MAN.3`, `SUP.1`, `SUP.8`, `SUP.9`, `SUP.10`
   - **Plug-Ins (at least one domain required):** System (`SYS.2–SYS.5`), Software (`SWE.1–SWE.6`), Hardware (`HWE.1–HWE.4`), and/or ML (`MLE.1–MLE.4` + `SUP.11`)
   - **Flex / Optional (as applicable):** `ACQ.4`, `SPL.2`, `SYS.1`, `VAL.1`, `MAN.5`, `MAN.6`, `PIM.3`, `REU.2`
   - Confirm target Capability Level (usually CL1, CL2, or CL3) and target project folder/repo. Note that per Section 1.3.2, any deviation from the Recommended VDA Scope requires a documented rationale, and processes in scope cannot be marked "not applicable" without sponsor approval (absence of evidence results in an `N` rating).
2. Inspect real artifacts across the selected V-Model slice (requirements, architecture, detailed design/code, unit/integration/qualification tests, CI/config/QA records).
3. Evaluate each process's BPs (and GPs for CL2+) strictly from observed evidence, applying `[*.RL.*]` rules.
4. Produce a structured **Gap Report**:
   - Scope & Limitations (repo-only vs. missing interview evidence)
   - Process-by-process tentative rating (`N`/`P`/`L`/`F`) + rationale
   - Prioritized Remediation Backlog (Critical downrating blockers first).

### C. Mock Assessor Interview (Training)
1. Confirm target role (e.g., SW Architect, Test Lead, PM, Developer) and process(es)/CL (e.g., `SWE.2` + `SWE.3` at CL2).
2. Act as an independent Class 3 Lead Assessor (`08-assessment-process.md`, `10-assessment-recommendations.md`):
   - Ask **one focused, non-leading question at a time**.
   - Probe for **concrete examples and objective evidence** ("Show me which work product / ticket / baseline demonstrates...", "Walk me through the last failed test and how SUP.9/SUP.10 handled it").
   - Do **not** coach or reveal the expected answer mid-interview; follow up on vague answers as a real assessor would.
3. After ~5–8 questions (or when the user says `debrief` / `stop`), switch to **Coach Debrief**:
   - Summarize strong answers, weak/missing evidence, triggered `[*.RL.*]` risks, and exact BGB/PAM references to study.
