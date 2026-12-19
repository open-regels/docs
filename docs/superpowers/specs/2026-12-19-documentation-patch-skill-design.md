# /documentation-patch — design

Date: 19 December 2026. Status: approved in conversation by the owner, with the feedback
list added to the scope.

## Intent

A skill that brings this site up to date after an application has been released. It follows
`/iou-document-patch` of `iou-architectuur`, with one difference that the owner asked for:
**one mode**. A run covers the pages of the application and the cross-cutting pages together.
The first run is PA 2026.12.1. This replaces the non-goal "No sync skill yet" in the
[site design](2026-12-10-docs-site-design.md).

## Goals

- One run brings everything that the release touches up to date, in English and Dutch: the
  pages about the application, the list of feedback, the contributing pages and the home page.
- The owner approves a plan before any page changes.
- A page that was checked and needed nothing is reported as such.

## Non-goals and anti-goals

- No weekly pass, scores, `verified` stamps or queue file. Nothing is deferred, so there is
  nothing to queue.
- Nothing on the site that only a plan or design supports. The code decides.
- The sender or the original text of a feedback message never reaches the site.

## Approaches

| | Approach | Trade-off |
| --- | --- | --- |
| **A, chosen** | A new, short skill with one script that collects the facts | Fits this repository; the facts come from a tested script |
| B | A copy of the IOU skill, cut down | Most of it is about other systems, modes and a changelog that PA does not have |
| C | Instructions only | Finding the changes and the build by hand is where IOU runs went wrong |

## The run

1. **Check**: this clone and that of the application are up to date with `origin`.
2. **Collect**: `scripts/release_evidence.py <app>` prints the proposed version record, the
   commits and changed files since the recorded commit, the changes to this repository since
   the last patch, and which feedback items came and went.
3. **Plan**: every affected page and picture, with evidence. Then stop for approval.
4. **Apply**: both languages, the record, the feedback list, the pictures.
5. **Verify and report**: the tests, the build, and a check of each changed claim.
6. **Bring it to the live site**: preview approved, pull request into `acc`, merge, housekeeping,
   pull request into `main`, merge, and a check of the live pages.

## Decisions

- An application's environment in the record changes only when the owner says so. PA stays on
  ACC, because the pages describe the scenario switch and the feedback form, which only the
  acceptance site has. *(Builder's call.)*
- **The feedback list** is built again in every run from the **open** work items with the label
  `Feedback` in the application's GitLab project (owner, 19 December 2026). Closed items leave
  the list. An item that was already there keeps its summary. The page stays static: the site
  build does not contact GitLab.
- **The way to `main`** is part of the run (owner, 19 December 2026). The skill opens both pull
  requests and does the housekeeping. The owner approves the commit and the previews, and merges.
- **Findings** in an application's own repository become issues there in every run (owner,
  19 December 2026). The drafts are part of the plan, so approving the plan approves them. A security
  problem goes to the owner only. *(The last two: builder's call.)*
- The baseline of the cross-cutting half is the last commit that changed
  `docs/data/versions.json`. No separate stamp is needed. *(Builder's call.)*
- The script is in `scripts/`, not in the skill's folder, so that the pipeline runs its tests.
  It only reads. *(Builder's call.)*
- Starting the skill is the permission to run `scripts/screenshots.py`, and no other browser
  use, as in the IOU skill. *(Builder's call.)*

## How it is built

1. Let an agent plan the PA patch without the skill, and note what it gets wrong or misses.
2. Write the script, its tests first.
3. Write the skill against what step 1 showed, and let a fresh agent plan the patch with it.
4. After the owner's approval of that plan, the first run.
