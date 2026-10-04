import frappe

# Renames this app's own doctypes from "Kiosk ..." to "Studio Timesheet ...".
# Runs only on sites that already had the earlier version installed; workers,
# PINs, registered faces, punch logs, photos and settings are all kept.
RENAMES = {
    "Kiosk Worker": "Studio Timesheet Worker",
    "Kiosk Settings": "Studio Timesheet Settings",
    "Kiosk Punch Log": "Studio Timesheet Punch Log",
    "Kiosk Face Data": "Studio Timesheet Face Data",
}


def execute():
    for old, new in RENAMES.items():
        if not frappe.db.exists("DocType", old) or frappe.db.exists("DocType", new):
            continue
        frappe.rename_doc("DocType", old, new, force=True, ignore_if_exists=True)
        # PINs live in Frappe's hidden password table, keyed by doctype name.
        frappe.db.sql("update `__Auth` set doctype=%s where doctype=%s", (new, old))
        frappe.db.sql("update `tabFile` set attached_to_doctype=%s where attached_to_doctype=%s", (new, old))
    frappe.db.commit()
