install:
	pip install -r requirements.txt

toc:
	python3 generate_toc.py

docs: toc
	jupyter-book build .

run-app:
	streamlit run app.py
