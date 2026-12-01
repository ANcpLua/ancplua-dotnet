.PHONY: check verify-nami verify-mstest
check:
	uv run --project packages/mstest-extensions --frozen python -B scripts/verify_marketplace.py
	cd packages/ancplua-dotnet && scripts/verify.sh
	cd packages/nami && uv run --frozen python -B scripts/validate.py
	cd packages/nami && uv run --frozen python -B -m unittest discover -s tests -v
	cd packages/nami && uv run --frozen python -B -m unittest discover -s plugins/nami/skills/csharp-union-types/scripts/tests -v
	$(MAKE) -C packages/mstest-extensions check
verify-nami:
	$(MAKE) -C packages/nami verify
verify-mstest:
	$(MAKE) -C packages/mstest-extensions verify

.PHONY: check-docs
check-docs:
	npm run check:docs

.PHONY: check-skills
check-skills:
	python3 -B scripts/test_check_skills.py
	python3 -B scripts/check_skills.py

.PHONY: package-cloud check-cloud
package-cloud:
	python3 -B scripts/cloud_plugins.py build
check-cloud:
	python3 -B scripts/test_cloud_plugins.py
	$(MAKE) package-cloud
