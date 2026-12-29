---
title: Conditional booking questions
source_url: https://cal.com/docs/features/conditional-booking-questions
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.973326Z'
content_hash: 226ee0730dcb2eeb2b884e7ec0a129fd0fff75aa7c2ae25727c75747a21ea225
breadcrumbs: []
parent: null
order: 519
license: null
---

# Conditional booking questions

> Show follow-up questions on a booking form based on a booker's answers.

Use conditional follow-up questions to ask for details only when they’re relevant. For example, ask
“Who referred you?” only when the booker selects **Referral** for “How did you hear about us?”

Follow-ups are available on team event types, including event types assigned from a team, and on
personal event types of organization members.

## Add a follow-up question

**1. Open the booking form**

In **Links**, open the event type you want to edit and select **Booking form**.

**2. Choose the question the follow-up depends on**

Add or find a visible multiple-choice or checkbox question. Under that question, click
**Add follow-up to** followed by the question’s label.

**3. Choose which answers show the follow-up**

Select at least one answer in the dialog. Any of the selected answers can show the follow-up.
For a single checkbox, choose **Checked** or **Unchecked**. A checkbox the booker leaves
untouched counts as unchecked.

**4. Add and save the question**

Set the follow-up’s type and label, click **Add**, then click **Save** on the event type. The
follow-up appears under the question it depends on, with a label showing when it appears.

![Booking form editor with Who referred you? nested under How did you hear about us? and marked If Referral](https://mintcdn.com/calcom/khVy_x-IeNWMcAMY/images/conditional-booking-questions/booking-form-follow-up.png?fit=max\&auto=format\&n=khVy_x-IeNWMcAMY\&q=85\&s=91b6e03eab58ad3acc26a8b0a3d8ee90)

To make an existing custom question conditional, edit it and select **Only when…** under
**Show this question**, then pick a question and its matching answers. Choose **Always** to remove
the rule. A required follow-up is required only while it’s visible. If the booker changes their
answer and hides the follow-up, its answer is omitted from the booking.

## Change the question a follow-up depends on

* **Move the question.** Its follow-ups move with it. You can reorder a follow-up among other
  follow-ups of the same question.
* **Rename an answer.** The rule follows the renamed answer.
* **Remove or replace an answer.** The rule keeps any remaining matching answers. If none remain,
  the editor warns you before saving that the follow-up will be shown to every booker. The same
  warning appears if you change the question to a type that can’t be used in a rule.
* **Hide or delete the question.** The editor asks for confirmation. **Hide this question only**
  and **Delete this question only** keep the direct follow-ups and remove their conditions. When
  deleting, you can also choose **Delete with follow-ups** to remove the question and all of its
  follow-ups.
