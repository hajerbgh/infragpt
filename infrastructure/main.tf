# ─────────────────────────────────────────────────────────────
# Provider AWS → redirigé vers LocalStack (gratuit, local)
# ─────────────────────────────────────────────────────────────
provider "aws" {
  region                      = var.aws_region
  access_key                  = "test"
  secret_key                  = "test"
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true

  endpoints {
    ec2        = "http://localhost:4566"
    lambda     = "http://localhost:4566"
    cloudwatch = "http://localhost:4566"
    sns        = "http://localhost:4566"
    iam        = "http://localhost:4566"
    logs       = "http://localhost:4566"
    s3         = "http://localhost:4566"
  }
}

# ─────────────────────────────────────────────────────────────
# EC2 — Serveur applicatif (simulé par LocalStack)
# ─────────────────────────────────────────────────────────────
resource "aws_instance" "app_server" {
  ami           = var.ami_id
  instance_type = var.instance_type

  tags = {
    Name      = "InfraGPT-App"
    ManagedBy = "Terraform"
    Env       = "local"
  }
}

# ─────────────────────────────────────────────────────────────
# SNS — Bus de messages pour les alertes
# ─────────────────────────────────────────────────────────────
resource "aws_sns_topic" "alerts" {
  name = "infragpt-alerts"
}

resource "aws_sns_topic_subscription" "lambda_trigger" {
  topic_arn = aws_sns_topic.alerts.arn
  protocol  = "lambda"
  endpoint  = aws_lambda_function.ai_agent.arn
}

# ─────────────────────────────────────────────────────────────
# CloudWatch — Alarme CPU
# ─────────────────────────────────────────────────────────────
resource "aws_cloudwatch_metric_alarm" "high_cpu" {
  alarm_name          = "infragpt-high-cpu"
  comparison_operator = "GreaterThanThreshold"
  evaluation_periods  = "2"
  metric_name         = "CPUUtilization"
  namespace           = "AWS/EC2"
  period              = "120"
  statistic           = "Average"
  threshold           = var.cpu_threshold
  alarm_description   = "CPU trop élevé — agent IA activé"
  alarm_actions       = [aws_sns_topic.alerts.arn]

  dimensions = {
    InstanceId = aws_instance.app_server.id
  }
}

# ─────────────────────────────────────────────────────────────
# IAM — Permissions pour Lambda
# ─────────────────────────────────────────────────────────────
resource "aws_iam_role" "lambda_role" {
  name = "infragpt-lambda-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action    = "sts:AssumeRole"
      Effect    = "Allow"
      Principal = { Service = "lambda.amazonaws.com" }
    }]
  })
}

resource "aws_iam_role_policy" "lambda_cloudwatch" {
  name = "infragpt-lambda-cloudwatch"
  role = aws_iam_role.lambda_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["cloudwatch:*", "logs:*", "ec2:*", "sns:*"]
      Resource = "*"
    }]
  })
}

# ─────────────────────────────────────────────────────────────
# Lambda — Déclencheur de l'agent IA
# ─────────────────────────────────────────────────────────────
data "archive_file" "lambda_zip" {
  type        = "zip"
  source_dir  = "${path.module}/../lambda"
  output_path = "${path.module}/lambda_function.zip"
}

resource "aws_lambda_function" "ai_agent" {
  filename      = data.archive_file.lambda_zip.output_path
  function_name = "infragpt-ai-agent"
  role          = aws_iam_role.lambda_role.arn
  handler       = "lambda_handler.handler"
  runtime       = "python3.11"
  timeout       = 120

  environment {
    variables = {
      GROQ_API_KEY      = var.groq_api_key
      AWS_ENDPOINT_URL  = "http://localstack:4566"
    }
  }

  tags = {
    Name = "InfraGPT-Agent"
  }
}

resource "aws_lambda_permission" "allow_sns" {
  statement_id  = "AllowSNSInvoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.ai_agent.function_name
  principal     = "sns.amazonaws.com"
  source_arn    = aws_sns_topic.alerts.arn
}
