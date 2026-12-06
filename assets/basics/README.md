# Basics image assets

Ten photorealistic AI-generated illustrations support the introductory course: a robot workcell with cameras, a sensor close-up, different robot bodies, teleoperated demonstrations, supported placement, changed floor conditions, language grounding, varied evaluation scenes, embodiment transfer and a research workspace.

All images were generated with the built-in **image_gen** tool using the **imagegen skill**, then encoded as WebP for the website. They contain no instructional text baked into the pixels: accessible descriptions, explanations and captions live in Markdown/HTML. The visible captions identify the images as AI-generated illustrations. They illustrate concepts rather than documenting real experiments, verified hardware models or reported performance.

[images.json](images.json) retains every final prompt, source-image digest, published-image digest, dimensions and transfer size. The final WebP assets are committed beside it. Selected original PNGs are retained locally in the website's ignored qualification workspace; the built-in originals are preserved at their generated-image location.

The website imports exact committed image bytes through its normal public-source snapshot. Basics readers provide full-size image access for closer inspection. Executable simulation and coding remain in the separate lab; the course includes static annotated Python examples. Thirteen authored [technical diagrams](diagrams/README.md) accompany the photographs with their own generator and inventory. Earlier SVG illustrations were replaced at the owner's request; no SVG generator is needed for these images.
