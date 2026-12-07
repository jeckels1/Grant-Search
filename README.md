# Grant Search: Titanium Cares

Finds and tracks grants Titanium Cares Inc can apply for to build a community center in the Bamberg / Denmark area of Bamberg County, South Carolina. The funding goal is $200,000 to $500,000, which can combine several awards.

## Links

- **Grant tracker (Claude Sheet):** https://claude.ai/artifact/UeKBnhtKCQmYPRkJiFJo77. This is the source of truth: 15+ programs ranked by fit, with deadlines, amounts, eligibility and next steps. The Profile tab holds the sample funding stack.
- **Dashboard:** https://claude.ai/artifact/F8sDGJhALL2ZXkgZpeD6zP. This reads the tracker live every time it opens, so new grants the daily search adds to the sheet show up on their own.

## What's in this repo

| Path | What it is |
| --- | --- |
| `skills/nonprofit-grant-search/SKILL.md` | The Claude skill that runs the search: the organization profile, which sources to cover, how to check fit and rank, and limits (never invent a deadline or amount). |
| `dashboard/index.html` | Source of the dashboard page: headline numbers, deadline timeline, funding stack against the goal, and a ranked table you can filter. |
| `dashboard/datasets.json` | The dashboard's data sources: two live reads of the tracker sheet (the Grants tab and the Profile tab). |

These are copies for review and version history. The live dashboard and tracker are Claude artifacts. If you change a file here, someone still has to publish it to the artifact.

## How the pieces fit

1. A daily 8 AM search runs the skill and adds or updates rows on the tracker's Grants tab.
2. The dashboard reads the sheet when you open it. Nothing needs to be refreshed by hand.
3. Only people who can open the tracker sheet see data on the dashboard, so share both together.
