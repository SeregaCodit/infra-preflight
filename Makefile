.RECIPEPREFIX := >

.PHONY: test build run full json validate brief issues

test:
>PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -B -m unittest discover -s tests -v

build:
>python3 -B build.py

run:
>./preflight

full:
>./preflight --log-level 3

brief:
>./preflight --brief

json:
>./preflight --format json

validate:
>./preflight --validate-config

issues:
>./preflight --list-issues
