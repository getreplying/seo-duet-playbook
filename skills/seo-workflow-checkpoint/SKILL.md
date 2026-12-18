---
name: seo-workflow-checkpoint
description: Continue authorized SEO/AEO/GEO client work after "next", "go", "continue", or a handoff between Claude and GPT; execute bounded tasks, maintain evidence-backed stage status, stop at consequential decisions, and show an honest compact progress checkpoint without creating a duplicate tracker.
---

# SEO workflow checkpoint

Use the existing playbook, live agency procedures, and official task record. Keep client data in approved workspaces; the public repository is for reusable instructions only. This skill never grants access, permission to publish, or permission to send messages.

## Resume from the source of truth

1. Identify the current client, official task, requested outcome, acceptance criteria, and latest version of the deliverable. Read the latest task checkpoint, relevant feedback, and linked artifact. Prefer current primary evidence over earlier chat summaries.
2. Separate what is planned, produced, verified, approved, delivered, or blocked. Do not count a task as complete merely because its status label or a prior AI says so.
3. Determine the next executable step from dependencies and priorities; do not repeat completed research unless the source changed or the verification is stale. If the task's destination, scope, or requirements are uncertain, resolve from the source first; ask only the smallest necessary question.
4. Respect the playbook's draft-only default and the host's actual access. Never assume the other assistant has the same connectors or permissions.

## Continue, not permission ping-pong

When the user says "next", "go", or "continue", resume the existing authorized task. Complete the consecutive low-risk steps needed to reach a useful result: prepare, execute, verify, fix material issues, and save a permitted draft/checkpoint. Do not stop after proposing an action that can already be done. Avoid opening new workstreams or changing the requested priority.

Stop when:
- A genuine decision changes strategy, budget, scope, commercial claims, owner, deadline, or acceptance criteria.
- Approval is required by the live SOP, or the next action would send, publish, deploy, change sharing, update client-owned systems, or otherwise exceed authorized permissions.
- A dependency, unavailable source, or contradiction blocks accurate work. Complete independent authorized work first when useful, then identify the specific blocker and owner if evidenced.
- The agreed acceptance criteria are satisfied; do not create unnecessary QA loops or new tasks.

Treat "next" as permission to continue existing authorized work, never as blanket approval to send, publish, deploy, spend money, or mark a project complete. Never bypass the host's approval or connector rules. Follow explicit scope limits such as "don't send".

## Verify before advancing

For meaningful strategy or deliverables, apply knowledge-to-delivery to connect current applicable SOPs, prior client decisions, relevant approved knowledge and original evidence to the exact artifact. Report missing knowledge inputs and material strategic trade-offs; do not manufacture a human decision. Apply the deliverable-qa skill to substantive outputs, including its human-review gate before client-facing handoff. Use the appropriate format skill for documents, workbooks, or decks. For each stage, define observable acceptance criteria, inspect the actual result, repair correctable defects, and record evidence or the exact missing check. If independent review is required by the SOP, request or obtain it only when authorized and distinguish self-review from independent review. Avoid blanket confidence claims.

Use these precise state labels:
- Not started: no work performed.
- In progress: work begun, result not yet ready.
- Ready for review: artifact exists; review or acceptance remains outstanding.
- Verified: named AI/technical checks passed on the stated version; not necessarily human-reviewed or approved.
- Human-reviewed: actual reviewer assessed this exact version and scope; outcome/approval is explicit, not inferred.
- Approved: authorized reviewer explicitly accepted the stated version/scope.
- Delivered: artifact and required handoff are confirmed.
- Blocked: named dependency or decision prevents advancement.
- Complete: the task's actual acceptance criteria, including required approval or delivery, are met.

## Use a compact progress checkpoint

Only include a stage count or progress bar if the defined set of stages is known and each displayed status is evidenced. Do not represent a guess as a percentage. Mark tentative next actions and partial checks honestly.

For meaningful multi-step work, show:

| Stage | Status | Evidence or remaining check |
| --- | --- | --- |
| [real stage] | [precise state] | [artifact/task/source link or concise finding] |

**Completed this session:** [one or two concrete changes and evidence]  
**Current deliverable:** [exact link and version/review state]  
**Next action:** [one concrete action and responsible actor, if known]  
**Waiting on:** [specific dependency or none]  
**Done when:** [actual acceptance criterion]

For quick tasks, use only the completed result, its link, and next action. Keep the full technical evidence in the official task or deliverable. No decorative badges, fake stages, or giant repeated summaries. If the host supports interactive controls, label the action precisely (e.g., "Review the four drafts"); ensure it performs the stated action. Provide plain-text equivalents for other hosts.

## Cross-model handoff

Save or update one checkpoint in the existing authorized task record when permitted. Do not create a new parallel tracker. If writing is unavailable or unauthorized, provide the checkpoint in chat and state that it was not saved. Link the actual task and deliverable rather than copying client data into this repo.

For Claude/GPT handoff, supply a compact instruction: "Resume [official task link]. Read its latest checkpoint and linked artifact. Verify the newest evidence, execute the next authorized step using this playbook, and report what changed, what remains, and any decision or blocker. Do not redo finished work or perform unauthorized outbound actions."

Do not claim that a chat prompt, skill file, or shared GitHub repo automatically synchronizes sessions or installs a skill into another host.
