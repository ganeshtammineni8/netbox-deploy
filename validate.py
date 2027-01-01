"""Check the VLAN list before anything reaches a switch."""
import sys

import yaml


def find_problems(vlans):
    """Return a list of problems. An empty list means the data is good."""
    problems = []
    seen_ids = []
    seen_names = []
    for vlan in vlans:
        if vlan["id"] in seen_ids:
            problems.append(f"VLAN {vlan['id']} is in the list twice")
        if vlan["name"] in seen_names:
            problems.append(f"The name {vlan['name']} is used twice")
        if vlan["id"] < 1 or vlan["id"] > 4094:
            problems.append(f"VLAN {vlan['id']} is not between 1 and 4094")
        seen_ids.append(vlan["id"])
        seen_names.append(vlan["name"])
    return problems


if __name__ == "__main__":
    data = yaml.safe_load(open("data.yml"))
    problems = find_problems(data["vlans"])
    for problem in problems:
        print("PROBLEM:", problem)
    if problems:
        sys.exit(1)
    print("Data is good:", len(data["vlans"]), "VLANs")
