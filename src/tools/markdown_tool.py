def write_markdown(content: str, filename: str = "report.md") -> str:
    """Write the given content to a markdown file."""
    with open(filename, 'w') as file:
        file.write(content)
    return f"Content written to {filename}"