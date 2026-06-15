from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import pandas as pd
from langchain_core.documents import Document

# Raw Data (HTML table)
#         ↓
# Structured Data (DataFrame)
#         ↓
# Readable Format (Markdown)
#         ↓
# Final RAG Document (final_text)

def load_html_with_playwright(url: str) -> str:
    """
    Step 1: Load full rendered HTML using Playwright
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(url)
        page.wait_for_timeout(5000)  # wait for JS tables to load

        html = page.content()

        browser.close()

    return html


def extract_tables_to_markdown(html: str):
    """
    Step 2: Extract all HTML tables and convert them to Markdown
    """
    soup = BeautifulSoup(html, "html.parser")

    # pandas automatically detects all tables in HTML
    tables = pd.read_html(str(soup))

    markdown_tables = []

    for i, table in enumerate(tables):
        md = table.to_markdown(index=False)

        markdown_tables.append(f"## Table {i+1}\n\n{md}")

    return "\n\n".join(markdown_tables)


def build_rag_document(url: str) -> Document:
    """
    Step 3: Full pipeline → HTML → Tables → Markdown → Document
    """

    html = load_html_with_playwright(url)

    table_markdown = extract_tables_to_markdown(html)

    final_text = f"""
# Extracted Web Tables

Source: {url}

{table_markdown}
"""

    doc = Document(
        page_content=final_text,
        metadata={"source": url}
    )

    return doc


if __name__ == "__main__":

    url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"

    doc = build_rag_document(url)

    print("\n===== PAGE CONTENT (RAG READY) =====\n")
    print(doc.page_content[:2000])  # preview only

    print("\n===== METADATA =====\n")
    print(doc.metadata)

