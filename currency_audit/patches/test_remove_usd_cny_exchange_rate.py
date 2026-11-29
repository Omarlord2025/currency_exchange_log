"""Tests for patches.remove_usd_cny_exchange_rate.

frappe.db and delete_doc are mocked throughout: really deleting a DocType issues
DDL, which commits implicitly and would defeat FrappeTestCase's rollback isolation.
"""

from unittest.mock import patch

from frappe.tests.utils import FrappeTestCase

from currency_audit.patches import remove_usd_cny_exchange_rate as patch_module

DB = "currency_audit.patches.remove_usd_cny_exchange_rate.frappe"


class TestRemoveUsdCnyExchangeRate(FrappeTestCase):
	def test_does_nothing_when_the_doctype_is_not_installed(self):
		with patch(DB) as mock_frappe:
			mock_frappe.db.exists.return_value = False
			patch_module.execute()

		mock_frappe.delete_doc.assert_not_called()

	def test_deletes_the_doctype_when_its_table_is_empty(self):
		with patch(DB) as mock_frappe:
			mock_frappe.db.exists.return_value = True
			mock_frappe.db.table_exists.return_value = True
			mock_frappe.db.count.return_value = 0
			patch_module.execute()

		mock_frappe.delete_doc.assert_called_once()
		self.assertEqual(mock_frappe.delete_doc.call_args.args, ("DocType", "USD CNY Exchange Rate"))
		mock_frappe.db.sql_ddl.assert_called_once_with("drop table if exists `tabUSD CNY Exchange Rate`")

	def test_leaves_the_doctype_alone_when_it_holds_rows(self):
		with patch(DB) as mock_frappe:
			mock_frappe.db.exists.return_value = True
			mock_frappe.db.table_exists.return_value = True
			mock_frappe.db.count.return_value = 3
			patch_module.execute()

		mock_frappe.delete_doc.assert_not_called()
		mock_frappe.db.sql_ddl.assert_not_called()
		mock_frappe.log_error.assert_called_once()
