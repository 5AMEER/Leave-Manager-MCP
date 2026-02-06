# Future Scope: Full Stack Management Agent

## Vision
With the team now leveraging the Model Context Protocol (MCP), this project aims to evolve from a dedicated Leave Manager into a comprehensive **Full Stack Management Agent**. This agent will act as an autonomous assistant for managers, automating oversight, task delegation, and progress tracking via natural language chat interfaces.

## Proposed Amendments & Features

### 1. Task Assignment & Delegation
- **Chat-based Assignment**: Managers can assign tasks to employees directly through chat (e.g., *"Assign the API documentation update to Sameer due by Friday"*).
- **Context Awareness**: The agent will understand employee roles and current workload (checking leave status and existing tasks) before confirming assignments.

### 2. Automated Progress Tracking & Check-ins
- **Daily Stand-ups**: The agent can autonomously query employees for updates (e.g., *"What did you work on yesterday? Any blockers?"*).
- **Status Aggregation**: Summarize employee responses into a daily report for the manager.
- **Deadline Monitoring**: Proactive alerts for approaching deadlines.

### 3. Managerial Oversight Automation
- **Performance Metrics**: Track task completion rates alongside leave patterns to provide a holistic view of productivity.
- **Blocker Resolution**: Identify reported blockers during check-ins and flag them for immediate managerial attention.
- **Onboarding Automation**: Automate the setup process for new hires (database entry, initial task assignment, policy introduction).

### 4. Enhanced MCP Integration
- **Cross-Tool Communication**: Allow the Management Agent to interact with other MCP servers (e.g., GitHub for code reviews, Jira/Linear for ticket management).
- **Calendar Integration**: Sync leave requests and task deadlines directly with team calendars.

## Roadmap

1. **Phase 1: Database Expansion**
   - Add tables for `tasks`, `projects`, and `daily_updates`.

2. **Phase 2: Task Management Tools**
   - Implement MCP tools for `assign_task`, `update_task_status`, and `get_employee_workload`.

3. **Phase 3: The "Check-in" Loop**
   - Develop logic to simulate or trigger daily check-in prompts for employees.