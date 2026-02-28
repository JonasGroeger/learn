import os

from vault_poc import vault


def main() -> None:
    vault_addr = os.environ["VAULT_ADDR"]
    role_id = os.environ["VAULT_ROLE_ID"]
    secret_id = os.environ["VAULT_SECRET_ID"]

    # Paths are ordered from lowest to highest precedence:
    # shared → environment → app (later paths overwrite earlier ones on conflict)
    secret_paths = [
        "secret/a-team/environment/shared/env",
        "secret/a-team/environment/prod/env",
        "secret/a-team/application/poc/app",
    ]

    vault_client = vault.authenticate(vault_addr, role_id, secret_id)
    secrets: dict[str, str] = vault.read_secrets(vault_client, secret_paths)

    print(f"Loaded {len(secrets)} keys from {len(secret_paths)} path(s):")
    for key, value in secrets.items():
        print(f"  {key}: {'*' * len(value)}")


if __name__ == "__main__":
    main()
