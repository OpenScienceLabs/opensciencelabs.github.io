---
title: Alliance Program Coordinator
description: Volunteer role, project review workflow, expectations, and ongoing care of the OSL Alliance.
template: single-sidebar.html
---

# Alliance Program Coordinator

The **Alliance Program Coordinator** is a volunteer who helps Open Science Labs (OSL) select, welcome, support, and regularly follow up with independent open-source projects participating in the [OSL Alliance](index.md).

The coordinator makes the application process responsive, constructive, and consistent. The goal is **not to accept as many projects as possible**, but to build an Alliance of healthy, relevant projects with maintainers willing to collaborate with OSL and contribute to its mission.

**Applications and review discussions live in the [Alliance Requests GitHub repository](https://github.com/OpenScienceLabs/alliance-requests/issues).** The OSL website hosts the program description, [member-project directory](/projects/list/), and this coordinator guide.

## Desired profile

The coordinator should:

- Be deeply aligned with OSL's mission, values, and commitment to open-source collaboration.
- Exercise sound judgment about **software usefulness, project organization, maintenance, community health, and sustainability**, not just documentation checklists.
- Understand enough about open-source development to inspect source repositories, issues, pull requests, releases, tests, and documentation. They do not need expertise in every programming language or scientific field.
- Communicate clearly and respectfully, especially when giving critical feedback or declining an application.
- Be dependable, fair, organized, and willing to follow up; disclose conflicts of interest and ask for additional technical expertise when needed.
- Be comfortable using GitHub Issues, pull requests, and OSL's Discord channels, or willing to learn.

Previous experience maintaining open-source projects or reviewing project applications is helpful, but **not required** if the person is willing to learn and collaborate.

## Main responsibilities

### 1. Monitor new requests and keep reviews moving

Check new and outstanding [application issues](https://github.com/OpenScienceLabs/alliance-requests/issues) regularly. Make sure each request has a clear next step, a responsible reviewer, and timely communication with the applicant. Use repository labels and review workflows consistently.

**Service targets, not automatic deadlines:**

- **Within 3 working days:** Acknowledge a new application, check basic completeness, and explain the expected review process.
- **Within approximately 1 week:** Provide an initial substantive human assessment, identifying important strengths, blockers, and missing evidence.
- **Within 1–2 weeks after a complete application is ready for human review:** Aim to approve, decline with reasons, or communicate a specific pending decision and its next step.

These targets depend on volunteer capacity, project complexity, the need for specialist review, and applicant responsiveness. **The clock pauses while waiting for requested changes or evidence from the applicant.** If a review will take longer, post a short status update rather than leaving the issue unanswered.

### 2. Review quality, not just eligibility

Start with the automated preliminary report and the existing [reviewer guidance](https://github.com/OpenScienceLabs/alliance-requests/blob/main/docs/reviewer-guide.md) and [project-review skill](https://github.com/OpenScienceLabs/alliance-requests/blob/main/.agents/skills/project-review/SKILL.md). The bot is a screening aid; **it does not approve projects or replace a human assessment**.

Assess whether the project is a **credible, useful, responsibly maintained open-source project worth supporting under the OSL umbrella**. Look for evidence of:

- **Mission and value alignment:** A clear purpose and meaningful relevance to open science, research, education, or enabling open-source technology, together with welcoming and ethical community practices.
- **Real, usable work:** A functioning artifact or demonstrable core capability, rather than only an idea, placeholder repository, or unexamined code dump.
- **Understandable, maintainable code:** A coherent repository structure, readable implementation, suitable documentation, appropriate dependency management, and quality practices such as tests or CI where justified by the project's maturity and risk.
- **Healthy development practices:** An intelligible history of changes, responsive issue or contribution processes, honest status reporting, and a credible way to release, deploy, or use the software.
- **Responsible maintainers:** At least one reachable maintainer who understands the code, can support users and contributors, and has a realistic maintenance approach.
- **Community and legal foundations:** A valid open-source license, public Code of Conduct and reporting path, accessible development/contact channels, and no significant unresolved safety or rights concerns.
- **Reciprocal participation:** Maintainers understand that Alliance membership includes a project representative, monthly participation or updates, and meaningful contributions to the wider OSL community according to capacity.

Apply standards **proportionately**. A small, well-run project can be excellent. A mature stable project may have few recent commits without being abandoned. Do not require large teams, social-media popularity, a particular technology stack, commercial-grade processes, or Google Summer of Code project ideas to qualify.

**Meeting minimum checks does not guarantee acceptance.** When a project has weak substance, unclear value, poor maintenance, or little credible commitment to collaboration, describe the concern with evidence and request improvements or recommend declining it. Avoid unsupported subjective judgments; explain what would demonstrate readiness.

### Evaluating project relevance and significance

**Relevance is a reasoned judgment, not a popularity contest or a bot score.** Before completing a full technical review, the coordinator should be able to explain, with supporting evidence, why this project's work is useful to an identifiable audience and why it belongs in the OSL Alliance.

Ask six questions:

1. **Who needs it, and why?** Identify the actual users, research, education, public-interest, or open-source workflows involved. A broad mission statement is not enough; seek one concrete scenario.
2. **What works today?** Find a representative implemented use case, tutorial, demo, release, or reproducible example. Distinguish usable capabilities from plans and unsupported claims.
3. **How does it relate to existing tools?** Identify relevant alternatives or adjacent projects. Look for a credible reason for this approach: underserved users, accessibility, different domain requirements, better interoperability, educational purpose, maintenance, or measurable improvements. Novelty is not required; unexplained duplication is a reason to ask questions.
4. **What evidence supports its value?** Examples of genuine use, external feedback, contributions, integration into workflows, useful documentation, benchmarks, or a compelling demonstrable capability are all valid. Smaller or newer projects may have promising evidence without existing adoption. Stars, download counts, citations, and prestige are **not admission thresholds**.
5. **Is the work maintainable and accountable?** Inspect whether someone understands the architecture and can explain, operate, test, fix, and evolve the project's core functionality. Evaluate tests and quality processes against risk and maturity, rather than enforcing arbitrary coverage or activity thresholds.
6. **Why is joining OSL mutually valuable?** Confirm that maintainers understand the Alliance's shared responsibilities and can describe a realistic way to participate beyond simply seeking a logo, promotion, or GSoC opportunities.

For borderline cases, request an example addressing a real user problem, a short comparison with alternatives, or a maintainer walkthrough. Ask a subject-matter expert to review substantive scientific claims when necessary. A publication, citation, prestigious affiliation, or polished AI-generated description does **not** by itself demonstrate value or correctness.

Record a **short, evidence-backed significance assessment** in the application issue: intended audience and need; demonstrated use case; relationship to alternatives; strongest supporting evidence; remaining uncertainties; and human recommendation. Separate observations from maintainer claims and reviewer inferences. Do not assign an automatic numerical relevance score or make AI-generated findings determinative of membership.

These practices are adapted to OSL's broader, language-agnostic Alliance from the software significance and statement-of-need principles used by [JOSS](https://joss.readthedocs.io/en/latest/review_criteria.html), the research-workflow and quality focus of [pyOpenSci](https://www.pyopensci.org/software-peer-review/about/package-scope.html), and rOpenSci's [scope, overlap, and maintenance considerations](https://devguide.ropensci.org/softwarereview_policies.html). **OSL is not a journal or a certification body**; it does not require a software paper, scholarly citations, minimum adoption, a particular package ecosystem, or a fixed development age.

## Using the Alliance application bot

The [Alliance Requests repository](https://github.com/OpenScienceLabs/alliance-requests/issues) provides an **Affiliation bot** (the historical workflow name, still used for Alliance applications). The bot acknowledges new requests, gathers a limited sample of public repository evidence, and publishes an **AI-assisted preliminary project review**. It helps the coordinator prioritize questions and gaps; **it never approves or declines membership, closes the issue, or changes decision labels automatically**.

### 1. Read a new application and its automated report

1. Open the [application issues](https://github.com/OpenScienceLabs/alliance-requests/issues) and locate the newly submitted `type: affiliation-request` issue. Older issues titled `Incubation application:` may also be recognized.
2. The intake workflow normally applies `type: affiliation-request` and `status: needs-triage` where needed and posts an initial acknowledgment. Confirm the application has been detected and the [Affiliation bot workflow](https://github.com/OpenScienceLabs/alliance-requests/actions) completed.
3. Find the bot's preliminary review comment. Read its **summary**, strengths, priority concerns, and **Your follow-up checklist**. Expand **Detailed findings, evidence, and review scope** to inspect the twelve rubric areas, evidence links, scope limitations, and tasks reserved for human reviewers.
4. Compare the bot's observations against the actual application and repository. **Missing or inaccessible evidence means unknown, not necessarily a failed requirement**. A bot's `ready_for_human_review` assessment means there is enough evidence for a human to investigate, **not** that the project is ready to join OSL.
5. Move the issue to `status: in-review` when beginning the human assessment, removing an outdated conflicting status label. Leave a concise human comment identifying the next steps and any questions.

The preliminary report samples repository files and metadata, recent commit summaries, issues, releases, and CI. It **does not** independently run project software, inspect all source code, trace full development cycles, or validate scientific claims. The coordinator must make the deeper assessment described above, seeking specialist advice when appropriate.

### 2. Request a fresh bot review

To update the preliminary report after an applicant provides new evidence or changes their repository:

- **Using labels:** On an open, recognized application issue, add `status: needs-triage`. If it is already present, **remove it and then re-add it** to trigger a new preliminary evaluation. Ensure the issue carries `type: affiliation-request` or a recognized application title. Remove conflicting status labels as appropriate; the bot does not reconcile them for you.
- **Using GitHub Actions:** In the [Alliance Requests Actions tab](https://github.com/OpenScienceLabs/alliance-requests/actions), open **Affiliation bot → Run workflow**, select the repository's default branch, and enter the **issue number**. This is useful when you do not want to change status labels.

**Editing the application issue alone is not sufficient to rerun the AI review**: edits may trigger intake, but not a fresh preliminary evaluation. The bot refreshes its existing review comment rather than creating a second full report, and it adds a short notification linking to the updated assessment. Read the latest report before continuing with human evaluation.

If no new report appears, check the workflow run and its logs or summary. A missing `OPENAI_API_KEY`, provider or quota problem, malformed response, repository access failure, or permissions error can prevent a successful evaluation. A failed run leaves the previous public review in place, so **check the report date/revision** rather than assuming it is current. Ask a repository maintainer to resolve configuration or automation errors; do not paste secrets into issues or Discord.

### 3. Use labels consistently

Labels communicate *human workflow state*, not the AI's membership recommendation.

| Label | Coordinator action |
| --- | --- |
| `type: affiliation-request` | Identifies the application and enables intake/review routing. |
| `status: needs-triage` | Requests initial screening or explicitly triggers a fresh bot review when added. |
| `status: in-review` | Human reviewer is assessing project evidence and fit. |
| `status: needs-info` | Waiting for specific applicant answers or requested changes; post a clear checklist. |
| `status: approved` | Use **only after an authorized human approval** and decision comment. |
| `status: declined` | Use after an authorized human decision with respectful, specific reasons. |
| `status: paused` / `status: at-risk` | Used when an existing member's participation or maintenance requires follow-up. |
| `status: removed` / `status: reactivated` | Record authorized membership changes after the relevant process. |
| `decision: accepted` / `decision: declined` / `decision: deferred` | Record the corresponding **human decision**, not a bot finding. |
| `check: license`, `check: code-of-conduct`, `check: maintenance`, `check: links`, `check: security`, `check: metadata` | Flag concrete issues needing reviewer attention. |
| `priority: low`, `priority: medium`, `priority: high` | Help organize the review queue; priority is not a quality score. |

Other labels, including `check: acknowledgement`, `check: gsoc-readiness`, and `bot: stale`, are documented in the [repository's label reference](https://github.com/OpenScienceLabs/alliance-requests/blob/main/docs/labels.md). **GSoC readiness is separate from Alliance admission** and must not become an entry requirement.

Use **one appropriate active status** rather than accumulating contradictory labels. The bot may add routine intake labels but **does not choose final statuses or decisions**. Pair final status and decision labels with a human comment explaining the outcome and the next steps.

### 4. Handle applications awaiting responses

When requesting information, use `status: needs-info` and explain precisely what is missing, why it matters, and how to demonstrate a satisfactory change. After the applicant responds, move the issue back to review and request a new bot evaluation if refreshed public evidence would help.

The optional stale-reminder automation is **disabled by default** unless the repository enables it. When enabled, it may remind applicants after about **30 days** of inactivity on open issues with `type: affiliation-request` and `status: needs-info`; it adds `bot: stale` but **does not close applications**. Follow up with reasonable discretion rather than treating a bot reminder as grounds for automatic rejection.

### 5. Use maintenance automation for existing members

The separate **Maintenance** workflow supports manual project-health checks and reminders. Scheduled quarterly health checks are **opt-in** and require an enabled configuration and a populated project registry; do not assume they run automatically.

A health report checks signals such as repository reachability, license, Code of Conduct, links, and activity, but does not make membership decisions or remove directory entries. When concerns arise, use the available **maintenance-review, removal-review, or reactivation-request** issue types, contact maintainers, document the evidence, and allow an appropriate opportunity to respond.

For full operational details, consult the repository's [Bot Workflows](https://github.com/OpenScienceLabs/alliance-requests/blob/main/docs/bot-workflows.md), [Reviewer Guide](https://github.com/OpenScienceLabs/alliance-requests/blob/main/docs/reviewer-guide.md), and [Labels](https://github.com/OpenScienceLabs/alliance-requests/blob/main/docs/labels.md) documents. These remain the source of truth if automation details change.

### 3. Give helpful feedback and make a fair decision

Use the application issue as the durable record for substantive feedback and outcomes. Explain what the project already does well, distinguish **blocking requirements** from optional improvements, and link to specific evidence where possible.

Give maintainers a reasonable opportunity to answer questions or correct deficiencies. Do not repeatedly expand the requirements without a material reason. Where possible, invite another knowledgeable reviewer for unfamiliar technologies, scientific claims, sensitive concerns, or conflicts of interest.

Within the authority delegated by OSL leadership, the coordinator may **approve an eligible application**, request changes, or decline with a clear rationale. Escalate borderline, disputed, high-risk, or policy-exception cases to the Executive Director, consulting the Steering Council or relevant specialists when useful. The coordinator must not approve their own project without an appropriate non-conflicted review.

Record the decision and next steps in the issue. Do not imply that acceptance guarantees GSoC participation, funding, mentors, contributors, promotion, software certification, or OSL responsibility for maintaining the project.

### 4. Onboard accepted projects and maintain the directory

After approval:

1. Notify the maintainers and explain Alliance membership expectations and project independence.
2. Confirm a reachable **Alliance Maintainers Council representative**, contact channel, and willingness to join monthly coordination or provide updates.
3. Verify the project's name, description, canonical URL, maintainer details, and public contact link.
4. Add the project to the [Alliance directory](/projects/list/) on the OSL website through the normal pull-request process.
5. Point maintainers to relevant OSL communication channels and programs without promising specific opportunities.
6. Record the approval and publication links in the application issue.

Keep the public directory accurate when projects change names, links, maintainers, or status.

### 5. Support existing members and assess continued participation

Review the Alliance's health **approximately every three months**, using a lightweight approach rather than requiring elaborate new reports from every project. Check the directory, contact availability, project status, and participation updates; collaborate with the Alliance Maintainers Council to notice members who need support.

Distinguish **maintained-but-stable** projects from abandoned ones. A lack of recent commits alone is not evidence of inactivity. Consider whether maintainers remain reachable, the software is usable, and the project is fulfilling realistic commitments.

For significant concerns, contact the maintainers, explain the evidence and requested response, and use the [maintenance-review and reactivation workflows](https://github.com/OpenScienceLabs/alliance-requests/issues) where appropriate. Allow a reasonable opportunity to clarify, recover, or improve. Recommend pausing, removing, or reactivating membership when justified and authorized; coordinate updates to the website directory. Decisions should be documented and respectful, never based only on a bot score.

### 6. Coordinate improvements and report progress

Suggest clearer forms, better automated checks, review templates, and process improvements based on real applicant experience. Coordinate with the Executive Director, Steering Council, and Alliance representatives, primarily through OSL's Discord channels. Sensitive discussions need not be public, but application outcomes should be traceable in the appropriate GitHub issue.

Provide concise monthly updates on applications received, reviewed, approved, declined, awaiting applicant action, and taking longer than expected, as well as directory and membership-health changes. These updates support organizational coordination and OSL's annual report.

## Review workflow at a glance

1. **Intake:** Application submitted as a GitHub issue; bot performs preliminary screening.
2. **Triage:** Coordinator checks completeness, acknowledges the applicant, and assigns the next action.
3. **Human assessment:** Review project purpose, actual software, maintainability, community health, and Alliance fit.
4. **Feedback:** Ask focused questions or request improvements; recheck the evidence after updates.
5. **Decision:** Approve, decline, or escalate with reasons and a documented outcome.
6. **Onboarding:** Publish an approved project in the OSL directory and invite its maintainer representative into Alliance coordination.
7. **Follow-up:** Monitor participation and project health, and review concerns through the established maintenance process.

## Volunteer commitment and boundaries

This is a **volunteer role with flexible hours**. The coordinator should monitor the queue consistently and communicate temporary unavailability, but is not expected to provide instant responses or perform extensive remediation work on applicants' behalf. If requests exceed available capacity, notify the Executive Director early and seek additional reviewers.

The coordinator helps OSL make well-supported membership decisions; they do **not** take ownership of member projects, promise financial or program benefits, approve exceptions beyond delegated authority, or replace project maintainers' responsibilities. The Executive Director retains organizational oversight and can clarify or revise delegated responsibilities when necessary.

**Success means a responsive, rigorous, welcoming program and an Alliance of projects that genuinely benefit from and contribute to OSL—not a high approval count.**
