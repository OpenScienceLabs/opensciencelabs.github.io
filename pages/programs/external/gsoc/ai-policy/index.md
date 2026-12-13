---
title: "GSoC AI Policy"
description: "AI usage requirements for Google Summer of Code at Open Science Labs"
authors: ["OSL Team"]
template: single-sidebar.html
---

# AI Policy for Google Summer of Code

At Open Science Labs (OSL), Google Summer of Code (GSoC) is an opportunity to
learn, develop independent thinking, and become an active member of an
open-source community. AI can support those goals, but it must not replace the
learning, reasoning, communication, or responsibility of a contributor.

We value a person who understands a problem and can work with others to solve it
more than the amount of code or text they can produce.

## Scope and Project Policies

This policy applies to candidates and selected contributors across all GSoC
projects under the OSL umbrella, including work before selection. It establishes
minimum requirements, not optional recommendations.

Google's [official GSoC rules](https://summerofcode.withgoogle.com/rules) take
precedence. Sub-organizations may impose stricter AI restrictions, including a
complete prohibition. Follow both the OSL policy and the project's own policy.
If a use is unclear, ask the maintainers in the preferred community channel
before proceeding.

AI tools include chatbots, code completion assistants, generative writing tools,
and autonomous coding agents, regardless of whether they run locally or through
an external service.

## What Is Allowed?

Unless a project has stricter rules, you may use AI to support your own learning:
ask for explanations, explore concepts, understand error messages, compare
approaches, or locate relevant documentation. Verify the answers against the
software, its documentation, and other reliable sources.

Where the project's policy permits it, you may use AI to get feedback on your
own ideas and drafts, improve clarity, or assist with spelling, grammar, and
translation. You may also use AI to help organize and refine experience and
progress reports based on your own notes and actual work. Review the result
yourself and preserve your meaning, technical reasoning, and personal voice.

In line with Google's
[official GSoC FAQ](https://developers.google.com/open-source/gsoc/faq), write
your own GSoC proposal. Use AI for learning, feedback, and language assistance
where permitted, not to write the proposal or develop its technical plan for
you.

AI-generated or AI-modified code, tests, documentation, and other submitted
technical artifacts are allowed **only when the project explicitly permits that
use**. When permitted, use AI for bounded tasks such as boilerplate, refactoring,
or debugging after understanding the problem yourself. Define the intended
behavior and test coverage yourself. Own the design and implementation decisions,
especially for the core project logic.

## What Is Not Allowed?

We encourage you to think about why you are participating in GSoC. The program
is an opportunity to develop skills, explore ideas, build relationships, and
make meaningful contributions. Use AI in ways that help you become a more
capable and independent contributor, rather than in ways that take those
opportunities away from you.

Before submitting your work, ask yourself: What did I learn? Which decisions did
I make? Can I explain, verify, and improve this work myself? Does it reflect my
actual experience and understanding?

- Do not submit AI-generated work as a substitute for your own involvement.
  Copying and pasting generated code, reports, or other content without
  meaningful human review, critical thinking, or appropriate verification is
  not acceptable. When AI assistance is permitted, actively engage with the
  problem, question the output, refine it where needed, and test code
  thoroughly. Your work should reflect your own reasoning, experience, and
  decisions, regardless of how much assistance you received.
- Do not submit code, tests, explanations, or documentation you cannot
  independently explain, verify, and maintain.
- Do not use agents to automatically open issues or pull requests, post review
  comments, or communicate with the community on your behalf without human
  review and compliance with the project's rules.
- Do not generate large volumes of issues, PRs, audits, or feedback to demonstrate
  activity. Investigate real needs and agree on useful, focused work first.
- Do not fabricate experience, test results, references, citations, or
  contributions, or conceal AI use that must be disclosed.
- Do not bypass a project's restrictions, licensing obligations, or
  confidentiality requirements.

## Human Responsibility and Verification

You are responsible for everything you submit, irrespective of the tools used.
Before requesting review:

- Read the full diff and understand every change. Explain why it is necessary and
  how it fits the project's architecture and conventions.
- Verify the accuracy of claims, citations, APIs, dependencies, scientific
  assumptions, and examples. Run appropriate tests and checks and report their
  actual results.
- Remove irrelevant changes, unnecessary abstractions, redundant comments, and
  decorative elements inconsistent with project style.
- Check copyright, licensing, and attribution. If you cannot establish that an
  output can be contributed under the project's license, do not submit it.
- Never send credentials, private or restricted code, personal information,
  confidential reports, or unpublished research data to an AI tool without
  appropriate authorization and safeguards.

Passing automated checks does not replace understanding. You must be able to
explain and revise your contribution yourself when mentors or maintainers ask.

## Disclosure

Disclose permitted AI-generated or materially AI-modified work in the pull
request or other relevant submission. Identify the tool, the parts of the work
it assisted, and how you independently reviewed and verified the result.

For example:

> AI assistance: I used a coding assistant to suggest test cases for an agreed
> bug fix. I selected the cases, rewrote the tests to match the project's
> conventions, and ran the relevant test suite. All tests passed.

Do not report checks you did not perform. Ordinary spelling and grammar
corrections do not need disclosure under the OSL baseline, unless the project's
policy requires it. Disclose substantive translation of your own text and other
material assistance according to the project's format. Private learning that
does not generate submitted work does not require disclosure under the baseline.

Disclosure does not make a prohibited use acceptable.

## Responsibilities of Mentors and Organization Admins

Before participating, each sub-organization must publicly state its AI rules or
explicitly adopt this policy with any additional permissions or restrictions.
Link the applicable policy from its project ideas, contributor instructions, and
contribution guide. Make expectations and possible consequences clear before
assessing candidates.

Mentors and admins should assess actual understanding and contributions through
discussion, reproducible results, and review. Writing style, emojis, or automated
AI detector scores alone are not evidence of a violation. Do not delegate
selection or evaluation decisions to AI tools or share confidential candidate
materials without authorization.

If a concern arises, discuss the specific evidence privately, allow the
candidate or contributor to explain, and coordinate with OSL organization
admins. Unverified work may be returned for correction or declined. Serious or
repeated violations may lead to rejection during selection or affect program
evaluations, in accordance with published criteria and Google's rules. Provide
clear feedback and apply the same standards consistently.

Questions or concerns can be raised through the project's designated channel or
with OSL at <team@opensciencelabs.org>.

## Related Resources

- [Google's AI guidance for GSoC contributors](https://developers.google.com/open-source/gsoc/resources/ai_guidance)
- [GSoC Contributor Candidates Guide](../guides/candidates/index.md)
- [GSoC Mentors Guide](../guides/mentors/index.md)
- [GSoC Organization Admins Guide](../guides/organization-admins/index.md)
- [OSL Coding Tips](../../../guides/coding-tips/index.md)
