# Infrastructure intake

This candidate ledger does not start a goal or authorize execution.

<!-- mech-infra-tasks:start -->
```yaml
schema_version: '1.0.0'
tasks:
  - task_id: cofactor-causal-graphs
    summary: Native evidence-backed microbial causal graphs
    status: open
    issue_url: https://github.com/CultureBotAI/CofactorMech/issues/21
    disposition: Implementing native schema, semantic validation, history-writer coverage and catalogue rendering for the user-authorized causal-graph curation branch.
  - task_id: history-recipe-argument-boundaries
    summary: Preserve quoted arguments through just new-history
    status: open
    issue_url: https://github.com/CultureBotAI/CofactorMech/issues/22
    disposition: Replace shell interpolation with positional forwarding; verify literal summaries and details in a subprocess regression and fresh-process mutation check.
```
<!-- mech-infra-tasks:end -->

Component deferrals and prerequisites are recorded in workflow/mech-template.json.
This intake records the direct user-authorized graph task; it does not activate
or change a supervisor cycle. The inert workflow candidate remains a separate
adoption surface.
