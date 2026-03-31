from mcp.server.fastmcp import FastMCP
from pydantic import Field
from mcp.server.fastmcp.prompts import base
mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

@mcp.tool(
    name="read_doc",
    description="Read a document and return the contents as a string",
)
def read_doc(doc_id: str = Field(description="The ID of the document to read")):
    if doc_id not in docs:
        raise ValueError(f"Document {doc_id} not found")
    return docs[doc_id]


@mcp.tool(
    name="edit_doc",
    description="Edit a document and return the contents as a string",
)
def edit_doc(
    doc_id: str = Field(description="The ID of the document to edit"),
    old_string: str = Field(description="The string to replace"),
    new_string: str = Field(description="The string to replace with"),
):
    if doc_id not in docs:
        raise ValueError(f"Document {doc_id} not found")
    docs[doc_id] = docs[doc_id].replace(old_string, new_string)
    return docs[doc_id]



@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())


@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def get_doc(doc_id: str = Field(description="The ID of the document to get")) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document {doc_id} not found")
    return docs[doc_id]

# TODO: Write a prompt to rewrite a doc in markdown format
@mcp.prompt(
    name="format",
    description="Rewrite a document in markdown format ",
)
def rewrite_doc(doc_id: str = Field(description="The ID of the document to rewrite")) -> list[base.Message]:
    prompt = f'''your task is to rewrite the following document in markdown format: <document id="{doc_id}">{docs[doc_id]}</document>
     add in header, bullet points, use edit_doc to rewrite the document as needed.
     return the document in markdown format.'''
    return [base.UserMessage(prompt)]

# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
