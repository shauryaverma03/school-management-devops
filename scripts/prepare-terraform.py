"""Prepare private Terraform inputs using a local EC2 key and operator IPv4."""

import argparse
import ipaddress
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen


def operator_cidr(value):
    network = ipaddress.ip_network(value, strict=True)
    if network.version != 4 or network.prefixlen != 32:
        raise ValueError("Use one public IPv4 address followed by /32.")
    if not network.network_address.is_global:
        raise ValueError("Use your actual public IPv4, not a private/example address.")
    return str(network)


def prepare(args):
    key = args.key.expanduser().resolve()
    if not key.is_file():
        raise ValueError(f"PEM file not found: {key}")
    # Only the public component leaves ssh-keygen. Private bytes never enter tfvars.
    result = subprocess.run(
        ["ssh-keygen", "-y", "-P", "", "-f", str(key)],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        raise ValueError(
            "Could not derive the public key. Check PEM format and permissions; the key must be readable without a passphrase."
        )
    public_key = result.stdout.strip()
    if not re.fullmatch(
        r"(?:ssh-rsa|ssh-ed25519) [A-Za-z0-9+/]+={0,3}(?: .*)?", public_key
    ):
        raise ValueError("The PEM must contain a supported RSA or ED25519 SSH key.")
    if args.admin_cidr:
        cidr = operator_cidr(args.admin_cidr)
    else:
        try:
            with urlopen("https://checkip.amazonaws.com", timeout=10) as response:
                address = response.read(128).decode("ascii").strip()
            cidr = operator_cidr(address + "/32")
        except (OSError, URLError, UnicodeError, ValueError) as exc:
            raise ValueError(
                "Could not detect public IPv4. Rerun with --admin-cidr YOUR_PUBLIC_IPV4/32."
            ) from exc
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+\+k3s[0-9]+", args.k3s_version):
        raise ValueError("Use a pinned release such as v1.34.1+k3s1.")
    destination = (
        Path(__file__).resolve().parents[1]
        / "infra/terraform/operator.auto.tfvars.json"
    )
    values = json.loads(destination.read_text()) if destination.exists() else {}
    values.update(
        admin_cidr=cidr, k3s_version=args.k3s_version, ssh_public_key=public_key
    )
    with destination.open("w", encoding="utf-8") as stream:
        destination.chmod(0o600)
        json.dump(values, stream, indent=2)
        stream.write("\n")
    print(
        f"Prepared {destination.name}: operator {cidr}, K3s {args.k3s_version}, SSH public key configured."
    )
    print("Private PEM remains outside Terraform. No AWS resources were changed.")
    print(
        "Next: cd infra/terraform; terraform init; terraform validate; terraform plan"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--key", type=Path, required=True, help="Path to your local private PEM file"
    )
    parser.add_argument(
        "--admin-cidr", help="Your public IPv4/32; detected automatically when omitted"
    )
    parser.add_argument(
        "--k3s-version",
        default="v1.34.1+k3s1",
        help="Pinned release, defaults to the repository's example release",
    )
    args = parser.parse_args()
    try:
        prepare(args)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
