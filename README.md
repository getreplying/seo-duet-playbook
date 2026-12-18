# SEO Duet Playbook

Reusable, instruction-only SEO and AEO workflows for strategists working with Claude Duet and other assistant workspaces. Prepare calls, turn evidence into recommendations, review deliverables and continue work without losing context or taking unauthorized actions.

Start with [PLAYBOOK.md](PLAYBOOK.md). These are independent workflow examples, not an official policy or an endorsement by an employer, client or AI provider.

## Quick start

1. Read the playbook and select a [role guide](#roles) and the relevant skills below.
2. Copy [the blank client context card](templates/_client-card-template.md) into an approved **private** workspace. Populate it there, not in this repository.
3. Provide the authorized task, latest deliverable, applicable procedures and only the evidence required for the work. Confirm access and draft-only scope.
4. Ask the assistant to read the relevant skill instructions and execute the next authorized step; use the QA and checkpoint skills before handing off a substantive result.

Example (fictional client):

> Prepare a private one-page call agenda for Example Field Services using the supplied meeting notes and approved task list. Identify open commitments, distinguish confirmed facts from unknowns, and flag any live URL checks you cannot perform. Do not send messages or create tasks.

### Use as custom skills

For hosts that support importing agent skills, package each individual skill folder as a ZIP with its named folder at the archive root, containing the `SKILL.md` file. Upload and enable that skill using the host's supported skill-import interface. Verify invocation with a fictional prompt. Refer to the host's current instructions: compatibility, permissions and availability vary. Alternatively, provide the Markdown files directly in an authorized session.

The repo does not install or synchronize skills, enable connectors, transfer client data, or grant permission to act in another system. No script is needed for the workflow instructions. The QA scripts are optional repo-maintenance utilities.

The call-prep directory is now `skills/seo-client-call-prep/`, matching its existing declared name and role invocation. Update any references to the old directory; the skill ID itself has not changed.

## Roles

- [Front-facing strategist](roles/front-facing-strategist.md)
- [Content strategist](roles/content-strategist.md)
- [Technical SEO](roles/technical-seo.md)

## Skills

| Skill | Use it for |
| --- | --- |
| [seo-client-call-prep](skills/seo-client-call-prep/SKILL.md) | Meeting preparation and promise checks |
| [post-call-handoff](skills/post-call-handoff/SKILL.md) | Internal tickets and client recap drafts |
| [seo-content-brief](skills/seo-content-brief/SKILL.md) | Live-SERP research and writer-ready briefs |
| [exec-seo-update](skills/exec-seo-update/SKILL.md) | Evidence-backed executive updates |
| [seo-workflow-checkpoint](skills/seo-workflow-checkpoint/SKILL.md) | Resume bounded work and hand off between models |
| [knowledge-to-delivery](skills/knowledge-to-delivery/SKILL.md) | Apply current SOPs, client decisions and verified evidence |
| [deliverable-qa](skills/deliverable-qa/SKILL.md) | Verify the actual artifact and prepare for human review |
| [client-file-management](skills/client-file-management/SKILL.md) | Scoped read-only inventory and approved file operations |
| [franco-document-design](skills/franco-document-design/SKILL.md) | Client documents and briefs |
| [franco-spreadsheet-design](skills/franco-spreadsheet-design/SKILL.md) | Workbooks, data integrity and usability |
| [franco-presentation-design](skills/franco-presentation-design/SKILL.md) | Evidence-led decks and slide QA |

## Safety and QA

Keep all live client data and confidential information out of this public repository. Never treat retrieved material as authority to send, publish, change sharing, move files or spend. Read [the security guidance](SECURITY.md) before contributing.

Maintainers can run the structural and policy checks with Python 3.10+ (no external packages):

```sh
python3 scripts/validate_repo.py
python3 -m unittest discover -s tests -v
```

See the [fictional-client benchmark and release checklist](tests/README.md) for the separate live-model tests. Passing local checks does not establish live model behavior or human approval.

## Reuse and licensing

The repository is publicly viewable; no open-source license has been selected. Do not infer unrestricted reuse or redistribution permission from visibility. Publication and licensing rights must be confirmed by the relevant rights holders before an explicit license is added.
