# Project files

## Prepare the handoff

Reuse a shared plan or task directory. One note can hand off unfinished work with evidence and a resume point. Create files only when authorized. Give parallel workers separate return paths and shared decisions one owner.

A branch can move. A commit must be available in the recipient's checkout and omits local edits, ignored notes and untracked fixtures. Confirm access or arrange authorized transfer of the exact inputs. Exclude secrets and unrelated changes. Flag missing inputs or local services. Writing a file alone never notifies a bot.

## Example with two independent bots

The coordinator owns `.scratch/export/brief.md`.

> Export v2, revision 2. Start from the shared snapshot tagged export-base-2. Before editing, read the project instructions, the standards for your paths and docs/export.md section Empty cells. Null becomes an empty field. An empty string stays quoted. No publishing.
>
> API bot owns src/csv/ and its unit tests. Read docs/backend.md section Encoding. Preserve UTF-8 without a BOM. Run the encoder tests and link the change and example bytes in .scratch/export/api.md.
>
> UI bot owns src/preview/ and its component tests. Read docs/ui.md section Empty values. Use the same sample. Run the preview tests and link the change and observed rendering in .scratch/export/ui.md.
>
> Both bots report the brief revision, actual starting snapshot including any local edits, delivered changes, sources used, check results and any missing or conflicting rules. I own the shared fixture and integration. I will feed actual encoder bytes into preview and check both cases.

Give a direct start instruction that works without chat history or installed skills, e.g. “Read .scratch/export/brief.md and handle only the API assignment at revision 2.” For independent proposals or reviews, withhold other results until each initial judgment is in.

## Take over and return

Check ownership, current decisions and actual inputs against the brief. For code or tests, confirm [project standards](standards.md) at the current revision. A newer authorized decision can supersede the brief. Flag affected dependencies and continue independent work. Confirm who writes next before resuming.

Return the revision, actual base, accessible artifact, observations and gaps. On interruption, identify partial work and state that cannot travel with the files.

If revision 1 treated null and empty string identically, a passing revision 1 UI test leaves revision 2 unresolved. Reuse unaffected results and recheck the changed contract across both paths.
