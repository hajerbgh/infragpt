output "ec2_instance_id" {
  description = "ID de l'instance EC2"
  value       = aws_instance.app_server.id
}

output "ec2_public_ip" {
  description = "IP publique de l'instance EC2"
  value       = aws_instance.app_server.public_ip
}

output "sns_topic_arn" {
  description = "ARN du topic SNS"
  value       = aws_sns_topic.alerts.arn
}

output "lambda_function_name" {
  description = "Nom de la fonction Lambda"
  value       = aws_lambda_function.ai_agent.function_name
}
