# Papers

Source material for updating the resume, CV and website. Each paper has its own folder:

```
<short-name>-<venue><year>/
├── paper.pdf      the published paper
├── notes.md       condensed knowledge: problem, method, verified results, ready-to-use phrasing, BibTeX
├── figures/       key figures for the website
└── poster.pdf / slides.pdf   (when they exist)
```

| Folder | Paper | Venue |
|---|---|---|
| [lvp-clip-cvprw2025](lvp-clip-cvprw2025/notes.md) | LVP-CLIP: Revisiting CLIP for Continual Learning with Label Vector Pool | CVPR Workshops 2025 (MULA) |
| [lvp-plus-acml2026](lvp-plus-acml2026/notes.md) | Robust and Efficient Exemplar-Free Class-Incremental Learning via Multi-Vector Class Representations (LVP+) | ACML 2026, PMLR 353 |
| [semanticslam-ssci2023](semanticslam-ssci2023/notes.md) | SemanticSLAM: Learning based Semantic Map Construction and Robust Camera Localization | IEEE SSCI 2023 |

`render.py` reads only the `*.yaml` files directly inside `experiences/`, so nothing here affects the rendered resume or CV.
