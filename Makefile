
.PHONY: setup lint fmt test test-adv shell-check shell-adv docker-build docker-test coverage ci

setup:
	python -m pip install --upgrade pip
	pip install -r python/requirements.txt -r python/dev-requirements.txt
lint:
	ruff check python/src
	black --check python/src
	mypy python/src
	bandit -q -r python/src || true
fmt:
	ruff check --fix python/src
	black python/src
test:
	pytest -q --cov=app --cov=advapp --cov-report=term-missing
test-adv:
	pytest -q python/tests/test_adv.py
shell-check:
	chmod +x shell/check.sh && ./shell/check.sh
shell-adv:
	chmod +x shell/check_advanced.sh && ./shell/check_advanced.sh
docker-build:
	docker build -t cicd-practice:local -f Dockerfile .
docker-test: docker-build
	docker run --rm cicd-practice:local
coverage: test
ci: lint shell-check test shell-adv test-adv
