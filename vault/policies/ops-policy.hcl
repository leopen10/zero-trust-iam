# Politique ops — accès complet sur production
path "secret/data/serveurs/*" {
  capabilities = ["create", "read", "update", "delete"]
}

path "secret/metadata/serveurs/*" {
  capabilities = ["list", "read"]
}
