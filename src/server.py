from mcp.server.fastmcp import FastMCP
from typing import List
import sys
import database

# Initialize database
try:
    database.init_db()
except Exception as e:
    print(f"Failed to initialize database: {e}", file=sys.stderr)
    sys.exit(1)

mcp = FastMCP("Leave Manager")

@mcp.tool()
def list_employees() -> str:
    """List all employees and their details."""
    try:
        employees = database.get_all_employees()
        if not employees:
            return "No employees found."
        
        result = "Employees:\n"
        for emp in employees:
            result += f"ID: {emp['id']}, Name: {emp['name']}, Role: {emp['role']}, Balance: {emp['leave_balance']}\n"
        return result
    except Exception as e:
        return f"Error listing employees: {str(e)}"

@mcp.tool()
def apply_for_leave(employee_id: int, start_date: str, end_date: str, reason: str) -> str:
    """Apply for a leave. Dates should be in YYYY-MM-DD format."""
    try:
        emp = database.get_employee_by_id(employee_id)
        if not emp:
            return f"Employee with ID {employee_id} not found."
        
        req_id = database.create_leave_request(employee_id, start_date, end_date, reason)
        return f"Leave request created successfully. Request ID: {req_id}"
    except Exception as e:
        return f"Error applying for leave: {str(e)}"

@mcp.tool()
def check_leave_balance(employee_id: int) -> str:
    """Check leave balance for an employee."""
    try:
        emp = database.get_employee_by_id(employee_id)
        if not emp:
            return f"Employee with ID {employee_id} not found."
        return f"Employee {emp['name']} has {emp['leave_balance']} days of leave remaining."
    except Exception as e:
        return f"Error checking leave balance: {str(e)}"

@mcp.tool()
def list_pending_requests() -> str:
    """List all pending leave requests (for managers)."""
    try:
        requests = database.get_leave_requests(status='pending')
        if not requests:
            return "No pending leave requests."
        
        result = "Pending Requests:\n"
        for req in requests:
            result += f"Request ID: {req['id']}, Employee: {req['employee_name']}, Dates: {req['start_date']} to {req['end_date']}, Reason: {req['reason']}\n"
        return result
    except Exception as e:
        return f"Error listing pending requests: {str(e)}"

@mcp.tool()
def approve_leave(request_id: int) -> str:
    """Approve a leave request (Manager only)."""
    try:
        success = database.update_leave_status(request_id, 'approved')
        if success:
            return f"Leave request {request_id} approved."
        return f"Leave request {request_id} not found."
    except Exception as e:
        return f"Error approving leave: {str(e)}"

@mcp.tool()
def reject_leave(request_id: int) -> str:
    """Reject a leave request (Manager only)."""
    try:
        success = database.update_leave_status(request_id, 'rejected')
        if success:
            return f"Leave request {request_id} rejected."
        return f"Leave request {request_id} not found."
    except Exception as e:
        return f"Error rejecting leave: {str(e)}"

if __name__ == "__main__":
    mcp.run()
