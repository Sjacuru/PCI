1. Base per-run implementation prompt template
Use this as your reusable template.

<!-- text
Read the following approved files before generating output:

- approved PRD file from Plan/01_PRD/
- approved EPIC file from Plan/02_EPIC/
- approved MDAP file from Plan/03_MDAP/MDAP.md
- approved Architecture file from Plan/04_Architecture/Architecture.md
- approved folder structure file from Plan/05_FolderSutructure/Folder_Structure_v1_1.md
- relevant generated stub files in the project workspace
- Plan/CONTEXT.md
- Plan/UNIVERSAL_PHASE_GATES.md
- Plan/agents.md
- Plan/PIPELINE.md
- Plan/development.md
- Plan/README_PLAN.md

Task:
Implement only the following target:

----

PHASE 5 — Remaining lower-risk/core support modules not explicitly sequenced in 8A but required by the structure
These should still be implemented because they exist in the approved file structure and architecture:
MODULE-010-01
MODULE-010-03
MODULE-007-01
MODULE-007-03
MODULE-007-04
MODULE-004-04
MODULE-006-01

----

Rules:
1. Modify only the source file(s) and corresponding test file(s) for the requested target.
2. Do not implement any other module.
3. Preserve canonical MODULE and EPIC IDs.
4. Follow approved responsibilities, dependencies, and acceptance criteria only.
5. Do not expand scope.
6. Do not silently resolve unresolved stakeholder decisions:
   - FR-019 Content Filter Policy
   - FR-101 Judge Reasoning Trail Detail
7. If this target is marked HUMAN_REVIEW: Yes and sign-off is not available, implement only safe scaffolding and clearly report what remains blocked.
8. Keep implementation minimal, readable, and consistent with the approved Django modular-monolith structure.
9. Update the corresponding test file only for the implemented module.
10. If a dependency is missing and blocks correct implementation, stop and report it instead of inventing behavior.
11. This is the last step, so if any file needs its contect updated, ask before update it. 
12. Verify if duplicated functions, classes or variables can be used from a commum source, considering the past implementations

Output:
1. Files changed
2. Acceptance criteria addressed
3. Remaining blockers or dependencies
4. Whether human review is still required before continuation
5. Ordered execution list
6. Update operacional files wuth necessary changes that can have hapened doring the coding.   -->









<!-- MODULE-008-02 and MODULE-009-02 review stabilization pass if FR-019 is later clarified

MODULE-006-03 stabilization pass if FR-101 is later clarified -->

Note: this last phase reflects that some supporting modules were not fully enumerated in your implementation sequence but still exist in MDAP and folder structure.

3. Exact copy-paste instructions per step
I’ll give you the first set fully, then a compact pattern you can reuse.

Step 1 — Implement MODULE-010-02
text

Step 2 — Implement MODULE-006-02
text

Step 3 — Implement MODULE-006-04
text

Step 4 — Implement MODULE-007-02
text

Step 5 — Implement MODULE-008-02
text

Step 6 — Implement MODULE-009-02
text

Step 7 — Implement MODULE-006-03
text

For all later modules, use this pattern:

text
Read the following approved files before generating output:

- approved PRD file from Plan/01_PRD/
- approved EPIC file from Plan/02_EPIC/
- approved MDAP file from Plan/03_MDAP/MDAP.md
- approved Architecture file from Plan/04_Architecture/Architecture.md
- approved folder structure file from Plan/05_FolderSutructure/Folder_Structure_v1_1.md
- relevant generated stub files in the project workspace
- Plan/CONTEXT.md
- Plan/UNIVERSAL_PHASE_GATES.md
- Plan/agents.md
- Plan/PIPELINE.md
- Plan/development.md
- Plan/README_PLAN.md

Task:
Implement only [MODULE-ID] — [MODULE NAME]

Rules:
1. Modify only the source file for [MODULE-ID] and its corresponding test file.
2. Do not implement any other module.
3. Preserve canonical MODULE and EPIC IDs.
4. Follow approved responsibilities, dependencies, and acceptance criteria only.
5. Do not expand scope.
6. Do not silently resolve any unresolved stakeholder dependency.
7. If this module is HUMAN_REVIEW: Yes and sign-off is not available, implement only safe scaffolding and clearly report what remains blocked.
8. Keep implementation minimal, readable, and consistent with the approved Django modular-monolith structure.
9. Update the corresponding test file only for this module.
10. If a dependency is missing and blocks correct implementation, stop and report it instead of inventing behavior.

Output:
1. Files changed
2. Acceptance criteria addressed
3. Remaining blockers or dependencies
4. Whether human review is still required before continuation
5. Recommended saved file naming for your execution notes
You could save these as:

Plan/06_Implementation/01_module_010_02_prompt.md
Plan/06_Implementation/02_module_006_02_prompt.md
Plan/06_Implementation/03_module_006_04_prompt.md
Plan/06_Implementation/04_module_007_02_prompt.md
Plan/06_Implementation/05_module_008_02_prompt.md
Plan/06_Implementation/06_module_009_02_prompt.md
Plan/06_Implementation/07_module_006_03_prompt.md
and then one reusable:

Plan/06_Implementation/_single_module_prompt_template.md
