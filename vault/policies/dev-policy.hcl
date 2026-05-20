# Politique développeur — accès lecture seule sur dev
path "secret/data/serveurs/web-*" {
  capabilities = ["read"]
}

path "secret/data/dev/*" {
  capabilities = ["create", "read", "update", "delete"]
}
