# Google Drive HTML viewer

GitHub Pages publishes a copy of the Google Drive folder linked in
`.github/workflows/static.yml`. The folder must be shared with **Anyone with the
link**. The workflow runs when `main` changes, can be started manually, and
refreshes the copy hourly.

The site lists `.html` and `.htm` files and renders the selected file in a
sandboxed preview. Other files in the folder are copied too, so HTML pages can
load nearby assets using relative paths. The published site and its contents
are public.

To enable deployment, set **Settings > Pages > Build and deployment > Source**
to **GitHub Actions**. The first deployment will appear at the repository's
GitHub Pages URL.
