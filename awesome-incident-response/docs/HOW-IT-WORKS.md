# How this project works

This is an **awesome list**: no application code, just a well-organised README of links that people maintain together.

## Files

| File | Purpose |
|---|---|
| `README.md` | The list itself: a Contents section, then one `###` heading per category, each with `* [Name](url) - Description.` bullets. |
| `contributing.md` | Rules for adding entries (format, alphabetical order, one PR per entry). GitHub shows it on the "New pull request" page. |
| `LICENSE` / `NOTICE` | Apache-2.0 license, plus credit to the project this was modelled on. |
| `.github/workflows/check_urls.yml` | Checks every link in `.md` files on each push/PR and every Saturday, so dead links get noticed. |
| `.github/workflows/lint_readme.yml` | Runs `codespell` for typos and `scripts/check_list.py` for format. |
| `scripts/check_list.py` | Checks each entry matches the format, each category is alphabetical, and the Contents list matches the headings. |

## What DFIR means

Incident response follows roughly these phases, and the categories map onto them:

1. **Prepare**: playbooks, adversary emulation, knowledge bases (ATT&CK).
2. **Collect**: evidence collection, disk imaging, memory imaging.
3. **Analyze**: log analysis, memory analysis, timelines, scanners, sandboxes.
4. **Manage**: incident management platforms such as TheHive.

## Adding an entry

1. Find the right `###` category (or add a new one and add it to Contents, alphabetically).
2. Add `* [Tool](https://link) - One-sentence description.` in alphabetical position.
3. Run `python3 scripts/check_list.py`.
4. Commit and open a PR.

## Publishing to GitHub

```bash
cd awesome-incident-response
# replace YOUR_USERNAME in README.md (two badge links) first
git init -b main
git add .
git commit -m "Initial commit"
# create an empty repo named awesome-incident-response on github.com, then:
git remote add origin https://github.com/YOUR_USERNAME/awesome-incident-response.git
git push -u origin main
```

After the first push, open the **Actions** tab to see the checks run.
