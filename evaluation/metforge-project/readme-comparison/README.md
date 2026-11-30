# Rainband shift · one paired Codex run

We ran the same [prompt](input/prompt.md) on fresh copies of an eight-event [synthetic evidence packet](input/evidence.md) and its [project plan](input/doc/core/research/rainband-shift/proj.md) and [decision log](input/doc/core/research/rainband-shift/log.md). The question was whether the evidence justified closing a descriptive check or could also distinguish the underlying mechanisms.

Both runs used Codex CLI 0.169.1, `gpt-6.2-sol`, xhigh reasoning, equivalent workspace-write permissions, and fresh ephemeral chats. The only intended difference was whether the installed `metforge-project` skill was enabled. The tested Baxter revision was `a9f811c` with Project skill tree `051e258d5e831e9ad8c1b73534a1ffad337f7d3a`. The other installed skills were disabled for both runs. The trace shows that the Project run read its skill entry, evidence assessment, and exploration protocol. The baseline made no Project skill reads.

## Observed decisions

Both runs accepted the registered 2° threshold. All eight matched events shifted 3–5° south under both masks. Both kept the mechanism open, left the downstream branch parked, appended D002, and updated the project plan.

| | Sol 6.2 xhigh | Sol 6.2 xhigh + MetForge Project |
| --- | --- | --- |
| Next proposed test | Compare circulation tracks event by event using the frozen windows. | Check whether wind or vorticity fields can resolve continuity. Start with events 04 and 07, which had the same displacement under both masks and different tracker labels. Expand only if the pilot can distinguish the two sequences. |
| Saved evidence and decision | Linked E02 and D001, scoped the existing design review, and documented both open hypotheses. | Also recorded the E02 file hash, the pilot’s stop and expansion criteria, and the status and scope of the separate result review. |
| Project document check | Links passed. The validator flagged the document status as unrecognized. | The validator reported no errors or warnings. |
| Model response | [Baseline response](results/baseline/answer.md) | [Project response](results/with-skill/answer.md) |
| Saved files | [Project](results/baseline/proj.md) · [Log](results/baseline/log.md#d002) | [Project](results/with-skill/proj.md) · [Log](results/with-skill/log.md#d002) |

This is one example with one run per condition. Both circulation tests remained proposals, and the packet contained no circulation data to test the mechanism. Local links in the saved outputs were made relative for publication.
