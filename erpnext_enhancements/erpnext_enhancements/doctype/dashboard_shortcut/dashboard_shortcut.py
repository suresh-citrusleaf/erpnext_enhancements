# Copyright (c) 2026, citrusleaf and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class DashboardShortcut(Document):
	def before_save(self):
		self.user = frappe.session.user