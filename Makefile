.PHONY: setup demo api eval test

setup:      ## install the package and language model
	pip install -r requirements.txt
	python -m spacy download en_core_web_lg

demo:       ## open the Streamlit demo
	streamlit run apps/dashboard.py

api:        ## start the API at http://localhost:8000/docs
	uvicorn apps.api:app --reload

eval:       ## accuracy on labelled prompts
	python eval/evaluate.py

test:       ## unit tests
	pytest -q
