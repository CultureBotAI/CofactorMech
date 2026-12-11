set shell := ["bash", "-euo", "pipefail", "-c"]

default:
    @just --list

check: lint validate audit-seed test

lint:
    uv run --locked ruff check src tests/test_native.py scripts/check_review_event_base.py scripts/prepare_review_sources.py tests/test_review_event_base.py tests/test_seed_evidence.py tests/test_curated_evidence.py tests/test_site.py scripts/adhoc/verify_site_browser.py

validate:
    uv run --locked cofactormech validate

validate-schema:
    uv run --locked cofactormech validate-schema

validate-data: validate

validate-all: validate

test: prepare-review-sources
    uv run --locked pytest -q

check-vendored:
    bash scripts/check_vendored_sync.sh

[positional-arguments]
new-history *args:
    uv run --locked cofactormech new-history "$@"

validate-history:
    uv run --locked cofactormech validate

prepare-review-sources:
    uv run --locked python scripts/prepare_review_sources.py

check-review-event-base: prepare-review-sources
    uv run --locked python scripts/check_review_event_base.py

audit-seed:
    uv run --locked python -m cofactormech.seed_audit

# Deterministic generated output stays under ignored build/site.
build-site:
    uv run --locked python -m cofactormech.site

check-site:
    uv run --locked python -m cofactormech.site --check

# Template tooling is independently pinned; the governed project dependency is unchanged.
check-template:
    uv run --isolated --no-project --with "kg-microbe-orchestration @ git+https://github.com/CultureBotAI/culturebotai-claw.git@f6a00874ed153154feb26918933f2cd8110c5ec8" python -m kg_microbe_skills.template_cli check --target-root . --config workflow/mech-template.json
    uv run --isolated --no-project --with "kg-microbe-orchestration @ git+https://github.com/CultureBotAI/culturebotai-claw.git@f6a00874ed153154feb26918933f2cd8110c5ec8" python -m kg_microbe_workflows validate --profile workflow/mech-workflow.yaml --parent workflow/parent/mech-cycle.yaml --schema workflow/parent/workflow.yaml --repository-key cofactormech
