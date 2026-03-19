import frappe
import json

@frappe.whitelist()
def get_reports_and_doctypes(documenttype):

	excluded_modules = ["Core"]

	if documenttype == "DocType":
		rows = frappe.get_all(
			"DocType",
			filters={
				"issingle": 0,
				"module": ["not in", excluded_modules]
			},
			fields=["name"]
		)

		return [row["name"] for row in rows]

	if documenttype == "Report":
		rows = frappe.get_all(
			"Report",
			filters={
				"disabled": 0,
				"module": ["not in", excluded_modules]
			},
			fields=["name"]
		)

		return [row["name"] for row in rows]

	frappe.throw("Invalid documenttype. Use 'doctype' or 'report'")

@frappe.whitelist()
def delete_doc(doctype, name, ignore_links=True):
	to_delete = frappe.get_doc(doctype, name)
	to_delete.delete()
	
   # frappe.delete_doc(doctype, name)
	
	return {"message": ("{0} '{1}' deleted successfully.").format(doctype,name)}
