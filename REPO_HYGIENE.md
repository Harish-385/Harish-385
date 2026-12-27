# Harish’s repository checklist

This is a snapshot of the [18 public repositories](https://github.com/Harish-385?tab=repositories) on December 27, 2026. The review covered default-branch filenames, sizes, repository metadata and selected documentation. It did not examine private repositories, historical commits, credentials or uploaded records. RIT Website has a live link but no identifiable standalone public repository in this account.

## 1. Review potentially sensitive files first

Filenames alone do not establish that any private material was published. Inspect these locally without copying contents into issues or PRs.

- [ ] [Studymate_AI](https://github.com/Harish-385/Studymate_AI) — Check `backend/.env` and `backend/chroma_db/chroma.sqlite3`. Revoke or rotate any real exposed credentials first. Keep the existing `.env.example` placeholder-only. Ignore local environment files, vector indexes and Python caches. Document how to rebuild the index from sample notes.
- [ ] [MentorMind_AI](https://github.com/Harish-385/MentorMind_AI) — Review `student_upload_converted.csv` and `cache/`. Replace any real student data with invented examples. Review `diff_admin.txt` and local development files before retaining them.
- [ ] [Certora](https://github.com/Harish-385/Certora) — Inspect the seven files in `uploads/`, including three certificate archives. Keep generated credentials outside Git. Provide a fictional certificate for demos. Review edit logs, temporary text files and bytecode for removal.
- [ ] [AAA_project](https://github.com/Harish-385/AAA_project) — Check the 39 upload files and `db.sqlite3`. Supply sample data and setup instructions that work with an empty database.
- [ ] [Expense-Tracker](https://github.com/Harish-385/Expense-Tracker) — Review all three tracked databases. Use one documented local database location with a repeatable initialization step.
- [ ] [Weather_prediction](https://github.com/Harish-385/Weather_prediction) — Check whether `weather_history.db` is disposable runtime history or an intentional dataset. Ignore runtime history or document dataset provenance and reuse permission.

**Done when** a clean checkout uses placeholders and safe demo inputs, and running the application leaves no personal data or generated state staged for commit. Ignore rules do not untrack existing files or erase earlier commits. If sensitive data is confirmed, follow [GitHub’s removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) and coordinate any history changes with collaborators.

## 2. Make the portfolio easy to evaluate

Use the descriptions and destinations below for GitHub’s About fields. Align the README, profile card and portfolio with the same destination. No topic tags or descriptions appeared in the public metadata for any of the 18 repositories.

| Repository | Suggested description | Homepage or next action |
|---|---|---|
| [Learn2Lead](https://github.com/Harish-385/Learn2Lead) | Learn2Lead product overview and architecture for AI-assisted interview practice and résumé feedback. | [Live platform](https://learn2lead.ramcoad.com/) · Link to MentorMind_AI as the implementation. |
| [MentorMind_AI](https://github.com/Harish-385/MentorMind_AI) | React and Django implementation of Learn2Lead with specialized AI agents for career preparation. | [Live platform](https://learn2lead.ramcoad.com/) · Link back to the overview. |
| [Mill_residue](https://github.com/Harish-385/Mill_residue) | Raw mill simulator combining residue prediction and fuzzy process control using simulated data. | Link the demo screenshot and document a reproducible control scenario. |
| [Studymate_AI](https://github.com/Harish-385/Studymate_AI) | A retrieval-augmented study assistant that answers questions from uploaded notes. | Add a sample document, query, supporting passage and expected answer. |
| [bifacial_pv](https://github.com/Harish-385/bifacial_pv) | Research dashboard for bifacial solar panel performance and rear irradiance prediction. | [Live dashboard](https://bifacial.vercel.app/) · Document dataset sources and evaluation splits. |
| [Certora](https://github.com/Harish-385/Certora) | Issue and verify digital certificates with a Flask application and an Ethereum smart contract. | [Live app](https://certora-ai.vercel.app/) · Document the test network and verification flow. |
| [Toknix](https://github.com/Harish-385/Toknix) | Estimate token usage and compare language model costs with a web app, API and Python SDK. | [Live app](https://toknix-fr.vercel.app/) · Replace the one-line TokenMeter README with a working example. |
| [portfolio_new](https://github.com/Harish-385/portfolio_new) | Harish S’s portfolio of AI, industrial machine learning and full-stack projects. | [Portfolio](https://harish-385.vercel.app/) · Replace the Vite starter README. Review the 137 files in `legacy_backup/` for duplication and live references before cleanup. |

Add three to five accurate topics to each featured repository. For example, use `rag`, `langchain`, `fastapi` and `react` for StudyMate AI. For Bifacial PV, document how to obtain or retrain both roughly 33 MB model files before moving them to release assets or Git LFS.

## 3. Fill the remaining documentation gaps

- [ ] Add root `README.md` files to **Studymate_AI**, **Certora**, **AAA_project**, **Expense-Tracker**, [BB_LMS](https://github.com/Harish-385/BB_LMS), [mail_extension](https://github.com/Harish-385/mail_extension) and [nike_jordan](https://github.com/Harish-385/nike_jordan). For the extension, explain requested permissions. For the design exercise, identify your original work and asset sources.
- [ ] [Patient_Management_System](https://github.com/Harish-385/Patient_Management_System) — Add a Markdown quick start alongside `Readme.pdf`. Demonstrate the flow using fictional patients.
- [ ] [Email-Spam-Detection](https://github.com/Harish-385/Email-Spam-Detection) — Remove tracked bytecode and document dataset origin, train/test split and one reproducible prediction.
- [ ] [virundhu](https://github.com/Harish-385/virundhu) — Check the demo from a signed-out browser and verify that the environment template works in a clean checkout.
- [ ] [Harish-385](https://github.com/Harish-385/Harish-385) — Keep the profile links aligned with the project About fields. Run the existing profile tests after edits.
- [ ] Add appropriate root ignore rules to AAA_project, Email-Spam-Detection, Expense-Tracker, Studymate_AI and Weather_prediction. Learn2Lead contains documentation only, so add rules there if the docs build generates local files.

## 4. Prove each featured project works

| Project | First automated check |
|---|---|
| Learn2Lead / MentorMind_AI | Run the frontend build and a backend test with a mocked model response before deployment. |
| Raw Mill Control | Feed a fixed sensor sample through the simulator and check that control outputs stay within configured limits. |
| StudyMate AI | Retrieve the expected passage from a small fixture and handle an unrelated question without inventing evidence. |
| Bifacial PV | Verify a sample prediction and reject missing sensor features. |
| Certora | Test a valid fictional certificate and an unknown certificate ID. |
| Toknix | Extend existing CI with a fixed token and pricing example shared between the API and SDK. |
| Portfolio | Build on pull requests and check internal image references and project links. |

**Completion criteria**

- [ ] Every featured README explains what you built, your contribution, the stack, setup, sample inputs, expected output, test command and limitations. Include one screenshot or short demo.
- [ ] A new contributor can follow the documented commands from a clean clone without your local files or production credentials.
- [ ] Feature repositories run relevant tests and builds on pull requests. Check status in Actions before showing a passing badge.
- [ ] No tracked bytecode, user uploads, unexplained backups or runtime databases remain. A fresh build leaves `git status --short` clean.
- [ ] Review reuse rights separately for code, data, models and institutional work. Add a license only where you have authority and want to permit reuse.
