import frappe
from frappe.utils import getdate,today, add_months
from erpnext.accounts.report.profit_and_loss_statement.profit_and_loss_statement import execute
from erpnext.accounts.report.cash_flow.cash_flow import execute as execute_cash_flow
from erpnext.accounts.report.balance_sheet.balance_sheet import execute as execute_balance_sheet
from erpnext.accounts.report.accounts_payable.accounts_payable import execute as execute_accounts_payable
from erpnext.accounts.report.accounts_receivable.accounts_receivable import execute as execute_accounts_receivable
from erpnext_enhancements.erpnext_enhancements.api.utils import get_fiscal_year,get_previous_fiscal_year

@frappe.whitelist()
def get_key_performance_indicator(company):

	year_start_date, year_end_date = get_fiscal_year()
	previous_start_year, previous_end_year = get_previous_fiscal_year(year_start_date)

	# Revenue
	current_income = get_pl_total(company, year_start_date, year_end_date, "Income")
	previous_income = get_pl_total(company, previous_start_year, previous_end_year, "Income")
	revenue_percentage_change = ((current_income - previous_income) / previous_income * 100) if previous_income else 0

	# Expense
	current_expense = get_pl_total(company, year_start_date, year_end_date, "Expense")
	previous_expense = get_pl_total(company, previous_start_year, previous_end_year, "Expense")
	expense_percentage_change = ((current_expense - previous_expense) / previous_expense * 100) if previous_expense else 0

	# Operating Cash Flow
	current_operating_cash_flow = get_net_change_in_cash(company, year_start_date, year_end_date)
	previous_operating_cash_flow = get_net_change_in_cash(company, previous_start_year, previous_end_year)
	operating_cash_flow_percentage_change = ((current_operating_cash_flow - previous_operating_cash_flow) / previous_operating_cash_flow * 100) if previous_operating_cash_flow else 0

	# Bank Balance
	current_bank_balance = get_total_bank_balance_from_bs(company, year_start_date, year_end_date)
	previous_bank_balance = get_total_bank_balance_from_bs(company, previous_start_year, previous_end_year)
	bank_balance_percentage_change = ((current_bank_balance - previous_bank_balance) / previous_bank_balance * 100) if previous_bank_balance else 0

	# Payables
	today_date = getdate(today())
	last_month_date = add_months(today_date, -1)
	current_payables = get_payables_from_accounts_payable_report(company, today_date)
	previous_payables = get_payables_from_accounts_payable_report(company, last_month_date)
	payables_percentage_change = ((current_payables - previous_payables) / abs(previous_payables) * 100) if previous_payables else 0

	# Receivables
	current_receivable = get_receivable_from_accounts_receivable_report(company, today_date)
	previous_receivable = get_receivable_from_accounts_receivable_report(company, last_month_date)
	receivable_percentage_change = ((current_receivable - previous_receivable) / abs(previous_receivable) * 100) if previous_receivable else 0

	return [
		[
			"Revenue",
			"This Fiscal Year vs. Last Fiscal Year",
			f"{round(current_income, 2)}",
			f"{round(previous_income, 2)}",
			f"{round(revenue_percentage_change, 1)}%",
		],
		[
			"Expenses",
			"This Fiscal Year vs. Last Fiscal Year",
			f"{round(current_expense, 2)}",
			f"{round(previous_expense, 2)}",
			f"{round(expense_percentage_change, 1)}%",
		],
		[
			"Operating Cash Flow",
			"This Fiscal Year vs. Last Fiscal Year",
			f"{round(current_operating_cash_flow, 2)}",
			f"{round(previous_operating_cash_flow, 2)}",
			f"{round(operating_cash_flow_percentage_change, 1)}%",
		],
		[
			"Total Bank Balance",
			"This Fiscal Year vs. Last Fiscal Year",
			f"{round(current_bank_balance, 2)}",
			f"{round(previous_bank_balance, 2)}",
			f"{round(bank_balance_percentage_change, 1)}%",
		],
		[
			"Payables",
			"Today vs. Same Day Last Month",
			f"{round(current_payables, 2)}",
			f"{round(previous_payables, 2)}",
			f"{round(payables_percentage_change, 1)}%",
		],
		[
			"Receivables",
			"Today vs. Same Day Last Month",
			f"{round(current_receivable, 2)}",
			f"{round(previous_receivable, 2)}",
			f"{round(receivable_percentage_change, 1)}%",
		],
	]

@frappe.whitelist()
def get_monthly_kpi_data(company=None):
	year_start_date, year_end_date = get_fiscal_year()
	previous_start_year, previous_end_year = get_previous_fiscal_year(year_start_date)

	# Revenue
	current_income = get_pl_total(company, year_start_date, year_end_date, "Income")
	previous_income = get_pl_total(company, previous_start_year, previous_end_year, "Income")
	revenue_percentage_change = ((current_income - previous_income) / previous_income * 100) if previous_income else 0

	# Expense
	current_expense = get_pl_total(company, year_start_date, year_end_date, "Expense")
	previous_expense = get_pl_total(company, previous_start_year, previous_end_year, "Expense")
	expense_percentage_change = ((current_expense - previous_expense) / previous_expense * 100) if previous_expense else 0

	# Payables
	today_date = getdate(today())
	last_month_date = add_months(today_date, -1)
	current_payables = get_payables_from_accounts_payable_report(company, today_date)
	previous_payables = get_payables_from_accounts_payable_report(company, last_month_date)
	payables_percentage_change = ((current_payables - previous_payables) / abs(previous_payables) * 100) if previous_payables else 0

	# Receivables
	current_receivable = get_receivable_from_accounts_receivable_report(company, today_date)
	previous_receivable = get_receivable_from_accounts_receivable_report(company, last_month_date)
	receivable_percentage_change = ((current_receivable - previous_receivable) / abs(previous_receivable) * 100) if previous_receivable else 0

	monthly_pl = get_income_expence_month_wise(company)
	monthly_ap = get_accounts_payable_month_wise(company)

	ap_data = [round(float(v or 0), 2) for v in list(monthly_ap.values())]



	return [
		{
			"title": "Revenue",
			"percentage": round(revenue_percentage_change, 1),
			"data": [round(float(v or 0), 2) for v in list(monthly_pl.get("Income", {}).values())[:-1]]
		},
		{
			"title": "Expenses",
			"percentage": round(expense_percentage_change, 1),
			"data": [round(float(v or 0), 2) for v in list(monthly_pl.get("Expense", {}).values())[:-1]]
		},
		{
			"title": "Payables",
			"percentage": round(payables_percentage_change, 1),
			"data": ap_data
		},
		{
			"title": "Receivables",
			"percentage": round(receivable_percentage_change, 1),
			# "data": [round(float(v or 0), 2) for v in monthly_pl.get("Expense", [])]
		}
	]

def get_pl_total(company, start_date, end_date, total_type):
	
	filters = frappe._dict({
		"period_start_date": start_date,
		"period_end_date": end_date,
		"filter_based_on": "Date Range",
		"periodicity": "Yearly",
		"company": company,
		"accumulated_values": 1,
	})

	result = execute(filters)
	data = result[1]

	target_label = f"Total {total_type}"

	for row in reversed(data):
		if target_label in (row.get("account_name") or ""):
			return (row.get("total", 0))

	return 0

def get_net_change_in_cash(company, start_date, end_date):

	filters = frappe._dict({
		"company": company,
		"period_start_date": start_date,
		"period_end_date": end_date,
		"filter_based_on": "Date Range",
		"periodicity": "Yearly",
	})

	result = execute_cash_flow(filters)
	data = result[1]

	for row in data:
		label = (row.get("section_name") or row.get("section") or "").lower()

		if "net change in cash" in label:
			if row.get("total") is not None:
				return row.get("total")

			for key, value in row.items():
				if isinstance(value, (int, float)):
					return value

	return 0

def get_total_bank_balance_from_bs(company, start_date, end_date):
	fiscal_year = get_fiscal_year_from_date(start_date)

	filters = frappe._dict({
		"company": company,
		"period_start_date": start_date,
		"period_end_date": end_date,
		"fiscal_year": fiscal_year,
		"periodicity": "Yearly",
	})

	result = execute_balance_sheet(filters)
	data = result[1]   

	for row in data:
		if row.get("account_type") == "Bank" and row.get("is_group"):
			opening = row.get("opening_balance") or 0
			movement = row.get("total") or 0
			return opening + movement

	return 0

def get_payables_from_accounts_payable_report(company, posting_date):
	filters = {
		"company": company,
		"ageing_based_on": "Due Date",
		"range1": 30,
		"range2": 60,
		"range3": 90,
	}

	result = execute_accounts_payable(filters)

	data = result[1] if isinstance(result, (list, tuple)) and len(result) > 1 else []

	total_outstanding = 0

	for row in data:
		total_outstanding += row.get("outstanding", 0) or 0

	return round(total_outstanding, 2)

def get_receivable_from_accounts_receivable_report(company, posting_date):
	filters = {
		"company": company,
		"ageing_based_on": "Due Date",
		"range1": 30,
		"range2": 60,
		"range3": 90,
	}

	result = execute_accounts_receivable(filters)

	data = result[1] if isinstance(result, (list, tuple)) and len(result) > 1 else []

	total_outstanding = 0

	for row in data:
		total_outstanding += row.get("outstanding", 0) or 0

	return round(total_outstanding, 2)

def get_fiscal_year_from_date(date):
	
	return frappe.db.get_value(
		"Fiscal Year",
		{
			"year_start_date": ["<=", date],
			"year_end_date": [">=", date]
		},
		"name",
	)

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

from frappe.utils import get_first_day, get_last_day, add_months, flt

def get_accounts_payable_month_wise(company=None):
	start_date, end_date = get_fiscal_year()

	filters = frappe._dict({
		"company": company,
	})

	result = {}

	current = get_first_day(start_date)
	end = get_last_day(end_date)

	while current <= end:
		month_end = get_last_day(current)
		filters.report_date = month_end

		columns, data, *_ = execute_accounts_payable(filters)

		monthly_total = sum(
			flt(row.get("outstanding_amount"))
			for row in data
		)

		result[current.strftime("%b %Y")] = round(monthly_total, 2)

		current = add_months(current, 1)

	return result

