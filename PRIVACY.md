# Verdict Ledger — Privacy Policy

**Publisher:** Christian Rubin, mosaic⁹
**Effective:** December 21, 2026

Verdict Ledger is an Atlassian Forge app for Jira. This policy describes what the app accesses and what it does with that access.

## What the app accesses

When you open Verdict Ledger on a Jira issue, the app reads that issue only: its key, summary, description, status, assignee display name, priority, labels, due date, and comment count. It uses the Forge scopes `read:jira-work` and `write:jira-work`.

## What the app does

- It analyzes the open issue with deterministic, in-app checks and shows a verdict, an evidence ledger, a falsifier, and a confidence score in the issue panel.
- It writes to Jira only when you click **Post verdict as issue comment**. That action posts the verdict as a comment on the same issue. The app makes no other changes to your Jira data.
- Text you paste into the claim tester is analyzed in the same way and is not saved.

## What the app does not do

- It does not collect, store, sell, or share personal data.
- It does not send issue content to any external server, analytics service, or AI model. There are no external network calls and no LLM calls.
- It does not use cookies, tracking, or advertising.
- It does not retain issue data after the panel request completes. The only lasting record the app can create is the comment you explicitly ask it to post, which lives in your own Jira site under your control.

## Data control

Because Verdict Ledger stores nothing outside your Jira site, there is no separate data to export or delete. Removing the app from your site ends its access. Comments it posted at your request remain in Jira and can be edited or deleted by your site's users and administrators.

## Changes

If this policy changes, the updated version will be published at this page with a new effective date.

## Contact

Questions about this policy: open an issue in this repository.
