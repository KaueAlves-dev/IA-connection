resource "aws_lambda_function" "lambda_consumer_ia" {
  function_name    = "lambda_consumer_ia"
  handler          = "lambda_function.lambda_handler"
  role             = aws_iam_role.lambda_role.arn
  runtime          = "python3.9"
  filename         = "../lambda_function.zip"
  source_code_hash = filebase64sha256("../lambda_function.zip")
  environment {
    variables = {
      SQS_URL= ""
      
    }
    
  }


}

resource "aws_lambda_permission" "lambda_permission" {
  statement_id  = "AllowSQSInvokeLambda"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.lambda_consumer_ia.function_name
  principal     = "sqs.amazonaws.com" # quem está autorizado (SQS)
  source_arn    = "arn:aws:sqs:us-east-1:787860407830:sqs-lambda-organizer.fifo"

}

