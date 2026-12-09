# === Stage 49: Подкоманды изменения ===
# Project: RepairCafe
def _edit_request(apps, index, fields):
    if index < 0 or index >= len(apps):
        print("No such request.")
        return
    for key, value in fields.items():
        if key in ("device", "symptom"):
            value = value.strip()
        if key == "master" and value:
            value = value.strip()
        setattr(apps[index], key, value)
    print(f"Request #{apps[index].id} updated.")


def _delete_request(apps, index):
    if index < 0 or index >= len(apps):
        print("No such request.")
        return
    removed = apps.pop(index)
    print(f"Request #{removed.id} deleted.")


def _report(apps, master):
    if master:
        master = master.strip()
    if not master:
        print("No requests in the list.")
        return
    rows = [a for a in apps if not master or a.master == master]
    if rows:
        print(f"{'ID':<4}{'Device':<18}{'Symptom':<20}{'Master':<16}{'Date'}")
        print("-" * 66)
        for row in rows:
            print(f"{row.id:<4}{row.device:<18}{row.symptom:<20}{row.master:<16}{row.date}")
    else:
        print("No requests match the filter.")


def handle_edit_delete_report(apps, subcommand, args):
    if subcommand == "edit":
        _edit_request(apps, args.index, args.fields)
    elif subcommand == "delete":
        _delete_request(apps, args.index)
    elif subcommand == "report":
        _report(apps, args.master)
    else:
        print("Unknown subcommand.")
