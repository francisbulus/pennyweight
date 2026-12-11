## Pennyweight

**pen·ny·weight** /ˈpɛn.iˌweɪt/ *noun* (abbr. **dwt**)
A unit of mass in the troy system, equal to 24 grains or 1/20 of a troy ounce (about 1.555 grams). Used for precious metals.

A penny for your thoughts, or weights.

## What this is

An inference engine that I'm building to measure, understand and experiment with the cost of running models.

## Why I'm building it

As intelligence becomes commoditised, there is still the question of how cheaply and on what hardware we can deliver it. I assume that there is some difference between what it costs us to run models today and what it actually needs to cost.

I want to understand how large that difference (if any) is, what it is made up of, and whether something meaningful can be done about it. There's only so far I can get by reasoning alone about how these systems should behave.

## The question

Given a model, a piece of hardware and a workload, how much of the cost of inference is unavoidable, and how much is a consequence of how we've chosen to run the model?

## What I measure

I don't know yet which units are the right ones for this. The usual ones might be enough, or they might hide the part I care about (theoretical floor vs. what it actually costs to run). For now, I'll start with tokens per second for a single request and for the whole batch, dollars per million tokens, and joules per token, and see.
