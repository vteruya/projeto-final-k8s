# Projeto Final DevOps

Aplicação TodoList em Flask implantada em um cluster MicroK8s de três nós na AWS. A infraestrutura é criada com Terraform, o cluster é configurado com Ansible e o GitHub Actions publica a imagem e reinicia a aplicação.

## Componentes

- `terraform/`: VPC, Security Group e instâncias EC2.
- `ansible/`: inventário dinâmico e configuração do MicroK8s.
- `kubernetes/`: PostgreSQL, migração, aplicação e Service NodePort 30001.
- `todolist/app/`: aplicação Flask e Dockerfile.
- `.github/workflows/deploy.yml`: build, publicação e deploy automático na branch `main`.

## Acesso à aplicação

Abra `http://<IP-PUBLICO-DE-UM-WORKER>:30001`.

## Segredos do GitHub Actions

Configure `DOCKER_USERNAME`, `DOCKER_PASSWORD` (use um token de acesso do Docker Hub), `MASTER_IP` e `SSH_PRIVATE_KEY` em **Settings → Secrets and variables → Actions**. Não versione chaves privadas, tokens, `terraform.tfstate` ou `terraform.tfvars`.
