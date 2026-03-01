from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import re
import json

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/execute")
def execute(q: str):

    # 1️⃣ Ticket Status
    if "ticket" in q.lower():
        ticket_id = int(re.search(r'\d+', q).group())
        return {
            "name": "get_ticket_status",
            "arguments": json.dumps({
                "ticket_id": ticket_id
            })
        }

    # 2️⃣ Schedule Meeting
    elif "schedule a meeting" in q.lower():
        date = re.search(r'\d{4}-\d{2}-\d{2}', q).group()
        time = re.search(r'\d{2}:\d{2}', q).group()
        room = re.search(r'in (.+)\.', q).group(1)

        return {
            "name": "schedule_meeting",
            "arguments": json.dumps({
                "date": date,
                "time": time,
                "meeting_room": room
            })
        }

    # 3️⃣ Expense Balance
    elif "expense balance" in q.lower():
        employee_id = int(re.search(r'\d+', q).group())
        return {
            "name": "get_expense_balance",
            "arguments": json.dumps({
                "employee_id": employee_id
            })
        }

    # 4️⃣ Performance Bonus
    elif "performance bonus" in q.lower():
        numbers = re.findall(r'\d+', q)
        employee_id = int(numbers[0])
        current_year = int(numbers[1])

        return {
            "name": "calculate_performance_bonus",
            "arguments": json.dumps({
                "employee_id": employee_id,
                "current_year": current_year
            })
        }

    # 5️⃣ Office Issue
    elif "office issue" in q.lower():
        issue_code = int(re.search(r'\d+', q).group())
        department = re.search(r'for the (.+) department', q).group(1)

        return {
            "name": "report_office_issue",
            "arguments": json.dumps({
                "issue_code": issue_code,
                "department": department
            })
        }

    return {"error": "Query not recognized"}
