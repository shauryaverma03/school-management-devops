output "instance_id" {
  value = aws_instance.node.id
}
output "public_ip" {
  value = aws_instance.node.public_ip
}
output "backup_bucket" {
  value = aws_s3_bucket.backup.id
}
output "connect_command" {
  value = "aws ssm start-session --target ${aws_instance.node.id} --region ${var.region}"
}
output "ssh_target" {
  description = "Use ssh -i /path/to/your.pem with this target when SSH is enabled."
  value       = var.ssh_public_key == null ? null : "ubuntu@${aws_instance.node.public_ip}"
}
