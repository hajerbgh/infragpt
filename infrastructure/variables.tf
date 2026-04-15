variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "instance_type" {
  description = "Type de l'instance EC2"
  type        = string
  default     = "t2.micro"
}

variable "ami_id" {
  description = "AMI (factice pour LocalStack)"
  type        = string
  default     = "ami-00000000"
}

variable "cpu_threshold" {
  description = "Seuil CPU pour déclencher l'alarme (%)"
  type        = number
  default     = 80
}

variable "groq_api_key" {
  description = "Clé API Groq pour l'agent IA"
  type        = string
  sensitive   = true
  default     = ""
}
