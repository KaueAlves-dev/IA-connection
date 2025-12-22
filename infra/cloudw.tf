# Ajustando o tempo de retencao dos logs no cloudwatch para essa lambda
resource "aws_cloudwatch_log_group" "lambda_log_group" {
  name              = "/aws/lambda/lambda_consumer_ia"
  retention_in_days = 1  # opcoes: 1, 3, 7, 30, 90, etx
}