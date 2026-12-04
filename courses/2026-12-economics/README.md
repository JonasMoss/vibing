# AI in the terminal — Department of Economics

**Status: held 4 December 2026, frozen.** Tagged `held/2026-12-economics`.
Change nothing here except `debrief.md`; fixes go forward into the next course.

Copied forward from Marketing on 4 December, with Marketing's debrief applied, and
cut to two hours.

## Facts

- **When:** Friday 4 December 2026, 13:30–15:30. **Two hours.**
- **Room:** not known yet.
- **Who:** Department of Economics. Expect mostly applied economists (OLS, panel
  data, some theory), many in Stata; few micro theorists.
- **Contacts:** not known yet.

## Changes from Marketing

- **Two hours:** setup, power, touch (the dial), the cleanup, *Take it apart*
  running while the sycophancy slides are shown, the blind panel, the web page,
  and a new closing deck `just` ("You can just do things": how to ask,
  reproducibility, a list to take home). Everything else is "In case" on the menu.
- **No git:** the install step in `setup` and the commit-and-undo in `cleanup` are
  gone. The app sets up save points by itself.
- **The web page as two slides,** not a live demo (Marketing: too slow, admin
  rights). Free, `name.github.io`, one prompt to make, one sentence to update.
- **"Your paper" is in reserve** (dropped on the day at Marketing).
- **Econ wording:** AER instead of the Journal of Marketing, replication packages
  (openICPSR, the AEA Data Editor), Stata do-files, an applied-econometrician
  referee. The fallback paper is still `ai-label-paper`.
- **Emphasis:** sloppy prompts, the goal not the steps, don't penny-pinch.

## Render

```
quarto render courses/2026-12-economics
python3 courses/2026-12-economics/make-course-files.py
```
