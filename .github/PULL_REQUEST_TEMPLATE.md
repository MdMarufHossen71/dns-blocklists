## Summary

Describe the change and why it is needed.

## Type of change

- [ ] Bug fix
- [ ] Parser/compiler improvement
- [ ] Source addition, removal or license change
- [ ] Output format change
- [ ] Documentation
- [ ] CI/workflow

## Checklist

- [ ] `python -m ruff format --check .` passes
- [ ] `python -m ruff check .` passes
- [ ] `python -m pytest` passes
- [ ] `python -m dnsblocks validate --no-dist` reports no errors
- [ ] A full build was run if generated output or source selection changed
- [ ] New/changed sources have verified licenses and attribution in `config/sources.yaml` and `SOURCES.md`
- [ ] No `.cache/`, `.build/`, secrets or downloaded upstream files are included
- [ ] The change does not claim zero false positives or guaranteed safety

## Notes for reviewers

Mention any upstream terms, compatibility caveats, expected breakage or follow-up
work.
