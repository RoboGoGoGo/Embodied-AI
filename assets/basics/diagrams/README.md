# Basics technical diagrams

Thirteen authored PNG figures accompany the ten scene illustrations. They show information flow, visibility, bias, observation timing, coordinate frames, bounded clearance, demonstration coverage, reward learning, replanning, grounding, evaluation, retention and levels of improvement. Values are authored teaching examples, not measured robot results.

The figures use exact labels and geometry generated with Matplotlib. Colours match the course; arrows, labels, check marks and hatching also convey meaning without relying on colour alone. Scene illustrations and their existing image-generation provenance are unchanged. These diagrams are separate from the AI-generated photographs.

To regenerate using an optional authoring environment, install `tools/requirements-figures.txt`, then run `python tools/render_basics_diagrams.py` from the repository root. The reader, source tests and website build do not require Matplotlib. `figures.json` records each figure’s purpose, lesson, dimensions, byte size and SHA-256. Review regenerated plots visually before committing them; fonts and plotting versions can change pixel bytes.

Every diagram has a descriptive alternative and a reasoning caption beside its mechanism. Website diagrams retain readable minimum sizing on phones, scroll horizontally when needed, and link to the full-size local PNG. No JavaScript diagram rendering or simulation is required.
