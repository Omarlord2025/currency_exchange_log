"""Remove the superseded "USD CNY Exchange Rate" doctype.

The CNY series is now quoted EGP -> CNY and lives in "EGP CNY Exchange Rate"
(see market_rate_fetcher). Its USD -> CNY rows are a different quantity, so they
can't be carried across — and the table is only a cache of a public market rate that
the on-demand 60-day backfill rebuilds, so nothing is lost by dropping it when empty.

A site that already stored rows in it is left alone and the reason logged, rather than
silently discarding data.
"""

import frappe

OBSOLETE_DOCTYPE = "USD CNY Exchange Rate"


def execute():
	"""Delete the obsolete doctype, and its table, if it's installed and holds no rows."""
	if not frappe.db.exists("DocType", OBSOLETE_DOCTYPE):
		return

	if frappe.db.table_exists(OBSOLETE_DOCTYPE) and frappe.db.count(OBSOLETE_DOCTYPE):
		frappe.log_error(
			title=f"{OBSOLETE_DOCTYPE} not removed",
			message=(
				f"{OBSOLETE_DOCTYPE} still holds rows, so it was left in place. "
				"Its USD -> CNY values are superseded by EGP CNY Exchange Rate; "
				"delete the doctype by hand once you no longer need them."
			),
		)
		return

	frappe.delete_doc("DocType", OBSOLETE_DOCTYPE, force=True, ignore_permissions=True)
	# delete_doc removes the DocType record but leaves its (empty, checked above) table
	# behind when run from a patch.
	frappe.db.sql_ddl(f"drop table if exists `tab{OBSOLETE_DOCTYPE}`")
