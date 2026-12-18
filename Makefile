.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1538 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1538 demo
grafico:
	./bin/ara1538 grafico assets/grafico.svg
serve:
	./bin/ara1538 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1538 grafico /tmp/ara1538-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1538-grafico-check.svg
	./bin/ara1538 demo > /dev/null
	./bin/ara1538 analyze exemplo/input.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
