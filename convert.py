"""Convert pfSense DNSBL allowlist to OPNsense format.

License: 0BSD
"""

with open("dnsbl_allowlist.txt", "r") as f:
    converted_allowlist = set(
        (r"^.*\." + entry[1:].replace(".", r"\.") + "$")  # Wildcard.
        if entry.startswith(".")
        else entry  # Exact match.
        for line in f
        if (entry := line.split("#", 1)[0].strip())  # Remove all comments.
    )

with open("converted_dnsbl_allowlist.txt", "w") as f:
    f.write("\n".join(sorted(converted_allowlist)))
