output "lambda_function_name" {
  description = "Nome da função Lambda"
  value       = aws_lambda_function.image_resizer.function_name
}

output "s3_bucket_name" {
  description = "Nome do bucket S3"
  value       = aws_s3_bucket.image_bucket.bucket
}
