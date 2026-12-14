# ASPICE Assessor Agent — Session Handoff & Next-Session Backlog

## 1. Current Setup (Completed)

- **Custom Agent:** `.github/agents/aspice-assessor.agent.md`
  - Modes:
    1. Artifact Compliance Review (on creation/change)
    2. V-Model Pre-Assessment Gap Check (defaults to Recommended VDA Scope: Base `MAN.3`, `SUP.1`, `SUP.8`, `SUP.9`, `SUP.10` + domain Plug-Ins + Flex/Optional per BGB 2.1 Section 1.3.2 / Figure 1-1)
    3. Mock Assessor Interview (training with debrief)
    4. Rating Rules & Methodology Q&A
- **Skills:**
  - `.github/skills/aspice-lookup/SKILL.md` + `.github/skills/aspice-lookup/scripts/aspice_query.py` (indexes all 32 PRM/PAM v4.1 processes, PAs/GPs, Annex B Information Items, BGB 2.1 `[*.RL.*]` rating rules, and key concepts)
  - `.github/skills/aspice-assessment/SKILL.md` (ISO/IEC 33020 rating scale, Table 9 Capability Levels, `[GEN.RL.1]`, V-Model traceability map, VDA Scope rules, and playbooks)
- **Existing Normative Sources:**
  - `automotive-spice-prm-pam-v41/docs/` (PRM/PAM v4.1, including `HWE.*`, `MLE.*`, `SUP.11`)
  - `automotive-spice-guidelines/docs/` (BGB 2.1 Yellow Volume)

---

## 2. Candidate Additional Sources to Consider Next

### A. Organization & Project Context (Highest ROI for CL2/CL3 Accuracy)
Store under a dedicated folder (e.g., `org-context/`) once selected:
- [ ] **Standard Process / QMS & Tailoring Guidelines** — needed for CL3 (`PA 3.1` / `PA 3.2`) and process-performance objectives (`GP 2.1.1`).
- [ ] **Work Product Templates & Review/Approval Checklists** — lets Mode 1 & Mode 2 check `GP 2.2.1` and `GP 2.2.4` against actual mandatory sections and exit criteria.
- [ ] **Tool-to-ASPICE Mapping** — maps Jira / Polarion / DOORS / GitHub PRs / CI pipelines to `SUP.8` baselines, `SUP.9` problems, `SUP.10` change requests, and `SWE.4–6` verification evidence.
- [ ] **OEM / Customer Specific Requirements (CSR)** — target capability level profiles, mandatory Flex processes (e.g., `SPL.2`, `VAL.1`, `ACQ.4`, `MAN.5`), and customer traceability rules.
- [ ] **Coding / Modeling Guidelines** (e.g., MISRA, naming/complexity rules) — checked by `SWE.3` / `SWE.4` static verification.

### B. Companion VDA QMC / intacs Publications
- [ ] **Automotive SPICE for Cybersecurity** (VDA QMC / intacs extension) — add if projects include cybersecurity (`SEC.1–SEC.4`, ISO/SAE 21434 alignment; not in PRM/PAM v4.1).
- [ ] **intacs / VDA QMC Agile & MBD Guidelines** (e.g., `[IntAgile]` cited in `automotive-spice-guidelines/docs/bibliography.md`) — add if deeper guidance beyond `02-key-concepts.md` is needed for Scrum/SAFe or Simulink/MBD teams.

### C. Reference Standards Cited in Annex D & Bibliography
(See `automotive-spice-prm-pam-v41/docs/annex-d-reference-standards.md` and `automotive-spice-guidelines/docs/bibliography.md`):
- [ ] **INCOSE Guide for Writing Requirements / ISO/IEC/IEEE 29148** — improves Mode 1 requirements quality checks (`SYS.1`, `SYS.2`, `SWE.1`, `HWE.1`: atomicity, testability, ambiguity, verification criteria).
- [ ] **ISO 26262 (Functional Safety)** — add if assessing safety-relevant ECUs (ASIL, safety requirements traceability, HSI, FMEA/FTA).
- [ ] **ISO/SAE 21434 (Cybersecurity Engineering)** — add if assessing security-relevant systems (TARA, CAL, cybersecurity verification).
- [ ] **ISO/IEC 33020:2019** — add detailed aggregation rules only if multi-instance / R1 matrix aggregation is needed beyond `03-process-capability-determination.md`.

### D. Built-in Training & Compliance Aids (Authorable Directly in `.github/skills/`)
- [ ] **Mock Interview Question Bank & Red-Flag Traps** — role-based questions (Requirements Engineer, Architect, Developer, Tester, QA, CM, PM) derived from `03-process-performance.md` and `04-capability-level-2.md`.
- [ ] **Artifact Compliance Checklists** — per-document checklists (Requirements, Architecture, Detailed Design, Verification Spec/Report, Release Note) derived from Annex B and BGB 2.1 `[*.RL.*]` rules.

---

## 3. Distribution & Multi-Project Usage Options

You do **not** need to duplicate the full ASPICE markdown manuals into every target product repo:

- **Option A — Works Today (Multi-Root or External Path):**
  - Open a VS Code multi-root workspace (`aspice` + target project repo), or run `aspice-assessor` from this repo and pass the target project path.
- **Option B — Central Knowledge Repo + User/Plugin Install (Recommended for teams):**
  - Install `aspice-assessor` and the two skills (`aspice-lookup`, `aspice-assessment`) at user scope or via an internal Copilot plugin, while keeping the VDA QMC docs in one central local/internal repo (avoids repo bloat and copying `© VDA Quality Management Center` manuals into product repos).
  - [ ] **Enhancement:** Add `ASPICE_DOCS_ROOT` environment-variable fallback to `.github/skills/aspice-lookup/scripts/aspice_query.py` (currently supports `--root <path>`).
- **Option C — Self-Contained Internal Plugin (No external clone needed):**
  - Package agent + skills + either bundled reference docs (if internal licensing permits) or a distilled structured JSON/markdown ruleset inside a Copilot plugin so colleagues can install once and run in any repo.
  - Project-specific tailoring/CSR can live in each project repo, while company-wide QMS/templates live in the plugin.

---

## 4. Suggested Next-Session Prompt

> "Read `handoff.md` and help us add `[selected items from Section 2/3]` into the ASPICE skills and `aspice-assessor` agent."
