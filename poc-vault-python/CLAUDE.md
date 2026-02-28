# Proof of Concept: Python / Vault Integration

Integrating a Python application with Hashicorp Vault via AppRole.
Read secrets into a dict from various paths.

# Context

* We have a HashiCorp Vault running at localhost:8200 with the root token `root`.
* Use `hvac` as a library
* Use `uv` as a package manager

## Code Style

* Code in Python using Python Best Practices
* Design it to be easy to read