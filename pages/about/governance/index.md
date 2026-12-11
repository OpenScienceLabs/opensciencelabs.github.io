---
title: "Open Science Labs Governance"
date: 2025-02-11
authors: ["Ivan Ogasawara"]
tags: ["governance"]
template: single-sidebar.html
---

# Open Science Labs Governance

This page explains how Open Science Labs (OSL) organizes its leadership, makes decisions, coordinates its programs, and works with independent open-source projects. It describes **organizational governance**, not the internal governance of each project.

OSL uses a lightweight, community-informed structure: the **Steering Council** guides organizational priorities and provides oversight; the **Executive Director** leads day-to-day execution; and the **OSL Alliance Maintainers Council** brings participating project maintainers into OSL-wide collaboration. Responsibilities are delegated so decisions can be made close to the people doing the work, while important organizational matters receive appropriate oversight.

## Governance at a glance

```text
Open Science Labs
│
├── Steering Council — organizational direction and oversight
│     └── Executive Director — day-to-day leadership and coordination
│            ├── OSL programs, operations and volunteer teams
│            └── Alliance Maintainers Council — project representatives,
│                 shared initiatives and advice to OSL leadership
│
└── OSL Alliance member projects — independently governed by
     their own maintainers and communities
```

The diagram shows **coordination and accountability**, not ownership of Alliance projects. The Alliance Maintainers Council collaborates with the Executive Director and can raise recommendations directly to the Steering Council. The precise legal authority of OSL's officers and any governing body remains subject to applicable organizational documents and agreements; this public page does not independently create legal board seats or fiduciary powers.

## Roles and responsibilities

### Steering Council

The Steering Council provides collective guidance and organizational oversight. It helps OSL remain aligned with its mission, open-source values, community needs, and available resources.

Its responsibilities include:

- setting and reviewing the organization's priorities and long-term direction;
- reviewing major governance and policy changes, significant partnerships, and organizational risks;
- supporting the Executive Director with strategic decisions and resolving issues escalated from programs or the Alliance;
- reviewing the sustainability of OSL programs, including funding and volunteer capacity;
- delegating well-defined work to maintainers, working groups, or program coordinators, and checking progress without micromanaging implementation;
- supporting transparent, fair handling of conflicts of interest and sensitive governance concerns.

Steering Council membership is based on sustained contributions and organizational stewardship. See the current [OSL team](/about/team/) for members. Steering Council participation does not by itself establish a seat on any separately constituted legal board.

### Executive Director

The Executive Director is responsible for coordinating the organization's day-to-day work and putting agreed priorities into practice. **Ivan Ogasawara** serves as OSL's Executive Director and founder, and is listed on the [Steering Council](/about/team/).

In practice, the Executive Director:

- coordinates programs, maintainers, volunteers, and organizational operations;
- helps prioritize requests, assign owners, remove blockers, and follow up on decisions;
- represents OSL in routine community and external discussions within agreed authority;
- coordinates budgets, fundraising activity, and resource proposals with relevant organizational and fiscal stakeholders;
- keeps the Steering Council informed about significant progress, risks, commitments, and decisions;
- brings strategic, high-impact, disputed, or out-of-scope matters to the Steering Council rather than deciding them unilaterally.

The Executive Director may delegate operational work to program leads and contributors. Delegation should specify the task, its owner, any resource or access limits, and where progress will be reported. Authority to enter binding agreements or spend funds follows applicable approval processes and fiscal arrangements, not merely a title on this page.

### OSL Alliance and its Maintainers Council

The [OSL Alliance](/projects/alliance/) combines OSL's former affiliation and incubation programs. This change simplifies program administration and makes the relationship between OSL and member projects easier to understand. **The core project benefits and opportunities remain largely the same.** The main organizational addition is a more reciprocal contribution: OSL helps projects, and participating maintainers help OSL operate and grow.

Each Alliance project is expected to designate a representative who can take part in the **Alliance Maintainers Council**. Representatives may be project maintainers or another person authorized by their project team. The Council is a **collaborative and advisory body**, not an additional legal board and not the governing body of each member project.

The Maintainers Council helps to:

- identify shared challenges and priorities across member projects;
- review project membership requests and provide practical feedback when invited;
- mentor contributors, answer questions, and support OSL programs, including Google Summer of Code when eligible;
- improve shared infrastructure, websites, workflows, scripts, and automation;
- coordinate documentation, learning activities, events, and outreach;
- help OSL identify funding, sponsorship, partnerships, or other sustainability opportunities;
- suggest policy or program improvements to the Executive Director and Steering Council.

Contributions are **flexible and proportionate to project capacity**: maintainers are not expected to take part in every activity, nor is a financial contribution a condition of membership. The Council should work primarily through public, asynchronous discussion and tracked tasks, with meetings only when useful. OSL and representatives will develop lightweight ways to identify responsible contacts, acknowledge completed work, and notice participation difficulties. Any material change to expectations should be communicated with reasonable time to adapt.

Council representation creates a channel for participation and advice. It **does not automatically confer** voting rights on OSL's Steering Council or legal governing board, control over OSL funds, or authority to bind OSL to commitments.

### Member-project autonomy

Each Alliance project remains responsible for its own:

- technical roadmap, architectural decisions, releases, and repositories;
- contributors, maintainers, internal decision-making, and community conduct;
- licenses, documentation, security responses, and project sustainability.

OSL does not acquire ownership or routine maintenance responsibility merely because a project joins the Alliance. Shared OSL policies apply to access to OSL programs, resources, and official representation, while project-specific technical decisions stay with the project's maintainers. Any different hosting, financial, or governance arrangement requires a separate explicit agreement.

## How decisions and work move through OSL

The default is to **discuss openly, identify an owner, make the smallest appropriate decision, and record the outcome**. We favor consensus and practical collaboration over formal procedures for every task. An absence of objections is not authorization for financial, legal, or other reserved decisions.

| Matter | Typical lead | Consultation or approval |
| --- | --- | --- |
| Routine tasks, documentation, tooling, event logistics and approved program work | Assigned maintainer, volunteer, or program coordinator | Coordinate with the Executive Director or relevant program lead when resources or shared systems are involved. |
| Cross-project collaboration or Alliance-wide recommendations | Alliance Maintainers Council representative(s) | Discuss with affected projects; bring organizational requests to the Executive Director. |
| Alliance membership and project-list changes | Designated reviewers or program coordinators | Apply the published [Alliance criteria](/projects/alliance/); escalate disputed or exceptional cases. |
| Organization-wide operational priorities and delivery | Executive Director | Consult the Steering Council when there are major impacts, conflicting priorities, or additional commitments. |
| Major policy, governance, strategic direction or material organizational risk | Steering Council | Consult the Executive Director, affected groups, and relevant authorized legal or financial stakeholders. |
| Project-level technical decisions and releases | Each independent project's maintainers | Follow that project's own governance; OSL intervenes only in matters involving OSL's resources, policies, or agreements. |

### Standard workflow

1. **Raise the matter.** Open an issue, discussion, or proposal in the relevant OSL repository or community channel. Describe the problem, intended outcome, affected people, and any resources needed.
2. **Find the responsible group.** A project-specific matter goes to project maintainers; routine organizational work goes to the responsible program or Executive Director; shared Alliance work goes to Council representatives; major organization-wide decisions go to the Steering Council.
3. **Consult affected people.** Ask for feedback from maintainers, contributors, coordinators, and partners who will be affected. Prefer asynchronous public discussion unless privacy or safety requires otherwise.
4. **Decide and assign ownership.** Seek consensus where practical. The person or group with delegated authority records the decision, its rationale, the responsible owner, and any next steps. Escalate unresolved or out-of-scope matters.
5. **Implement and report back.** Track the work using existing issues, pull requests, discussions, or program notes. Share significant updates and close the loop with affected people.
6. **Review when needed.** Revisit workflows and decisions when new evidence, community feedback, or capacity constraints justify a change. Give reasonable notice and adaptation time for substantial policy changes.

### Escalation and disagreement

- Start with the maintainer or program lead responsible for the work.
- For shared Alliance work or disputes across member projects, seek help from the Alliance Maintainers Council and Executive Director.
- Refer organization-wide conflicts, unresolved governance matters, and major policy or resource questions to the Steering Council.
- Handle conduct and safety reports through the [OSL Code of Conduct](/about/coc/) and its reporting process rather than requiring public disclosure of sensitive information.

People involved in a decision should disclose relevant conflicts of interest and, where appropriate, step back from deciding matters that directly benefit themselves or their organizations. If an issue concerns a decision-maker, it should be reviewed by other appropriate people without the conflict.

## Communication, records, and accountability

OSL aims to keep its governance understandable **without creating a large administrative structure**:

- **Public by default:** Use repository issues, pull requests, discussions, and public documentation for routine proposals and decisions when practical.
- **Clear owners:** Record who is responsible for an agreed task or initiative, what outcome is expected, and where updates will appear.
- **Proportionate reporting:** Program leads and Alliance representatives share concise progress updates when there is meaningful work or a decision to review, rather than producing reports for their own sake.
- **Private when necessary:** Protect personal information, confidential agreements, security reports, and sensitive conduct matters.
- **Continuous improvement:** Adjust working practices in response to feedback, while communicating significant changes before they take effect and allowing reasonable transitions.

The Steering Council and Executive Director may invite working groups or temporary coordinators for specific needs (for example, infrastructure, mentoring, event coordination, or fundraising). These groups operate within an agreed scope and report back to their designated lead; they do not become permanent governance layers by default.

## Where to participate

- [OSL team and Steering Council](/about/team/) — current people and roles.
- [OSL Alliance](/projects/alliance/) — program overview and reciprocal responsibilities.
- [Alliance projects](/projects/list/) — participating projects.
- [Alliance requests](https://github.com/OpenScienceLabs/alliance-requests) — request project membership.
- [OSL community](https://opensciencelabs.org/discord) — community conversations.
- [OSL Code of Conduct](/about/coc/) — community expectations and reporting.
- [Website repository](https://github.com/OpenScienceLabs/opensciencelabs.github.io) — propose improvements to public documentation.

## Document maintenance

This is a living description of OSL's organizational workflow. Proposed improvements can be discussed and reviewed through the [website repository](https://github.com/OpenScienceLabs/opensciencelabs.github.io). Significant governance changes should be reviewed with the Steering Council and communicated to affected maintainers before implementation. Any applicable bylaws, fiscal-hosting terms, or signed agreements take precedence over this explanatory page.

This document is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
