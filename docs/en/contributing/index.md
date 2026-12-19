# Contributing to this site

The source of this site is [`open-regels/docs`](https://github.com/open-regels/docs) on
GitHub. These pages describe how it works, for anyone who wants to add or correct
something.

- [Building the site](building.md): what you need, and what the build does.
- [Two languages](languages.md): where the English and Dutch pages live, and the check that
  keeps them together.
- [Screenshots](screenshots.md): how the pictures are taken, and how to add one.
- [The version record](versions.md): how a page shows which release it describes.
- [Checks and dependencies](checks.md): what the pipeline checks, and how to add or update a
  package.
- [Built with Zensical](zensical.md): what we learned about the site generator.

## How a change reaches the site

1. Make a branch from `acc`.
2. Change the page in both languages, and [build the site](building.md) to check it.
3. Open a pull request into `acc`. [Four checks](checks.md) have to pass.
4. A pull request from `acc` into `main` publishes the change. It gets its own preview
   address, so the result can be checked before it is merged.

Nothing goes into `acc` or `main` without a pull request.

## After a release of an application

The pages about the application, the list of feedback and the screenshots are brought up to date in
one pass, together with these pages and the home page. The Claude Code skill `/documentation-patch`
does this. It first makes a plan with the evidence for every change, and changes nothing until the
owner has approved it. The steps are in
[`SKILL.md`](https://github.com/open-regels/docs/blob/acc/.claude/skills/documentation-patch/SKILL.md).

## What we write down

The pages describe what the code of an application does, at the release named at the top of
the page. Designs and plans say what was intended. Where the two differ, the code decides.
Something that is planned but not built is left out, or clearly marked as not yet available.
