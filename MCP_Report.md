# Student Study Assistant using MCP

## 1. Introduction
Model Context Protocol (MCP) is a standard that allows AI applications to communicate with external tools and services.

## 2. Project Objective
To develop a Student Study Assistant that helps students add and view study tasks for any subject.

## 3. Technologies Used
- Python
- MCP SDK
- FastMCP
- MCP Inspector

## 4. MCP Tools

### add_study_task
Adds a study task for any subject.
Inputs: Subject and Task.

### view_study_tasks
Displays all saved study tasks.

## 5. Architecture
Student → MCP Host and Client → MCP Server → Python Tools → Response.

## 6. Testing
Both MCP tools were tested successfully using MCP Inspector.

Example:
- Maths: Fourier Series

## 7. Conclusion
This project demonstrates how MCP connects a client with a server and allows students to manage their study tasks using tools.