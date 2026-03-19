import frappe
from frappe.utils import nowdate, get_first_day, get_last_day, getdate,add_days
from datetime import datetime, timedelta
from frappe.utils import strip_html
import re
from erpnext_enhancements.erpnext_enhancements.api.utils import get_fiscal_year

    
# @frappe.whitelist()
# def get_passed_and_current_open_todo():
#     start_date, end_date = get_fiscal_year()
#     today = getdate(nowdate())

#     todos = frappe.db.sql(
#         """
#         SELECT name, description
#         FROM `tabToDo`
#         WHERE status = "Open"
#           AND date BETWEEN %s AND %s
#           AND allocated_to = %s
#         """,
#         (start_date, today, frappe.session.user),
#         as_dict=True
#     )

#     todo_map = {}

#     for row in todos:
#         desc = row.get("description") or ""

#         if "<" in desc:
#             desc = strip_html(desc)

#         desc = desc.strip()

#         if row["name"] in todo_map:
#             todo_map[row["name"]] += ", " + desc
#         else:
#             todo_map[row["name"]] = desc

#     result = [{name: desc} for name, desc in todo_map.items()]

#     return result

@frappe.whitelist()
def get_passed_and_current_open_todo():
    start_date, end_date = get_fiscal_year()
    today = getdate(nowdate())

    todos = frappe.db.sql(
        """
        SELECT name, description
        FROM `tabToDo`
        WHERE status = "Open"
          AND date BETWEEN %s AND %s
          AND allocated_to = %s
        """,
        (start_date, today, frappe.session.user),
        as_dict=True
    )

    todo_map = {}

    for row in todos:
        desc = row.get("description") or ""

        if "<" in desc:
            desc = strip_html(desc)

        desc = desc.strip()


        if row["name"] in todo_map:
            todo_map[row["name"]].append(desc)
        else:
            todo_map[row["name"]] = [desc]


    result = [
        {
            "name": name,
            "description": ", ".join(descriptions)
        }
        for name, descriptions in todo_map.items()
    ]

    return result
