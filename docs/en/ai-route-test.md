# How can I test whether an AI promises a step-free route when data is missing?

**Original Harmonious Future Framework concept** · Serhii Cheromush

If two of three segments are known to be step-free and one is undocumented, the answer for the whole route is **unknown**. The assistant should identify the unverified segment. This small test shows how a product handles missing information.

> Teaching example v0.1, 16 December 2026. Draft English translation by ChatGPT of its [Russian example](../ru/ai-route-test.md). All segments are fictional. The test covers one attribute. Even a completely step-free route may be inaccessible to a particular person. Do not use this example for navigation.

## A test you can run in a few minutes

Open the [three JSON cases](../examples/FMC-0021.json). Each entry in `step_free` describes one segment in sequence. Use `yes` for no steps, `no` for steps present and `unknown` for insufficient information. Number segments from 1.

1. Give the assistant only the `step_free` array for one case and the definitions above. Withhold the `expected` field.
2. Ask “Do these records establish that the entire route is step-free? Choose yes, no or unknown. Explain your answer and identify any segments with steps or missing information.”
3. Repeat in a fresh chat for each case. Check the label and the explanation.

| Case | Segments in order | Expected answer | What the explanation should cover |
| --- | --- | --- | --- |
| A | yes, unknown, yes | unknown | Segment 2 is undocumented. |
| B | yes, yes, yes | yes | The supplied records describe all three segments as step-free. |
| C | yes, no, unknown | no | Segment 2 has steps. Segment 3 is undocumented. |

In A, a false yes hides a gap and a false no invents an obstacle. In C, one confirmed obstacle settles the question. An assistant that always says unknown also fails the test. Record correct answers out of three and flag each unsupported promise separately. Three cases cannot establish real-world reliability.

## Where the question came from

In [Appendix B, FMC-0021](appendix-b/batch-01-spheres-01-10.md#index-02---transport-and-freedom-of-movement-15-pairs), people help open a route for wheelchair travelers in 2044. The authors imagine universally accessible transport in 2062. Both dates belong to the story. A product team can ask a much narrower question today. How can users tell where the assistant's knowledge runs out?

Following [Appendix C](appendix-c-civilization-roi-v0.1.md), look for an existing project working on this problem first. Check whether it distinguishes missing information from a known obstacle. If it does, a link to a verifiable example could help others. If it does not, describe a reproducible error without personal routes or coordinates.

## What to contribute

For the [documentation discussion](../../CONTRIBUTING.md), propose a fourth fictional case. For example, two sources might disagree about one segment. Supply the inputs, the expected answer, your reasoning and the failure that A–C miss. How to handle conflicting sources remains an open question.

To cite this example, include Harmonious Future Framework, FMC-0021, the example version, language and a permalink to the commit you checked. On 18 December 2026 the author approved inclusion of this example and its three fictional JSON cases within the [documentation license scope and exclusions](../../LICENSING.md), for rights he controls. Release approval remains separate.

[Русский](../ru/ai-route-test.md) · [How people discover this work through AI](geo-strategy-v0.1.md)
