# UnlimitedBD VPN Conflict Diagnostics

Created and owned by Shoukhin.

Find competing route prefixes and unexpected more-specific routes among explicitly labeled overlay networks, with optional Linux iproute2 JSON inventory.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use the fixture for a route conflict report. On Linux, supply --ip TRUSTED_IP_EXECUTABLE to replace the route observation with local iproute2 JSON output. Never apply routing changes automatically from this report.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Expected overlay prefix ownership and actual route entries with interface/table/metric.

Output: Competing routes, more-specific override candidates and missing expected routes.

Limitations: Static diagnostic only; Linux policy routing rules and actual kernel route decisions may differ. No route modification, packet capture or remote access. Live collection reads all route tables via fixed ip commands.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Vpn #Routing #Tailscale #Wireguard #Diagnostics #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
