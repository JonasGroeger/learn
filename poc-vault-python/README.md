# vault-poc

Reading HashiCorp Vault secrets into a Python dict via AppRole.

## Running Vault (Development)

```bash
docker run --cap-add=IPC_LOCK -e 'VAULT_DEV_ROOT_TOKEN_ID=root' -p 8200:8200 hashicorp/vault
```

This starts Vault in dev mode with root token `root` accessible at `http://localhost:8200`.

## Setup (Vault Admin)

1. Enable AppRole and create a role:
   ```bash
   vault auth enable approle
   vault write auth/approle/role/<team>.<app>.<env> \
     token_policies="<team>.<app>.<env>" \
     token_ttl=5m \
     token_max_ttl=1h
   ```

2. Fetch credentials and hand them to the user:
   ```bash
   vault read auth/approle/role/<team>.<app>.<env>/role-id
   vault write -f auth/approle/role/<team>.<app>.<env>/secret-id
   ```

## Setup (Vault User)

1. Configure:
   ```bash
   cp --no-clobber .env.example .env
   # fill in VAULT_ADDR, VAULT_ROLE_ID, VAULT_SECRET_ID
   ```

2. Run:
   ```bash
   uv run --env-file .env vault-poc
   ```
   Or source the `.env` file first:
   ```bash
   source .env && uv run vault-poc
   ```

## Usage in your own code

```python
import vault

client = vault.authenticate(vault_addr, role_id, secret_id)

# Hierarchy: Global -> Environment -> App
secrets = vault.read_secrets(client, [
    "secret/<team>/environment/shared/env",
    "secret/<team>/environment/<env>/env",
    "secret/<team>/application/<app>/<file>",
])

```
