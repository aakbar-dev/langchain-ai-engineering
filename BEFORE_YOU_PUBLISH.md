# ⚠️ BEFORE YOU PUBLISH TO GITHUB — Safety Checklist

## Step 1: Clear all notebook outputs
Before pushing, clear all cell outputs from every notebook.
This removes any printed resume content, local file paths, or personal data
that may have been captured when you ran the notebooks locally.

In Jupyter:
  - Open each notebook
  - Click: Kernel → Restart & Clear Output
  - Save the file (Ctrl+S)

Do this for ALL 5 notebooks:
  [ ] 01_prompts_and_parsers/01_prompts_templates_parsers.ipynb
  [ ] 02_chains/02_router_chain.ipynb
  [ ] 03_agents_and_tools/03_agents_and_tools.ipynb
  [ ] 04_persistent_rag/04_persistent_rag_system.ipynb
  [ ] 05_job_search_pipeline/05_job_search_pipeline.ipynb

## Step 2: Make sure resume_path is a placeholder
In 05_job_search_pipeline.ipynb, Cell 3 should read:
  "resume_path": "your_resume.docx",    # ← update this to your resume path
NOT your actual resume filename.

## Step 3: Confirm these files are NOT in your git commit
Run: git status
Make sure you do NOT see any of these:
  ✗ *.docx  (your resume)
  ✗ *.csv   (all_jobs_scored.csv, shortlist.csv)
  ✗ .ipynb_checkpoints/
  ✗ __pycache__/
  ✗ .env
  ✗ rag_project/  or  vector_db/

All of the above are in .gitignore and should be automatically excluded.

## Step 4: Final check before git push
Run this command to see exactly what will be committed:
  git add .
  git status

Review the list. If you see anything personal, remove it with:
  git rm --cached <filename>

## Step 5: Safe to publish ✅
Once outputs are cleared and git status looks clean, you're good to go:
  git add .
  git commit -m "Initial commit: LangChain AI Engineering Portfolio"
  git push origin main
