# Playbook : redémarrage du service via SSM Run Command
resource "aws_ssm_association" "restart_app" {
  name = "AWS-RunShellScript"

  targets {
    key    = "InstanceIds"
    values = [var.instance_id]
  }

  parameters = {
    commands = "sudo systemctl restart app && echo 'Service redémarré par InfraGPT'"
  }
}

variable "instance_id" {
  description = "ID de l'instance cible"
  type        = string
}
