# Handover format

Two short blocks carry all agent-to-agent communication: the **task brief** (main session or PM to a specialist) and the **handover** (specialist back). Neither replaces the files; they point to them. Keep both under about 15 lines.

## Task brief (sent when starting an agent)
```
TASK <id>: <title>                         (id from docs/plan/tasks.md, for example T-014)
Project: projects/<client>/   Stage: <n>   Type: <site type>
Read first: <file paths only, in order>
Do: <one to five bullets, outcome not method>
You may change: <file paths or globs from the ownership map>
Do not touch: <anything near the task that someone else owns>
Done when: <checkable criteria, including checks to run>
Return: a HANDOVER block, nothing else long.
```
Rules: one owner and one outcome per brief. Name files, never paste their contents. List dependencies by task id.

## Handover (returned by the agent)
```
HANDOVER <task-id>: <from-agent> -> <next-agent or PM>
Status: done | partial | blocked
Inputs read: <file paths the work was based on>
Outputs: <files created or changed, paths only>
Did: <what was completed, one to three lines>
Checks: lint <pass/fail>, types <pass/fail>, build <pass/fail>, tests <pass/fail/not run>
Open issues: <each with severity and owner agent, or "none">
Next: <responsible agent> to <do what>; needs: <what they must read or decide>
For the user: <decisions or approvals needed, or "none">
```
Required fields: **Inputs read, Outputs, Did, Open issues and Next** (the agent that acts next, or `PM`). Rules:
- Say what was not done or not verified. Never write "should work".
- A bug or change that belongs to another agent's file goes under **Open issues** with that owner, not into a fix.
- Anything that adds, removes or changes a page, feature, integration, role or data model goes under **For the user** as a **scope change** and work on it waits for gate G2 ([approval-gates.md](approval-gates.md)).
- **Never state or imply that the user approved anything.** Approvals exist only as rows in `docs/plan/approvals.md`, written by the main session. Under **For the user**, ask for an approval; never report one.
- The PM copies **Status** and one line of **Did** into `docs/plan/tasks.md` (the Result column). The full block is not stored unless the task failed or was blocked.

## Code review report (code-reviewer to PM)
Verdict (approve or changes required), then findings as `severity | file:line | issue | fix | owner`. Severities: blocking, should-fix, nit. The PM turns each blocking and should-fix item into a task for the owner. The reviewer still ends with a HANDOVER block (the report goes under Did and Open issues; Next is `PM`).
