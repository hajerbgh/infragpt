# Playbook : upgrade de t2.micro vers t2.medium
resource "aws_instance" "app_server" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t2.medium"

  tags = {
    Name       = "InfraGPT-App"
    LastAction = "AI-ScaleUp"
    ManagedBy  = "Terraform"
  }
}
