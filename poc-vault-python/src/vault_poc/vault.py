import hvac


def authenticate(vault_addr: str, role_id: str, secret_id: str) -> hvac.Client:
    client = hvac.Client(url=vault_addr)
    client.auth.approle.login(role_id=role_id, secret_id=secret_id)

    if not client.is_authenticated():
        raise RuntimeError("Vault authentication failed")

    return client


def read_secrets(client: hvac.Client, paths: list[str]) -> dict[str, str]:
    secrets = {}

    for path in paths:
        mount, key_part = path.split("/", 1)
        response = client.secrets.kv.v2.read_secret_version(
            path=key_part,
            mount_point=mount,
        )
        secrets.update(response["data"]["data"])

    return secrets
