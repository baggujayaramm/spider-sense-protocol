.PHONY: validate test check package

validate:
	python3 scripts/validate_skill.py

test:
	python3 -m unittest discover -s tests -v

check: validate test

package: check
	rm -rf dist
	mkdir -p dist
	cd skills && python3 -m zipfile -c ../dist/spider-sense-protocol.zip spider-sense-protocol
