---
type: concept
title: Business Measurement Interview
description: >
  A two-part elicitation interview that surfaces how a role is measured
  before asking for measurement specifics, debriefed immediately into
  candidate dimensional sketches.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 18"
---

Dimensional requirements are elicited in small sessions — individually
or in very small groups, no more than one or two team members present,
the lead modeler attending all of them — and each session runs in two
parts. First, get the interviewee talking about their role and how they
or their managers measure it, then repeat the explanation back in your
own words and ask "is that right?" — a Columbo-style confirmation that
productively surfaces both agreement and misunderstanding. Second, shift
explicitly to measurement specifics, without avoiding words like
"measurement" and "dimension": they have ordinary business meaning and
euphemisms lose detail.

The governing discipline is that your job is to learn, not to impress.
Showing off domain knowledge causes interviewees to omit details "you
must already know," and withholding basic questions creates gaps. A
single interviewee can often supply up to four measurement perspectives:
what information they consume from others, what they produce, what they
provide to others, and what they report to their managers.

Close by confirming next steps and leaving the door open for follow-up,
then debrief immediately: summarize processes, measurements, and grain
learned, and sketch sample dimensional designs. The sketches are
expected to change, but they surface major choices early — such as
dimension grouping — while the conversation is still fresh. Source-system
interviews run interspersed with business interviews rather than left to
the end, since what source data actually exists determines what
measurement is implementable; that mapping is the bridge from
elicitation to the [four-step elicitation
method](dimensional-modeling-four-step-elicitation.md).
