# Zero-Trust IAM

![CI](https://github.com/leopen10/zero-trust-iam/actions/workflows/ci.yml/badge.svg)

Plateforme de gestion des identités et des accès Zero-Trust avec HashiCorp Vault —
rotation automatique des secrets et politiques d'accès granulaires.

## Problème résolu

Les mots de passe statiques sont la principale cause de failles de sécurité en entreprise.
Ce projet implémente une gestion des secrets dynamique où aucun mot de passe
n'est jamais connu d'un humain en production.

## Ce que fait ce projet

- **Vault** — coffre-fort numérique pour tous les secrets
- **Rotation automatique** — les mots de passe changent automatiquement
- **Politiques d'accès** — chaque rôle n'accède qu'à ce dont il a besoin
- **Audit** — chaque accès est tracé et auditable

## Résultats prouvés

Avant : mot de passe statique "MonMotDePasseDB"
Après : "rD3$fyjtvGHkrpq#jEmmybOg" (24 caractères, changé automatiquement)
Accès dev sur db-01 → 403 Permission denied  ✓
Accès ops sur db-01 → autorisé               ✓

## Stack technique

| Composant | Version |
|---|---|
| HashiCorp Vault | 2.0.1 |
| Python | 3.12 |
| hvac (client Vault) | 2.4.0 |

## Installation

```bash
git clone https://github.com/leopen10/zero-trust-iam.git
cd zero-trust-iam
pip install hvac

# Démarrer Vault en mode dev
vault server -dev -dev-root-token-id="root-token" &
export VAULT_ADDR='http://127.0.0.1:8200'
export VAULT_TOKEN='root-token'
```

## Usage

```bash
# Stocker un secret
vault kv put secret/serveurs/db-01 password="xxx" username="admin"

# Rotation automatique
python3 scripts/rotate_secrets.py

# Appliquer les politiques
vault policy write dev-policy vault/policies/dev-policy.hcl
vault policy write ops-policy vault/policies/ops-policy.hcl
```

## Auteur

**Leonel Pengou** — Cloud & DevOps Engineer
[GitHub](https://github.com/leopen10) •
[LinkedIn](https://linkedin.com/in/leonel-magloire-pengou-mba)
