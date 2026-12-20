# Srivatsan Raveendran — Personal Portfolio

Personal Portfolio website of Srivatsan Raveendran. The site uses plain HTML, CSS, JavaScript, and a tiny Python 3 static blog generator (standard library only). No Node/npm, analytics, tracking, accounts, API keys, or server subscriptions. 

## Local desktop setup (Windows)

1. Download and extract the ZIP to a folder such as `%USERPROFILE%\Desktop\srivatsan-portfolio`.
2. Install [Python 3](https://www.python.org/downloads/windows/) and [Git](https://git-scm.com/download/win) if needed; VS Code is optional.
3. Open PowerShell in the extracted folder. Run:
   ```powershell
   py -3 build.py
   py -3 -m http.server 8000 --directory dist
   ```
4. Visit http://localhost:8000. Press Ctrl+C to stop. You can also run `preview.ps1` (if your local execution policy allows it).
5. Edit the home page in `site/index.html`, design in `site/assets/style.css`, and behavior in `site/assets/main.js`. Rebuild after editing.

The prebuilt `dist/` folder can be hosted directly (or previewed using any static server).

## GitHub Pages — recommended free public hosting

Review all text/images for accuracy and permission first. In GitHub, create a **new public, empty** repository under your account named `srivatsanrr.github.io` (if already occupied, use a new repository name such as `portfolio`; do not overwrite an existing site). Use your GitHub authentication locally. From the extracted folder:

```powershell
git init
git add .
git commit -m "Launch personal research portfolio"
git branch -M main
git remote add origin https://github.com/srivatsanrr/srivatsanrr.github.io.git
git push -u origin main
```

Use the actual new repo URL in the remote command. In the repo: **Settings → Pages → Build and deployment → Source → GitHub Actions**. The provided workflow builds and deploys on every push to main. If the initial push ran before enabling Pages, open Actions, select “Deploy portfolio to GitHub Pages,” and run the workflow. Verify the deployment under Actions and open the Pages URL shown in Settings; for the root repository it is normally https://srivatsanrr.github.io. 

## Publishing weekly or monthly

1. Make a draft: `py -3 new_post.py "Your title here"`
2. Open the file in `drafts/`. Replace the summary, tags and body. Dates are YYYY-MM-DD. The header is a simple key-value format. Posts support Markdown paragraphs, headings, links, lists, blockquotes, emphasis, and fenced code.
3. Check that every claim is supported and that code, examples, data, images, and diagrams are either your own or publicly authorized. Never include employer-internal details. Drafts are excluded from public builds and ignored by Git.
4. After review, move it into `posts/` by running `py -3 new_post.py --publish your-title-here`. Rebuild and preview.
5. Run `git add posts/ site/ dist/; git commit -m "Publish: your title"; git push`. The GitHub Actions workflow publishes the updated site. Each post gets a shareable static URL and automatically appears in the searchable, topic-filterable writing archive.

## Layout

- `site/` — editable static website; all paths are relative for GitHub Pages.
- `posts/` — approved Markdown posts, committed publicly.
- `drafts/` — local unpublished drafts; ignored by Git.
- `build.py`, `new_post.py` — static blog tooling.
- `dist/` — deploy-ready output, including the writing archive.
- `.github/workflows/pages.yml` — GitHub Pages deployment workflow.
