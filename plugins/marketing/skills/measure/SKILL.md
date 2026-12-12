---
name: measure
description: Measure the effect of applied marketing actions by comparing baseline vs current metrics from Stripe, Shopify or analytics, per plan line, and recommend keep, iterate or roll back. Use when the user runs /marketing:measure or asks whether the changes worked.
argument-hint: "[action IDs]"
---

# /marketing:measure

Reply in the user's language.

1. Read `.marketing/MARKETING_PLAN.md` (baseline and metric per action) and `.marketing/log.md` (when each action went live).
2. For each applied action, pull its metric for comparable windows before and after go-live (same length, same weekday mix), from the providers (Stripe: conversion of checkout sessions, plan mix, MRR, trial→paid, churn; Shopify: orders, AOV, conversion) or from analytics. If no data source is available, ask the user for the numbers.
   For design actions, compare the redesigned page: visit → next step, visit → purchase, CTA click rate, bounce rate and Core Web Vitals. If an A/B test ran, use its result.
3. Report per action: before, after, change, sample size, and a plain verdict:
   - **keep**: clear improvement with enough volume;
   - **iterate**: inconclusive or small sample; say how much longer to wait or what variant to try;
   - **roll back**: worse, or complaints or refunds went up; give the rollback steps from the log.
   Don't claim significance with tiny samples. Say when the data is too thin.
4. Write `.marketing/results.md` and propose the next cycle (`/marketing:plan` with the learnings).
