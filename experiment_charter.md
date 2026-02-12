# Causal Product Rollout Engine: Experiment Charter

## 1) Product Change
- **Feature**: Reposition the Instagram Search icon in the bottom navigation.
- **Goal**: Determine whether the UI change creates meaningful search behavior lift without harming user health metrics.

## 2) Causal Question
- **Question**: What is the causal effect of Search icon repositioning on search initiation behavior?
- **Primary estimand**: Average Treatment Effect (ATE) on search initiation rate per user-day.

## 3) Hypothesis
- **H1**: Treatment increases search initiation rate per user-day.
- **Practical value threshold (MDE target)**: At least **+1.0% relative lift**.

## 4) Unit and Randomization
- **Unit of analysis**: User.
- **Randomization**: User-level assignment to control vs treatment.
- **Split**: 50/50.
- **Duration**: 14 days.
- **Eligibility**: Active users with at least 1 session in the past 7 days.
- **Analysis principle**: Intent-to-Treat (analyze by assigned arm).

## 5) Metrics
- **Primary metric**: Search initiation rate per user-day.
  - Definition: `search_starts / active_user_days`.
- **Guardrail 1**: 7-day retention.
- **Guardrail 2**: Accidental search-tap rate.
  - Definition: Search tap followed by back/exit within 3 seconds.

## 6) Decision Thresholds
- **Primary pass**: >= +1.0% relative lift on primary metric.
- **Guardrail retention limit**: No worse than **-0.2 percentage points**.
- **Guardrail accidental taps limit**: No worse than **+0.3 percentage points**.
- **Significance**: Primary effect should be statistically significant at pre-registered alpha.

## 7) Key Risk and Mitigation
- **Risk**: Search behavior is episodic, which can dilute average effect and increase variance.
- **Mitigation**:
  - Use 14-day window to reduce temporal noise.
  - Pre-register segment-level analysis for high-search vs casual-search users.

## 8) Out of Scope
- No post-hoc metric switching.
- No post-treatment segment definitions.
- No rollout decision based on primary metric alone.
