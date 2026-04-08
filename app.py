"""Streamlit UI entry point for Carto Simple Extractor."""

import streamlit as st


def main() -> None:
    st.set_page_config(page_title="Carto Simple Extractor", layout="wide")
    st.title("Carto Simple Extractor")
    st.info("Minimal scaffold — wire scanner, parsers, and exporter here.")


if __name__ == "__main__":
    main()
