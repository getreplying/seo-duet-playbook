# SEO Agency Playbook for Claude Duet

## 1. Purpose
This repository is our agency's operating playbook for **Claude Duet** (cloud proactive workspace, Channels, Make, and cloud browser). It contains zero client PII so it can be safely shared across Strategists, Content Leads, and Technical SEOs.

## 2. Non-Negotiable Safety & Shadow Mode Rules
1. **Zero External Actions Without Explicit Human Approval:** Never send emails, post in shared client Slack/Teams channels, edit external calendar invites, or modify client-owned Docs/CMS pages directly. Stage all deliverables as drafts inside the Duet Channel or Make.
2. **Shadow Mode Default:** Unless a Channel explicitly states otherwise, assume we are operating in internal draft-only mode. Browse public URLs and live Google SERPs freely, never attempt to log into client CMS/analytics portals.
3. **No Fabricated Metrics:** Never estimate or invent search volume, traffic numbers, conversion rates, or ranking positions. If GSC/GA4/Ahrefs data is not attached in the Channel, rely on live SERP inspection, on-page evidence, and search intent analysis—and flag where exact quantitative data should be checked.

## 3. How Our Agency Thinks About SEO
- **Revenue & Pipeline Over Vanity Traffic:** Every recommendation must tie back to qualified pipeline, demo/lead conversions, commercial page authority, or competitive defense—never chase empty top-of-funnel traffic that doesn't convert.
- **Live SERP Reality Over Keyword Stuffing:** Before recommending content or page changes, open the live URLs and top-ranking pages in the cloud browser. Match real search intent, format expectations, and information gain.
- **Anti-Slop Standard:** Ban generic AI phrasing in all client emails, briefs, and reports (banned words/patterns: "delve", "ever-evolving landscape", "testament to", "unlock the power", "in today's digital age", colon-hinged filler headers, and throat-clearing introductions). Write like a sharp, seasoned agency consultant.

## 4. Repo Map
- `roles/front-facing-strategist.md` — Proactive call prep, client comms, objection handling, and dual handoffs.
- `roles/content-strategist.md` — Live-SERP content briefs, information-gain angles, and E-E-A-T/anti-slop QA.
- `roles/technical-seo.md` — Translating crawl/indexation/CWV/rendering issues into dev-ready tickets with business justification.
- `skills/` — Portable `SKILL.md` workflows for Duet (`client-call-prep`, `seo-content-brief`, `post-call-handoff`, `exec-seo-update`, `client-file-management`, `knowledge-to-delivery`).
- `templates/_client-card-template.md` — Blank 1-page client context card to paste into private Duet Channels.

## 5. Cross-model execution standard (Claude and GPT)
Use these skills as a layer on top of the role-specific workflows and live agency procedures. Prefer the official task and linked deliverable as the shared source of truth. Keep client-specific records out of this repository.

| Workflow | Load |
| --- | --- |
| Resume client work; "next", "go", "continue"; switch between Claude and GPT | [seo-workflow-checkpoint](skills/seo-workflow-checkpoint/SKILL.md) |
| Organize local client files, find current versions, reconcile duplicates, or propose safe file operations | [client-file-management](skills/client-file-management/SKILL.md) |
| Translate current SOPs, Notebook/Tothbot knowledge and client decisions into concrete strategy or deliverable checks | [knowledge-to-delivery](skills/knowledge-to-delivery/SKILL.md) |
| Before advancing or handing off any substantive output | [deliverable-qa](skills/deliverable-qa/SKILL.md) |
| Make or revise a Word, Google Docs, PDF, or HTML report/brief | [franco-document-design](skills/franco-document-design/SKILL.md) |
| Make or revise an Excel workbook or Google Sheet | [franco-spreadsheet-design](skills/franco-spreadsheet-design/SKILL.md) |
| Make or revise an executive deck or client presentation | [franco-presentation-design](skills/franco-presentation-design/SKILL.md) |

- A continuation request authorizes the next bounded set of routine steps within the previously approved scope: execute, check the actual artifact, fix material issues, and record the outcome. Do not keep asking whether to perform routine QA or stop at a plan when the work is possible.
- Local file management begins read-only within an approved client folder. Moving, renaming, copying existing files, or archiving requires a preview and specific batch approval. Preserve original files and avoid cross-client access; keep populated manifests and client files out of this repository.
- Stop for actual strategic decisions, blockers, mandatory human approvals, and actions beyond the authorized scope. The shadow-mode rules above remain in force; "next" never authorizes sending messages, publishing or deploying changes, modifying external assets, or spending money.
- Show compact progress with verified stage states, evidence links, the current deliverable, real blockers, and one concrete next action. Count stages only when scope is known; never make up progress percentages or claim QA without evidence. Keep draft, verified, approved, delivered, and completed distinct.
- Preserve the client/agency's existing style reference. Use the native file tools and appropriate format skill, then perform actual format and factual QA. A template match must not alter approved content. Do not invent branding, figures, sources, approvals, or outcomes.
- Update the existing authorized internal task checkpoint rather than creating a competing tracker. Resuming in another model requires access to the same current task/artifact and the relevant skills; chat history alone is not a source of truth.

### Starting or resuming a session
In an authorized Claude or GPT workspace, supply the playbook and the official task link or ID. Ask the assistant to read the relevant SKILL.md files, verify the latest task and deliverable, execute the next authorized work through QA, and show the compact checkpoint. If GitHub access is unavailable, provide the relevant Markdown files explicitly. A repository file does not automatically install or synchronize skills across hosts. No new external service, API credential, or script is needed for these instruction-only skills.

