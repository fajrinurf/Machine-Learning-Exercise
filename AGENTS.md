# AGENTS.md

This repository contains a Machine Learning course with Jupyter Notebooks and Datasets.

## Setup
To install dependencies, run:
```bash
make install
```

## Documentation
To build the Jupyter Book documentation, run:
```bash
make docs
```
The built documentation will be in `_build/html`.

## Interactive App
To run the Streamlit interactive dashboard, run:
```bash
make run-app
```

## Structure
- Each week is in a separate directory (e.g., `Week 01`, `Week 02`).
- Notebooks are `.ipynb` files.
- Datasets are mostly `.csv` files.
- `_config.yml` and `_toc.yml` are for Jupyter Book.
- `app.py` is the Streamlit application entry point.
