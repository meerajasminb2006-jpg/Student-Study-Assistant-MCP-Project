from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Student Study Assistant")

study_tasks = []

@mcp.tool()
def add_study_task(subject: str, task: str) -> str:
    """Add a study task for any subject."""
    if not subject.strip() or not task.strip():
        return "Error: Subject and task cannot be empty."

    study_tasks.append({
        "subject": subject,
        "task": task
    })
    return f"Task added successfully for {subject}!"

@mcp.tool()
def view_study_tasks() -> str:
    """View all saved study tasks."""
    if not study_tasks:
        return "No study tasks available."

    result = "Your Study Tasks:\n"
    for item in study_tasks:
        result += f"{item['subject']}: {item['task']}\n"

    return result

if __name__ == "__main__":
    mcp.run(transport="stdio")