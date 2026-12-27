# Profile maintenance

Open [preview.html](preview.html) locally. It mirrors the markup in README.md inside a styled page. When editing links or picture sources, update both files. The mobile versions appear at widths up to 720 pixels. The desktop images are the fallback.

## Contribution calendar

The checked-in images start with public GitHub data from December 27, 2026. The **Refresh contribution calendar** workflow updates both images daily at 02:15 UTC. For a manual refresh, open the workflow in GitHub Actions and choose **Run workflow** on the default branch.

The workflow uses the repository owner and the built-in GitHub token. It needs permission to push both activity SVGs. If the API rejects the query, check the workflow log and configure a read-only PROFILE_TOKEN secret if necessary. Only use a token whose visible contribution totals you intend to publish. Never commit a token.

## Local changes

- Edit card text in `scripts/build_cards.py` and run `python scripts/build_cards.py`. Keep the associated links and alternative text in README.md and preview.html in sync.
- Edit static sections in both the desktop and mobile SVGs in assets/.
- To rebuild both headers from the original AI-rendered portrait, install Pillow with `python -m pip install Pillow` and run `python scripts/build_hero.py`. The headers embed compressed WebP copies. Both use the viewer’s color scheme and show a static frame when reduced motion is enabled.
- Run `python -m unittest discover -s tests` from the repository root. The checks run offline with the Python standard library.
- To refresh locally, set GITHUB_TOKEN in your environment and run `python scripts/update_activity.py`. GITHUB_LOGIN defaults to Harish-385.

## Profile checks

The read-only Check profile workflow runs on pull requests and pushes to main. It checks image markup, generated card consistency, project destinations, motion settings and calendar calculations offline. If you intentionally change a project URL, update its expected destination in tests/test_profile.py.

The internship summaries come from [the public portfolio](https://github.com/Harish-385/portfolio_new/blob/HEAD/src/data/portfolioData.js). The course card links to the issuer record encoded in the FutureSkills Prime certificate. Keep that URL intact when updating the card.
