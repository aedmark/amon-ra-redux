# Archive

History moved out of the live docs so they stay short enough to read. Nothing here is current; everything here was
true when it was written. Search it before re-trying something that sounds new.

- **Session logs:** when HANDOFF's session log passes 10 entries, move the oldest to
  `SESSION_LOG_YYYY_MM.md` (the month the sessions happened), oldest at the bottom as in HANDOFF. Move entries
  whole; do not summarise them on the way. `tools/check_docs.py` reads these files too, so session numbers stay
  unique and references in them still resolve.
- **Roadmap phases:** a finished phase can move to `ROADMAP_YYYY_MM.md`, items unchanged. Its IDs stay reserved.
- **Anything else** (an old handoff section, a retired doc or tool): one file per thing, with a line at the top
  saying when and why it was moved. `RETIRED_TOOLS.md` records the retired Win32 GUI and output-capture helpers
  (D-051, D-052, D-053).

Archive content is historical, not normative. Never store saves, Sierra files, or anything else the repository must not hold here
merely because it is old; follow `docs/SECURITY.md`.
