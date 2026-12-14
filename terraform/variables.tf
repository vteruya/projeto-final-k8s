variable "aws_region" {
  description = "Região AWS onde o cluster será criado."
  type        = string
}

variable "key_pair_name" {
  description = "Nome de um Key Pair SSH já criado na mesma região AWS."
  type        = string
}

variable "instance_type" {
  description = "Tipo das instâncias do cluster. O enunciado recomenda t3.medium."
  type        = string
  default     = "t3.medium"
}

variable "ssh_cidr" {
  description = "CIDR autorizado para SSH. O enunciado pede 0.0.0.0/0; prefira seu IP público/32 quando possível."
  type        = string
  default     = "0.0.0.0/0"
}
