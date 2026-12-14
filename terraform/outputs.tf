output "master_public_ip" {
  description = "IP público do nó master."
  value       = aws_instance.node["k8s-master"].public_ip
}

output "worker_public_ips" {
  description = "IPs públicos dos nós workers."
  value = {
    for name in ["k8s-worker-1", "k8s-worker-2"] : name => aws_instance.node[name].public_ip
  }
}

output "security_group_id" {
  description = "ID do Security Group do cluster."
  value       = aws_security_group.cluster.id
}
