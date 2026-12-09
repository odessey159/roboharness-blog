# RoboHarness blog

[Read the blog: Detect, Retry, Resume](https://odessey159.github.io/roboharness-blog/)

This is the independent blog publication repository. The project homepage remains
at https://odessey159.github.io/roboharness-zero/.

GitHub Pages serves `main` from `/ (root)`. The site is plain HTML, CSS and
JavaScript; no build service or package installation is required. `.nojekyll`
keeps the files unchanged during deployment.

The first publication uses the December 3, 2026 preview. Its article and
interactive demonstrations are preserved. Embedded videos and posters are
extracted without re-encoding so the article can load before the media.
`publication.json` records the source hash and published file hashes.

To export an updated self-contained preview, run from this repository:

```sh
python3 tools/export_preview.py /absolute/path/to/roboharness-blog-preview.html
```

Review the article and interactions, commit the publication files, and push to
`main`. After Pages deployment succeeds, verify the live page and media files.
