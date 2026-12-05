# 4. Transfer, Adaptation and Retention

Define target exposure and evaluate both new and old capabilities.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to define target exposure and evaluate both new and old capabilities.

## The idea

Transfer experiments need a precise account of what crossed from source to target: weights, representations, action adapters, demonstrations, calibration or a learning procedure. Names such as zero-shot and few-shot are incomplete without that account.

Compare source-only, target-only and adapted candidates under a declared target budget. Include engineering effort that changes the interface. Re-evaluate source behavior to reveal forgetting. A collection of successful target demonstrations does not establish broad transfer unless the chosen conditions and failures are also visible.

## Work it through

A target adapter gets five measurements before evaluation. A competitor is tested without those measurements. The difference combines adaptation information with algorithm choice; a matched-exposure comparison is needed to isolate the latter.

## Your task

Run the transfer lab and design a source/target/held-out matrix with frozen and adapted candidates. Add a changed-camera condition and a changed-dynamics condition. State why their remedies might differ. Relate your protocol to Octo or OpenVLA without claiming a reproduction.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/transfer.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Check your understanding

What does a source-retention test add?

**Suggested answer.** It distinguishes target gains from retained reusable capability and exposes tradeoffs or forgetting that target-only reporting misses.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
