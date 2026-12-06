# Intermediate semester figures and reference data

Two authored technical PNG figures accompany each of the sixteen weeks. Mechanism diagrams distinguish information flow, updates, task contracts and execution evidence. Numerical figures use authored geometry or records produced by the standard-library CPU reference `labs/semester.py`.

`lab-results.json` retains every weekly reference output, all eight Gaussian policy-gradient traces, the Q-learning seed results and exact capstone table identities/values. It records the source SHA-256. `figures.json` records PNG identities, dimensions, purposes and the reference-data digest. Curves report the named toy objective or outcome, not native robot measurements. Bands denote between-training-seed standard deviation, not confidence intervals. The imitation log plot declares its numerical display floor.

Regenerate with the optional Matplotlib environment from `tools/requirements-figures.txt`, then run `python tools/render_semester_diagrams.py`. The website imports committed PNG bytes; normal builds do not run learners or require Matplotlib. Inspect geometry, labels and calculations before committing regenerated figures. Every lesson supplies descriptive alternative text and a caption; the website supports keyboard scrolling and full-size access.
