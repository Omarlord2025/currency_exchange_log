"""Remove the superseded "USD CNY Exchange Rate" doctype.

The CNY series is now quoted CNY -> EGP and lives in "CNY EGP Exchange Rate"
(see market_rate_fetcher). Its USD -> CNY rows are a different quantity, so they
can't be carried across — and the table is only a cache of a public market rate that
the on-demand 60-day backfill rebuilds, so nothing is lost by dropping it when empty.

A site that already stored rows in it is left alone and the reason logged, rather than
silently discarding data.

remove_doctype_if_empty is shared with patches.remove_egp_cny_exchange_rate, which
retires the short-lived EGP -> CNY doctype the same way.
"""

import frappe

OBSOLETE_DOCTYPE = "USD CNY Exchange Rate"


def execute():
	"""Delete the obsolete USD CNY doctype, and its table, if it holds no rows."""
	remove_doctype_if_empty(OBSOLETE_DOCTYPE)


def remove_doctype_if_empty(doctype):
	"""Delete `doctype` and its table if it's installed and holds no rows.

	Args:
		doctype (str): name of the superseded doctype.
	"""
	if not frappe.db.exists("DocType", doctype):
		return

	if frappe.db.table_exists(doctype) and frappe.db.count(doctype):
		frappe.log_error(
			title=f"{doctype} not removed",
			message=(
				f"{doctype} still holds rows, so it was left in place. "
				"Its values are superseded by CNY EGP Exchange Rate; "
				"delete the doctype by hand once you no longer need them."
			),
		)
		return

	frappe.delete_doc("DocType", doctype, force=True, ignore_permissions=True)
	# delete_doc removes the DocType record but leaves its (empty, checked above) table
	# behind when run from a patch.
	frappe.db.sql_ddl(f"drop table if exists `tab{doctype}`")
