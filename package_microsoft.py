"""Build the URLMatcher Microsoft 365 app archive with a publisher's auth reference."""

import argparse
import json
import re
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urlparse
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    auth = parser.add_mutually_exclusive_group(required=True)
    auth.add_argument("--oauth-registration-id", help="Teams Developer Portal registration ID")
    auth.add_argument("--certification-vault", help="Publisher's Azure Key Vault HTTPS base URL")
    parser.add_argument("--output", type=Path, default=ROOT / "dist/urlmatcher-microsoft.zip")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "manifest.template.json").read_text())
    server = manifest["agentConnectors"][0]["toolSource"]["remoteMcpServer"]
    if args.certification_vault:
        vault = urlparse(args.certification_vault)
        if (vault.scheme != "https" or vault.path not in ("", "/") or vault.query or vault.fragment
                or not re.fullmatch(r"[a-zA-Z0-9-]+\.vault\.azure\.net", vault.netloc)):
            parser.error("Supply the HTTPS base URL of the certification vault.")
        server["authorization"] = {"type": "AzureKeyVault", "referenceId": vault.geturl()}
    else:
        if not re.fullmatch(r"[a-zA-Z0-9._:-]{1,128}", args.oauth_registration_id):
            parser.error("Supply the registration ID shown by Teams Developer Portal.")
        server["authorization"]["referenceId"] = args.oauth_registration_id

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=args.output.parent, suffix=".zip", delete=False) as temp:
        path = Path(temp.name)
    try:
        with ZipFile(path, "w", ZIP_DEFLATED) as archive:
            archive.writestr("manifest.json", json.dumps(manifest, indent=2))
            for filename in ("mcptools.json", "color.png", "outline.png"):
                archive.write(ROOT / filename, filename)
            if args.certification_vault:
                archive.write(ROOT / "README.md", "intro.md")
        path.replace(args.output)
    finally:
        path.unlink(missing_ok=True)
    print(args.output)


if __name__ == "__main__":
    main()
