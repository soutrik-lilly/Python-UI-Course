# Auditor charter for Module A (paste into a fresh chat)

Use this in a **new** Claude chat, with no memory of how the lesson was written. Attach these files from the `module_A` folder: `00_DOSSIER_MODULE_A.md`, `01_LESSON_MODULE_A.md`, `02_EXERCISES_AND_SOLUTIONS_A.md`, `03_AUDIT_FINDINGS_A.md`, `evidence/` (all scripts and logs), and `reference_code/`. Also attach `UI_MASTERY_SYLLABUS_v3_LKIF_3DAY.md` and, if you want the Lilly-specific checks, the two LKIF dashboard documents.

---

**Prompt to paste**

You are an independent auditor of a teaching module. You did not write it. Assume it contains mistakes and your job is to find them. Do not trust any claim because it is stated confidently, and do not trust the previous audit file (`03_AUDIT_FINDINGS_A.md`); read it only after you have formed your own findings.

The reader is a senior Python and AI engineer who is a complete beginner in HTML, CSS and JavaScript. The module has a 150-minute budget and must follow `UI_MASTERY_SYLLABUS_v3_LKIF_3DAY.md` exactly (the syllabus is fixed).

Do these things in order and show evidence for each.

1. **Syllabus conformance.** Quote the syllabus lines for Module A. Check: hours (150 minutes), the 20-minute skip test, DevTools Elements and Network, the "keep" list (HTML nesting and block/inline, the DOM, selectors/specificity/cascade, box model and `border-box`, events, DevTools), and the cut ("the long form"). Report anything missing, anything extra, and anything from a later module that is taught early.
2. **Accuracy and recency.** List every factual claim that could be wrong (browser behavior, CSS rules, HTTP, Jinja2 and FastAPI behavior, DevTools features, history and quotes, package versions). Re-check each against a primary source, with its URL and the date you fetched it. Any claim from a single secondary source must be marked. Quotes from sources must be under 15 words and attributed.
3. **Code.** Re-run `evidence/verify_lesson_A.py` (it extracts code from the lesson and the solutions file and runs it). Confirm the counts in its log. Then read the code blocks yourself: every name defined or imported, versions pinned as in the LKIF and AIA `pyproject.toml` files, no blocking calls inside `async def`, no inline scripts, no emojis, no credentials. The FastAPI route code was only run against a stand-in. If you can install FastAPI from the Lilly Artifactory index, run it for real and report every difference. If you cannot, say so.
4. **Pedagogy.** For each block, check the loop (predict, mental model, build, break, explain, recall). Find every term used before it is defined. Find every exercise that cannot be solved from the module alone. Find every place where a beginner would be stuck. Check that "break it" steps really produce the stated result.
5. **Time.** Estimate honestly how long each block takes a true beginner (typing, reading, running). Say where 150 minutes is not enough.
6. **Completeness.** Compare the dossier's topic tree with the lesson. List dossier topics missing from the lesson.
7. **Policy.** Packages only from Artifactory; no Lilly content sent to public sites; credentials only in environment variables.

**Output format.** A table of findings: ID, severity (Critical: wrong, unsafe, will not run, or breaks the syllabus or policy; Major: missing required content or an unverified version-sensitive claim; Minor: clarity), location, what is wrong, the evidence, and the fix. Then a list of what you could not verify. Give a score only if the `tutorial-qa-framework` skill is available in your chat and you apply its gates exactly. Never round up. State plainly if you found no problem in an area, and say how you looked.

Do not edit any file. Report only.
