
import frappe
from frappe.utils import nowdate, get_first_day, get_last_day, getdate,add_days
from datetime import datetime, timedelta
from frappe.utils import strip_html
import re
from erpnext_enhancements.erpnext_enhancements.api.utils import get_fiscal_year
from frappe import _dict
from erpnext.accounts.report.profit_and_loss_statement.profit_and_loss_statement import execute

@frappe.whitelist()
def get_income_expence_month_wise(company=None):
    start_date, end_date = get_fiscal_year()

    filters = frappe._dict({
        "period_start_date": start_date,
        "period_end_date": end_date,
        "filter_based_on": "Date Range",
        "periodicity": "Monthly",
        "company":company,
        "accumulated_values": 0,
    })

    columns, rows, message, chart, report_summary, skip_total = execute(filters)

    labels = chart["data"]["labels"]          
    datasets = chart["data"]["datasets"]

    result = {}

    for d in datasets:
        if d["name"] in ("Income", "Expense"):
            # print(d["name"],d["values"],labels)
            result[d["name"]] = dict(zip(labels, d["values"]))

    return result


@frappe.whitelist()
def update_shortcut(dashboard_name,shortcut_name,label=None,type=None,link_to=None):
    workspace_doc = frappe.get_doc("Workspace", dashboard_name)

    shortcut_found = False

    for shortcut in workspace_doc.shortcuts:
        if shortcut.name == shortcut_name:
            if label is not None:
                shortcut.label = label
            if type is not None:
                shortcut.type = type
            if link_to is not None:
                shortcut.link_to = link_to

            shortcut_found = True
            break

    if not shortcut_found:
        frappe.throw("Shortcut not found")

    workspace_doc.save(ignore_permissions=True)
    frappe.db.commit()

    return {
        "status": "success",
        "message": "Shortcut updated successfully"
    }
