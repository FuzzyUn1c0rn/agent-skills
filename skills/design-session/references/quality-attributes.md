# Check quality attributes

Select only constraints that could change a choice or acceptance outcome.
Describe the situation, workload or failure, affected actor and observable
requirement. Use known commitments and available measurements. Label estimates
and provisional targets so they can be checked later.

| Signal | Decision to explore |
| --- | --- |
| Delays, large inputs or bursts | Identify the point where waiting changes the experience. Consider progress, cancellation, capacity and cost under representative load. |
| Unreliable dependencies or offline use | Establish what can continue, what must be preserved, and how someone learns whether recovery succeeded. |
| Shared or sensitive information | Identify who can see or change it, what persists, when access expires and what happens to existing copies. |
| Different devices, abilities or input methods | Check whether essential actions and feedback remain usable when one input or feedback channel is unavailable. |
| Existing consumers or saved state | Determine which formats, versions and workflows must continue working and what users experience during a transition. |
| Operational support and maintenance | Establish how operators can diagnose a failure, what evidence they need and which changes must be possible independently. |

When qualities compete, make the trade-off concrete. For example, faster
responses from cached data may be acceptable on a dashboard while a final
confirmation requires current data. Identify where the guarantee changes.
Keep structural implementation choices open until the behavior requires one.
