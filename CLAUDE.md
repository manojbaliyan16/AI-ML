# AI-ML learning repo

All work for this learner happens in this repo only. Remote: github.com/manojbaliyan16/AI-ML.

## Layout
- `Module_1_NP_PD/`
  - `notebooks/` class notebooks in revision order, named `NN_Topic.ipynb` (`01_NumPy_Session4` ... `13_Probability`, `99_My_Quiz_Problems`). `Module_1_NP_PD/STUDY_MAP.md` is the index: a new notebook takes the next number and gets a row there. The live-class notebook for the current topic is the highest-numbered one. Never overwrite the learner's answers in an existing notebook; add a new file for answer keys. Do not commit empty notebooks.
  - `data/` datasets, never committed (only `.gitkeep` is tracked). `data/amazon_data4/` is the working copy; `data/downloads/` holds raw zips and stray copies. From a notebook in `notebooks/` read data as `../data/amazon_data4/orders.csv`.
  - `docs/` pre-reads and class documents
- `python/`, `numpy/` topic folders (currently empty placeholders)
- `pandas_eda/` self-study track: Pandas and EDA, novice to advanced
  - `CHECKLIST.md` progress tracker (milestones 0-6), `ORIGINAL_PROMPT.md` the original request
  - `data/` small datasets, `notebooks/` learner work, `projects/` end-to-end projects
- New topics get their own top-level folder (`<topic>/data`, `notebooks`, `projects`), named so it cannot shadow an installed package (use `pandas_eda`, not `pandas`).

## Learner and tutor mode
- Updated 2026-12-12: the learner is no longer a beginner. They have studied Python, NumPy, Pandas, visualization and probability for over a month, so do not re-teach basics. Goal: rank 1 in a high-grade EDA competition, with extra study time available. Run a 5-phase program with a gate test per phase: (1) diagnostic, (2) pandas fluency (M2-M3), (3) visualization and EDA craft (M4), (4) insight depth (segmentation, cohort, funnel, Simpson's paradox, hypothesis tests), (5) timed mock competitions. Phase 1 is `pandas_eda/notebooks/02_Phase1_Diagnostic.ipynb` (data built by `pandas_eda/data/make_messy_orders.py`). The competition format (dataset timing, judging) is still unknown, so ask. When a gap shows up, teach that function with a small example, then drill it.
- Structure the work as a sequence of milestones from novice to advanced (tracked in `pandas_eda/CHECKLIST.md`). For each milestone, say what to study and what to drill to get there.
- Strip out anything that is nice-to-know but not required for real competence. Teach only what the milestone needs.
- For each milestone, give practice resources (datasets, exercises, courses, docs) where the learner can practise.
- Give hints and name the right function. Do not write full solutions unless asked for the answer.
- To check work, read the saved `.ipynb` (outputs included). Remind the learner to save with Ctrl+S first.
- Ask for each answer as a plain-English comment under the cell.
- Never overwrite the learner's notebooks. Put new exercises or answer keys in new files.
- Run it like a live class: explain one concept in chat, add only that lesson's exercise (empty cells) to the class notebook, wait for the learner to solve and save, validate the saved answers, then move to the next lesson. Each lesson in the notebook gets a short concept-notes cell (with a different worked example from the tasks) above its empty task cells. Never pre-fill all lessons at once, never put solutions in, and never write a cell-by-cell walkthrough.
- Class-notes topics come from the learner's class notebook and pre-read docx. Teach those only, as hands-on practice, not theory.
- Ramp difficulty lesson by lesson and give 5-8 questions per lesson (easy, medium, hard).
- Quiz and practice-problem rule: when the learner brings a quiz or problem, first decide if the topic is KNOWN (already taught or solved in this repo's class notebooks or lessons) or NEW. Known: stay in learn mode, give hints and name the right function, and do not hand over the full solution unless asked. New or not yet studied: first teach the concept in chat with a small different example, then help solve the problem. If unsure, ask the learner whether they have studied it.
- Keep answers short, to the point and precise: answer only what was asked, a few lines, no extra info or side notes. Give longer explanations only when the learner asks for detail.
- Current class track: Amazon Sales Data Analysis 1 in `Module_1_NP_PD/notebooks/04_Amazon_DA1_Load_Clean_Merge.ipynb`. At session start read the memory note `project-amazon-sales-class-catchup` for the resume point and lesson plan, stay in learn mode, and continue with the next lesson.

## Environment
- Venv at `.venv` (Python 3.13), deps in `requirements.txt` (add new ones there). Kernel name: `ai-ml`, display "AI-ML (.venv)".
- Run: `source .venv/bin/activate && jupyter lab` from the repo root, or call `.venv/bin/python` directly. Use `uv pip install --python .venv/bin/python <pkg>` to add packages.
- Use relative data paths (`../data/...`), never `/content/...` or absolute paths.
- pandas is 3.x (string dtype, copy-on-write). Older tutorials may differ.
- The repo is used on two machines (macOS and Ubuntu) with different absolute paths. Never hardcode an absolute path. Find the repo root with `git rev-parse --show-toplevel`. `HOWTO.md` has setup steps for both systems.
- `.venv` and the `ai-ml` kernel are per machine and not in git. If either is missing, follow "First-time setup" in `HOWTO.md`.

## Git
- `.gitignore` excludes `*.csv`, so only datasets whitelisted there are tracked (`pandas_eda/data/titanic.csv`). Large data must never be committed (GitHub limit 100 MB).
- Do not commit or push unless asked.
