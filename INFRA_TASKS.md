# Infrastructure intake

This candidate ledger does not start a goal or authorize execution.

<!-- mech-infra-tasks:start -->
```yaml
schema_version: '1.0.0'
tasks:
  - task_id: cofactor-causal-graphs
    summary: Native evidence-backed microbial causal graphs
    status: resolved
    issue_url: https://github.com/CultureBotAI/CofactorMech/issues/21
    disposition: PR 23 implements native graph validation, history-writer support and catalogue rendering. Scoped graph evidence covers 116 records. The scientific closeout documents six gaps.
  - task_id: history-recipe-argument-boundaries
    summary: Preserve quoted arguments through just new-history
    status: resolved
    issue_url: https://github.com/CultureBotAI/CofactorMech/issues/22
    disposition: PR 23 forwards positional arguments through the history recipe. A subprocess regression checks exact argument boundaries and fails against the original recipe.
```
<!-- mech-infra-tasks:end -->

Component deferrals and prerequisites are recorded in workflow/mech-template.json.
This intake records the direct user-authorized graph task; it does not activate
or change a supervisor cycle. The inert workflow candidate remains a separate
adoption surface.
