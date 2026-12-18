# Resume / CV renderer: notes for Claude

See README.md for the file layout and the target format.

## Tailoring a resume to a job description

When asked to tailor or generate a resume (or CV) for a job:

1. Save the job description to `jobs/<company-role>.md` if it is not there already.
   Use a short kebab-case slug, e.g. `nvidia-dl-architect`.
2. Read every file in `experiences/`. It is the only source of facts.
3. Write `targets/resume/<company-role>.yaml`, starting from `targets/resume/default.yaml`:
   - Order sections and entries by relevance to the job. Leave out what doesn't help.
   - Choose bullets by id. Reword with `{text: ...}` only to use the job's terminology
     for something already in `experiences/`.
   - Add a `type: summary` section when the role is clearly aimed at one area.
   - Reorder or trim skill groups with item overrides.
   - Set `max_pages` (usually 1 for industry, 2 when research-heavy).
4. Run `python render.py resume <company-role>` and fix any page-limit warning by trimming.
5. Rasterize and look at the result (`pdftoppm -r 70 -png resume/<file>.pdf <scratch>/p`)
   before reporting back. Report the job keywords that are covered and any that are missing.

## Rules

- Never invent experience, metrics, titles, dates or publications. If the job asks for
  something the user may have but `experiences/` lacks, ask the user. Add their answer to
  `experiences/` (the reusable source), not just to the target.
- Keep `experiences/` complete and neutral. Job-specific wording belongs in the target.
- Don't edit `targets/resume/default.yaml` or `targets/cv/default.yaml` unless asked.
- New experience the user describes goes into the matching `experiences/*.yaml` file,
  with an `id`, `tags` and bullet ids, then re-render the defaults:
  `python render.py resume default cv default`.
