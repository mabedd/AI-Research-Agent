from typing import List
from pathlib import Path
from datetime import datetime

from docx import Document
from pydantic import BaseModel, Field

from langchain.tools import tool
from langchain_community.tools import (
    WikipediaQueryRun,
    DuckDuckGoSearchRun,
)
from langchain_community.utilities import WikipediaAPIWrapper


# =========================
# SEARCH TOOL
# =========================

search = DuckDuckGoSearchRun()


@tool
def search_tool(query: str) -> str:
    """
    Search the web for information.
    """

    return search.run(query)


# =========================
# WIKIPEDIA TOOL
# =========================

api_wrapper = WikipediaAPIWrapper(
    top_k_results=1,
    doc_content_chars_max=1500,
)

wiki_tool = WikipediaQueryRun(
    api_wrapper=api_wrapper
)

wiki_tool.name = "wikipedia"

wiki_tool.description = (
    "Search Wikipedia for factual information."
)


# =========================
# TABLE MODEL
# =========================

class TableData(BaseModel):
    title: str = Field(
        description="Title of the table"
    )

    headers: List[str] = Field(
        description="Table headers"
    )

    rows: List[List[str]] = Field(
        description="Table rows"
    )


# =========================
# SAVE INPUT MODEL
# =========================

class SaveResearchInput(BaseModel):
    topic: str = Field(
        description="Research topic"
    )

    summary: str = Field(
        description="Research summary"
    )

    sources: List[str] = Field(
        description="Research sources"
    )

    tables: List[TableData] = Field(
        default_factory=list,
        description="Optional research tables"
    )

    filename: str = Field(
        default="research_output.docx",
        description="Word document filename"
    )


# =========================
# SAVE TOOL
# =========================

@tool(args_schema=SaveResearchInput)
def save_tool(
    topic: str,
    summary: str,
    sources: List[str],
    tables: List[TableData] = [],
    filename: str = "research_output.docx"
) -> str:
    """
    Save structured research output
    to a Word document.
    """

    if Path(filename).exists():
        document = Document(filename)
    else:
        document = Document()

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # =========================
    # HEADER
    # =========================

    document.add_heading(topic, level=1)

    document.add_paragraph(
        f"Generated: {timestamp}"
    )

    # =========================
    # SUMMARY
    # =========================

    document.add_heading(
        "Summary",
        level=2
    )

    document.add_paragraph(summary)

    # =========================
    # TABLES
    # =========================

    if tables:

        document.add_heading(
            "Tables",
            level=2
        )

        for table_data in tables:

            document.add_heading(
                table_data.title,
                level=3
            )

            table = document.add_table(
                rows=1,
                cols=len(table_data.headers)
            )

            table.style = "Table Grid"

            hdr_cells = table.rows[0].cells

            for i, header in enumerate(
                table_data.headers
            ):
                hdr_cells[i].text = header

            for row in table_data.rows:

                row_cells = (
                    table.add_row().cells
                )

                for i, value in enumerate(row):
                    row_cells[i].text = str(value)

            document.add_paragraph("")

    # =========================
    # SOURCES
    # =========================

    document.add_heading(
        "Sources",
        level=2
    )

    for source in sources:
        document.add_paragraph(
            source,
            style="List Bullet"
        )

    # =========================
    # SAVE
    # =========================

    document.save(filename)

    return (
        f"Research successfully "
        f"saved to {filename}"
    )