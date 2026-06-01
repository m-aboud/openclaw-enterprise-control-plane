.PHONY: demo test docker-build docker-run

demo:
	python -m src.openclaw_enterprise_control_plane demo

test:
	python -m unittest discover -s tests

docker-build:
	docker build -t openclaw-enterprise-control-plane .

docker-run:
	docker run --rm openclaw-enterprise-control-plane
