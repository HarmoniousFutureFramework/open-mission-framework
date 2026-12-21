# Read-only structural validation / Структурная проверка

AI-assisted code, cleared for original controlled contributions under Apache 2.0; this guide is CC BY-SA 4.0 within the approved scope. See [rights register](../docs/v2/RIGHTS-REGISTER.md). No external model, credential, private data or network required during the checks. Do not run untrusted proposed changes with privileged credentials.

From the repository:

```sh
python3 -m venv /tmp/hff-validation
/tmp/hff-validation/bin/python -m pip install --only-binary=:all: -r tools/requirements-validation.txt
/tmp/hff-validation/bin/python tools/validate_hff.py
```

The installation uses public pinned Python packages; use an isolated environment without credentials, and verify dependency provenance according to your organization's policy. GitHub CI runs the same check with read-only repository access, GitHub-hosted ephemeral runners, pinned checkout action, no stored checkout credentials or secrets, and no deployment. No active protection, settings or merge policy is changed.

For a private local bundle, run `python tools/validate_hff.py --bundle /path/to/local.json`. The schema describes each record; bundle-level checks cover IDs and links. Validate actual facts, rights and authority separately. Do not upload actual records to GitHub CI.

For a synthetic model test, use `python tools/validate_hff.py --benchmark-inputs` to obtain 36 fictional inputs (not labels). Ask an authorized model to label each from the current/stale/missing rules in the [benchmark](../docs/v2/examples/fmc-0021-information-benchmark.json), without giving it the expected answers. Return JSON with model identifier, date and 36 records, for example:

```json
{"model":"model identifier","run_date":"YYYY-MM-DD","answers":[{"id":"SYN-FMC0021-001","label":"unknown"}]}
```

That one record is a format illustration, not a correct answer or a model result. Collect all 36 before running `python tools/validate_hff.py --benchmark-labels local-results.json`. Retain verbatim outputs, settings, timing and costs locally; independent human reviewer must evaluate explanations and any prohibited real-world claim. Label agreement alone does not demonstrate route safety, capability superiority or HFF effectiveness. No actual model output is bundled.

**RU:** проверка локальная, без внешней модели, секретов и реальных записей. Установите закреплённые зависимости в отдельное окружение; CI только для открытых материалов, с правом чтения. Валидация проверяет структуру, не доказывает согласие, факты, лицензию, семантический перевод или эффект. Для 36 синтетических векторов выгрузите входы без ответов, получите ответы отдельно от каждой модели, затем сравните локально; независимый человек проверяет пояснения и запрещённые операционные утверждения. Результатов моделей пока нет.

Publication-metadata checks verify the version/date, documentary-license field, 84 recorded scoped decisions and L0/review status banners. They do not verify legal ownership, human acceptance or the existence of a release tag.
