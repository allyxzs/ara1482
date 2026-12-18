.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1482 demo
grafico:
	./bin/ara1482 grafico --out assets/grafico.svg
serve:
	./bin/ara1482 serve
assets:
	python3 tools/make_assets.py
check: test demo
	./bin/ara1482 grafico --out /tmp/ara1482-grafico.svg
	diff assets/grafico.svg /tmp/ara1482-grafico.svg
	./bin/ara1482 analyze exemplo/missao.json > /dev/null
	@echo CHECK OK
clean:
	find . -name __pycache__ -type d -exec rm -rf {} + 2>/dev/null || true
