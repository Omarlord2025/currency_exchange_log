"""Remove the short-lived "EGP CNY Exchange Rate" doctype.

The CNY series was briefly quoted EGP -> CNY, then corrected to CNY -> EGP and moved to
"CNY EGP Exchange Rate". The two are reciprocals, so rows can't simply be carried across;
see patches.remove_usd_cny_exchange_rate for why dropping an empty one is safe and why a
non-empty one is left in place.
"""

from currency_audit.patches.remove_usd_cny_exchange_rate import remove_doctype_if_empty

OBSOLETE_DOCTYPE = "EGP CNY Exchange Rate"


def execute():
	"""Delete the obsolete EGP CNY doctype, and its table, if it holds no rows."""
	remove_doctype_if_empty(OBSOLETE_DOCTYPE)
