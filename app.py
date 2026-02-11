import streamlit as st
import pandas as pd
import os
import nbformat
from nbconvert import HTMLExporter
import plotly.express as px

st.set_page_config(layout="wide", page_title="Machine Learning Course Viewer")

def get_weeks():
    weeks = [d for d in os.listdir('.') if os.path.isdir(d) and (d.startswith('Week') or d == 'Final Exam')]
    weeks.sort()
    return weeks

def get_files(directory, extensions):
    files = []
    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            if any(filename.endswith(ext) for ext in extensions) and '.ipynb_checkpoints' not in root:
                files.append(os.path.join(root, filename))
    return sorted(files)

def render_notebook(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)

    html_exporter = HTMLExporter()
    html_exporter.template_name = 'classic'
    (body, resources) = html_exporter.from_notebook_node(nb)

    st.components.v1.html(body, height=1000, scrolling=True)

def explore_dataset(file_path):
    try:
        df = pd.read_csv(file_path)
        st.write(f"### Dataset: {os.path.basename(file_path)}")
        st.write(f"Shape: {df.shape}")

        st.write("#### First 5 rows")
        st.dataframe(df.head())

        st.write("#### Statistical Summary")
        st.write(df.describe())

        st.write("#### Visualizations")
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()

        if numeric_cols:
            col1, col2 = st.columns(2)
            with col1:
                x_axis = st.selectbox("X Axis", numeric_cols, key=f"x_axis_{file_path}")
            with col2:
                y_axis = st.selectbox("Y Axis", numeric_cols, key=f"y_axis_{file_path}", index=min(1, len(numeric_cols)-1))

            plot_type = st.radio("Plot Type", ["Scatter", "Line", "Histogram"], key=f"plot_type_{file_path}")

            if plot_type == "Scatter":
                fig = px.scatter(df, x=x_axis, y=y_axis)
            elif plot_type == "Line":
                fig = px.line(df, x=x_axis, y=y_axis)
            else:
                fig = px.histogram(df, x=x_axis)

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No numeric columns found for visualization.")

    except Exception as e:
        st.error(f"Error loading dataset: {e}")

def main():
    st.title("Machine Learning Course Explorer")

    weeks = get_weeks()
    selected_week = st.sidebar.selectbox("Select Week / Module", ["Home"] + weeks)

    if selected_week == "Home":
        if os.path.exists("README.md"):
            st.markdown(open("README.md", encoding='utf-8').read())
        else:
            st.warning("README.md not found.")
        st.info("Select a week from the sidebar to explore notebooks and datasets.")
        return

    st.header(f"Exploring: {selected_week}")

    tab1, tab2 = st.tabs(["Notebooks", "Datasets"])

    with tab1:
        notebooks = get_files(selected_week, ['.ipynb'])
        if notebooks:
            selected_notebook = st.selectbox("Select Notebook", notebooks)
            if selected_notebook:
                if st.button("Render Notebook"):
                    with st.spinner("Rendering Notebook..."):
                        render_notebook(selected_notebook)
        else:
            st.warning("No notebooks found in this module.")

    with tab2:
        datasets = get_files(selected_week, ['.csv'])
        if datasets:
            selected_dataset = st.selectbox("Select Dataset", datasets)
            if selected_dataset:
                explore_dataset(selected_dataset)
        else:
            st.warning("No CSV datasets found in this module.")

if __name__ == "__main__":
    main()
