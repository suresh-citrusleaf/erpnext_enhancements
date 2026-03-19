import frappe
from frappe.utils import nowdate, get_first_day, get_last_day, getdate,add_days
from datetime import datetime, timedelta

def get_fiscal_year():
	today_date = getdate(nowdate())
	fiscal_year_list = frappe.get_all("Fiscal Year",fields=["year_start_date","year_end_date"],filters={"disabled":0})

	for year in fiscal_year_list:
		if year.year_start_date <= today_date <= year.year_end_date:
			return year.year_start_date, year.year_end_date
	
	frappe.throw("No fiscal year found for today's date")
	
def get_previous_fiscal_year(current_start_date):
	previous_fy = frappe.get_all("Fiscal Year",
		fields=["year_start_date", "year_end_date"],
		filters={"year_end_date": ("<", current_start_date)},
		order_by="year_end_date desc",
		limit=1
	)

	if not previous_fy:
		return None, None

	return previous_fy[0].year_start_date, previous_fy[0].year_end_date

