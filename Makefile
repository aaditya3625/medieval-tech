setup:
	pip install -r requirements.txt
all:
	python src/clean.py
	python src/analyze.py
