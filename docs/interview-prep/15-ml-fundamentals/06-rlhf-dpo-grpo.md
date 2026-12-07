# The Post-Training Stack — RLHF, DPO, GRPO

> **Level:** ADV · **Last verified:** 2026-12-07 · **Sources:** [InstructGPT](https://arxiv.org/abs/2203.02155), [DPO](https://arxiv.org/abs/2305.18290)

## The stack, in order

1. **Pretraining** — next-token prediction over trillions of tokens; the raw capability.
2. **SFT (supervised fine-tuning)** — demonstrations of *good behavior*; teaches format, tool use, instruction following. The workhorse of product fine-tunes (`05-ml-fundamentals/04-lora-math.md` is usually SFT via LoRA).
3. **Preference tuning** — learns from *choices* (A better than B), not demonstrations; where "helpful but not sycophantic" gets shaped.

## RLHF — the classic loop

Samples from the model, humans rank pairs, train a **reward model** on the rankings, then optimize the policy against the reward with PPO (plus a KL penalty to the reference so the model doesn't reward-hack into gibberish). The two-model setup (reward model + policy + reference) is the engineering complexity interviewers probe: reward hacking (policy exploits reward-model bugs — verbosity bias is the classic), training instability, serving cost of extra models.

## DPO — preference tuning without the RL

DPO's insight: the reward model is redundant — the preference data itself pins down an optimal policy directly (a closed-form reparameterization of the RLHF objective). Train on (prompt, chosen, rejected) with a classification-style loss against the reference model. No reward model, no PPO, no sampling loop — 1 GPU-class fine-tune instead of a small cluster. The trade: needs a reference model (memory × 2 in training) and is slightly less flexible than full RL for online/iterative setups.

## GRPO / RLVR — the 2026 frontier

**GRPO** (group relative policy optimization, the DeepSeek lineage): drop the value function — sample a *group* of responses per prompt, use the group's mean reward as the baseline, optimize relative advantage within the group. Cheaper than PPO, shines exactly when **RLVR** applies: tasks with *verifiable rewards* — code passes tests, math checks out, formats validate. The reward isn't a model's opinion; it's a test runner. That's why "improve reasoning on a small model" is now an RL problem, not a DPO problem (`09-fine-tuning-and-self-hosting/01-when-not-to-finetune.md`).

## The interview version

"Your chatbot says 'great question' constantly. Which stage do you fix?" → First diagnosis: is it *training* (the preference data rewards flattery — annotation guidelines rewarded agreeable responses) or *prompt* (a system prompt that doesn't say no to it)? If training: you can't unlearn it with prompts reliably — re-collect preference data with flattery penalized and DPO again. The senior move is naming the *data* as the fix: every preference artifact (chosen/rejected) is a product decision encoded as text, and sycophancy is the canonical example of a preference-dataset bug shipping to production.
