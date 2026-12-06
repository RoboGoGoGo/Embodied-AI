# 8. Measuring Robot Learning

Read success rates and distinguish pooled from condition-level results.

**Course:** Embodied AI Basics. **Format:** Illustrated reading.

## What you will learn

By the end, you should be able to read success rates and distinguish pooled from condition-level results.

## The idea

Evaluation connects a claim to evidence. Before looking at outcomes, define the task, exact policy or program, conditions, attempt budget and success rule. A well-produced video of one successful attempt cannot establish how often the system succeeds.

![Matched workcell scenes vary object position, clutter and illumination. Evaluation should report which conditions were tested.](../../assets/basics/08-evaluation-conditions.webp)

*Matched workcell scenes vary object position, clutter and illumination. Evaluation should report which conditions were tested. AI-generated illustration.*

A result depends on the conditions under which it was obtained. The same robot can behave differently with new object positions, lighting, surfaces or instructions. Reporting only an average can hide a condition in which performance is poor.

Separate the data used to develop a candidate from the data used to evaluate it. If a developer repeatedly changes the policy after inspecting the test outcomes, that test has become part of development. Also distinguish repeated attempts with one checkpoint from independent training runs: they answer different questions.

Failures are useful evidence. Record their category, such as wrong target, failed grasp, collision or unavailable reset, rather than retaining only attractive successes.

## Work it through

Consider these invented counts: four successes in four familiar-condition attempts, and one success in four changed-condition attempts. The pooled rate is 5 ÷ 8 = 62.5%. The condition-level rates, 100% and 25%, reveal a difference that the pooled number hides.

For a separate example, schedule ten attempts: six succeed, two fail the task and two cannot reset. Under an all-scheduled-attempts protocol, report 6/10 and list the reset errors separately. Excluding them produces a different statistic and needs an explicit explanation.

## Think it through

Write a two-row results table for familiar and changed lighting. Include the number of scheduled attempts, successes and unavailable observations. Explain which comparison the table supports.

## Check your understanding

If one attempt succeeds, can you say the policy is reliable?

**Suggested answer.** You can report that attempt’s success. Reliability needs repeated, relevant evaluation with disclosed conditions and uncertainty.

## Explain it in your own words

Explain a success-rate numerator, denominator and one way an aggregate can mislead.

## Optional deeper reading

[Original extended notes](../../chapters/08-measuring-robot-learning.md) expand the discussion. This lesson’s explanation and questions stand on their own.
