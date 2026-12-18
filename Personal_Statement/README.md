# Resume / CV renderer

Keep every experience in one place, pick what each application needs, and print a PDF.

```
Personal_Statement/
├── experiences/      # everything you have done: the single source of truth
│   ├── profile.yaml      name, contact, author names to bold
│   ├── education.yaml
│   ├── work.yaml
│   ├── research.yaml
│   ├── hardware.yaml
│   ├── publications.yaml
│   └── misc.yaml         peer review, skills, other one-line lists
├── targets/          # one file per document version
│   ├── resume/default.yaml   general resume (layout of resume.2026.9.12.pdf + grey bars)
│   ├── cv/default.yaml       full CV
│   └── examples/             a tailored resume to copy from
├── jobs/             # job descriptions you are applying to (input for tailoring)
├── templates/        # document.html.j2 + style.css (layout)
├── render.py
├── resume/           # rendered resume PDFs
└── cv/               # rendered CV PDFs
```

## Requirements

Python 3 with `pyyaml` and `jinja2`, plus Google Chrome or Chromium (it prints the HTML to PDF).
`pdfinfo` (poppler-utils) is optional; it is used to report page counts.

## Render

```bash
cd Personal_Statement
python render.py                  # every target in targets/resume and targets/cv
python render.py resume           # all resumes
python render.py resume default   # -> resume/Yue-Ma-Resume.pdf
python render.py cv               # -> cv/Yue-Ma-CV.pdf
python render.py targets/examples/hardware-engineer.yaml
python render.py --list
python render.py resume --html    # also keep the .html, open it in a browser to debug layout
```

Each run prints the page count. When a target sets `max_pages` and the PDF goes over it,
you get a warning.

## Adding experience

Edit the files in `experiences/`. An entry looks like this:

```yaml
- id: toyota                       # unique; targets refer to it
  title: Research Scientist Intern, Toyota InfoTech Labs(Mountain View, CA)
  dates: 2026 summer
  tags: [ml, time-series]          # optional; targets can select by tag
  bullets:
    - id: pipeline                 # optional; lets targets pick this bullet
      text: Built a **proactive anomaly prediction** pipeline ...
```

Inline markup works in any text: `**bold**`, `__underline__` and `[link text](https://url)`.

Write down more than fits on one resume: extra bullets, other projects, awards. A target
shows only what it lists, so extra material costs nothing.

To add a new kind of section (e.g. awards), add a new key to any experiences file and
point a section at it with `source:`. Use `type: list` for one-liners, or the default
`entries` type for title + dates + bullets.

## Tailoring for a job

1. Save the job description as `jobs/<company-role>.md`.
2. Copy `targets/resume/default.yaml` to `targets/resume/<company-role>.yaml`.
3. Reorder sections, drop entries, choose bullets, and reword where it helps.
4. Run `python render.py resume <company-role>`. The output is
   `resume/Yue-Ma-Resume-<company-role>.pdf`, unless the target sets `output:`.

Or ask Claude Code: *"tailor my resume for jobs/<company-role>.md"*. `CLAUDE.md` in this
folder tells it how.

### Target reference

```yaml
kind: resume                 # optional: inferred from targets/<kind>/
output: Yue-Ma-Resume.pdf    # optional: file name inside resume/ or cv/
max_pages: 2                 # optional: warn when the PDF is longer
page: {size: Letter, margin: 0.35in 0.4in}   # size: Letter | A4 | "8.27in 11.69in"
                             # optional first_size: a different size for page 1 only
style:                       # optional CSS overrides
  font_size: 9pt             # also: name_size, section_size, line_height, word_spacing,
                             #       bullet_gap, entry_gap, section_gap,
                             #       heading_color, bar_color
sections:
  - title: Summary
    type: summary
    text: One or two lines aimed at this job.

  - title: Education
    type: education
    details: true            # also show each degree's `details:` lines

  - title: Work Experience   # type defaults to `entries`
    source: work
    items:                   # omit (or `all`) for everything in file order
      - mit-bwsi             # whole entry
      - id: toyota           # entry with overrides
        title: Research Scientist Intern, Toyota   # any field can be overridden
        bullets:
          - pipeline         # bullet by id
          - 2                # bullet by position (0-based)
          - text: A one-off bullet reworded for this job.

  - title: Selected Publications
    type: publications
    items: {tags: [first-author]}      # tag filter; `exclude: [id, ...]` also works

  - title: Peer Review
    type: list
    source: reviews
    items: [0, 1, 2]         # positions in the list, or literal strings

  - title: Skills
    type: skills
    items: [fpga, {id: ml, items: [Deep Learning, Transformer]}]
```

## Changing the look

Overall layout lives in `templates/style.css` and `templates/document.html.j2`.
For a one-off change, set `style:` in the target instead.
