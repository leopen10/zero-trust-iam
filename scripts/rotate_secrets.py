#!/usr/bin/env python3
"""
rotate_secrets.py — Rotation automatique des secrets dans Vault
"""
import hvac
import secrets
import string
import json
from datetime import datetime


def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")
    with open("/tmp/vault_rotation.log", "a") as f:
        f.write(f"[{timestamp}] {message}\n")


def generate_password(length=24):
    """Génère un mot de passe fort aléatoire."""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def rotate_secret(client, path, username):
    """Tourne le mot de passe d'un serveur."""
    new_password = generate_password()
    old_secret = client.secrets.kv.v2.read_secret_version(
        path=path,
        mount_point='secret'
    )
    old_password = old_secret['data']['data'].get('password', 'unknown')

    client.secrets.kv.v2.create_or_update_secret(
        path=path,
        secret={
            'username': username,
            'password': new_password,
            'host': old_secret['data']['data'].get('host', ''),
            'rotated_at': datetime.now().isoformat(),
            'previous_version': old_secret['data']['metadata']['version']
        },
        mount_point='secret'
    )

    log(f"Secret {path} tourné — nouvelle version créée")
    log(f"Ancien mot de passe : {old_password[:4]}*** (masqué)")
    log(f"Nouveau mot de passe : {new_password[:4]}*** (masqué)")

    return new_password


def main():
    client = hvac.Client(
        url='http://127.0.0.1:8200',
        token='root-token'
    )

    if not client.is_authenticated():
        log("ERREUR : Vault non accessible")
        return

    log("=" * 50)
    log("ROTATION DES SECRETS — DÉMARRAGE")
    log("=" * 50)

    serveurs = [
        {"path": "serveurs/db-01", "username": "admin"},
        {"path": "serveurs/web-01", "username": "ansible"},
    ]

    for serveur in serveurs:
        try:
            rotate_secret(client, serveur["path"], serveur["username"])
        except Exception as e:
            log(f"Erreur pour {serveur['path']} : {e}")

    log("ROTATION TERMINÉE")
    log("=" * 50)


if __name__ == "__main__":
    main()
