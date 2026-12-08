# AWS infrastructure setup

From the project root, prepare the operator inputs with your existing EC2 private key:

```sh
python3 scripts/prepare-terraform.py --key "/absolute/path/to/your-key.pem"
```

The helper detects your public IPv4 and derives the OpenSSH public key using
`ssh-keygen`. It writes `operator.auto.tfvars.json`, which Terraform loads
automatically and Git ignores. The private PEM stays at its original path and
never enters Terraform configuration or state. If automatic IP detection fails,
pass `--admin-cidr YOUR_PUBLIC_IPV4/32`. Rerun the helper when your public IP changes.
Use `--k3s-version` to select a different verified, pinned release; the default
matches the repository example, `v1.34.1+k3s1`.

Configure only real operator inputs. Do not keep a conflicting `admin_cidr` or
`k3s_version` in another auto-loaded variable file. Explicit command-line `-var`
or `-var-file` arguments can override the generated settings.

After AWS account authentication is available, run from this directory:

```sh
terraform init
terraform fmt -check
terraform validate
terraform plan
terraform apply
terraform output
```

Review the plan before approving. Apply provisions chargeable AWS infrastructure.
Adding or changing an EC2 launch key can replace an existing node: review the plan
and protect database data before proceeding.

When `ssh_public_key` is configured, Terraform imports that public key under a
new project-prefixed EC2 key-pair name and allows SSH only from `admin_cidr`.
It does not depend on the PEM filename matching a key-pair name already in AWS.
After provisioning and boot completion, connect using:

```sh
ssh -i "/absolute/path/to/your-key.pem" "$(terraform output -raw ssh_target)"
```

SSM access remains available through `terraform output -raw connect_command`.
Omitting `ssh_public_key` (its default is null) retains SSM-only management and
does not open port 22. A PEM authenticates SSH access to EC2; it does not supply
AWS API credentials for Terraform or the AWS CLI.

The startup script installs K3s. Application manifests, secrets, a reachable
image and ingress TLS still require the first-deployment procedure in the project.
