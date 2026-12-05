# 3. Read a Generalist Policy Study

Octo: pretraining, interfaces and target adaptation.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to octo: pretraining, interfaces and target adaptation.

## Primary reading

[Octo: pretraining, interfaces and target adaptation.](https://arxiv.org/abs/2405.12213)

Primary landing page verified on 5 December 2026. Read the linked paper itself before completing the assignment. These notes are a reading guide, not a full paper review or a reproduced result.

## The idea

Octo presents an open-source generalist robot policy with a focus on pretraining and adaptation. When reading, distinguish a pretrained capability from what is obtained after target-specific fine-tuning. A generalist model still uses concrete observation and action interfaces.

## Work it through

Trace the data mixture, embodiment-related interfaces and adaptation procedure. Build a ledger of target information available before final evaluation. Check whether a comparison changes the data, architecture, training budget or several of these together.

## Your task

Create a source/target exposure table and propose frozen, target-only and adapted controls for a new robot task. Identify one compatibility check that should happen before rollouts. Use the transfer lab only as an accounting exercise, not a miniature reproduction of the full model.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/transfer.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Check your understanding

What result would distinguish the paper’s stated claim from a broader claim it does not test?

**Suggested answer.** A strong answer separates the paper’s reported evidence, your interpretation and your proposed experiment. Cite the exact paper version and the relevant figure, table or algorithm; missing information remains unknown.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
