variable "region" {
  type    = string
  default = "ap-south-1"
}
variable "project" {
  type    = string
  default = "schoolroom"
  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{2,24}$", var.project))
    error_message = "Use 3–25 lowercase letters, digits or hyphens, starting with a letter."
  }
}
variable "admin_cidr" {
  type        = string
  description = "Your public IPv4 followed by /32 (for example 198.51.100.20/32), not yes. Run scripts/prepare-terraform.py to configure it."
  validation {
    condition     = can(cidrnetmask(var.admin_cidr)) && endswith(var.admin_cidr, "/32")
    error_message = "Enter your public IPv4 followed by /32, not yes. Or run python3 scripts/prepare-terraform.py from the project root."
  }
}
variable "ssh_public_key" {
  type        = string
  default     = null
  description = "Optional OpenSSH public key. The preparation script derives this from your PEM without copying the private key. Null keeps SSM-only access."
  validation {
    condition     = var.ssh_public_key == null ? true : can(regex("^(ssh-rsa|ssh-ed25519) [A-Za-z0-9+/]+={0,3}([ ].*)?$", trimspace(var.ssh_public_key)))
    error_message = "Provide an RSA or ED25519 OpenSSH public key, never a private PEM key."
  }
}
variable "instance_type" {
  type    = string
  default = "t3.medium"
}
variable "k3s_version" {
  type        = string
  description = "Explicit K3s release to install, such as v1.34.1+k3s1. Verify support before applying."
  validation {
    condition     = can(regex("^v[0-9]+[.][0-9]+[.][0-9]+[+]k3s[0-9]+$", var.k3s_version))
    error_message = "Provide a pinned K3s version."
  }
}
