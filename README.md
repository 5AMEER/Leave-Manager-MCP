# Leave Manager MCP

A Model Context Protocol (MCP) server implementation for managing employee leave systems. This project enables AI models and MCP clients to interact with an employee database to handle leave requests, approvals, and balance checks.

## Overview

This server is built using `FastMCP` and provides a set of tools that allow for:
- Employee directory management
- Leave application processing
- Managerial approval workflows
- Leave balance tracking

## Tools

The following tools are exposed by this MCP server:

### Employee Management
- **`list_employees()`**
  - Lists all employees with their details (ID, Name, Role, Leave Balance).
- **`check_leave_balance(employee_id: int)`**
  - Returns the remaining leave balance for a specific employee.

### Leave Requests
- **`apply_for_leave(employee_id: int, start_date: str, end_date: str, reason: str)`**
  - Submits a leave request.
  - Format for dates: `YYYY-MM-DD`.
- **`list_pending_requests()`**
  - Retrieves all requests waiting for approval.

### Approval Workflow
- **`approve_leave(request_id: int)`**
  - Approves a pending leave request.
- **`reject_leave(request_id: int)`**
  - Rejects a pending leave request.

## Setup & Installation

1. **Prerequisites**
   - Python 3.x
   - `mcp` package

2. **Installation**
   ```bash
   pip install mcp
   ```

3. **Database**
   - The project relies on a `database` module (implied `src/database.py`) which initializes automatically on startup. Ensure this module is configured correctly before running.

## Usage

Run the server using Python:

```bash
python src/server.py
```

This will start the MCP server, allowing it to communicate via standard input/output (stdio) or the configured transport mechanism.