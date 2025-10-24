variable "aws_region" {
  description = "Região AWS"
  type        = string
  default     = "us-west-2"
}

variable "lambda_name" {
  description = "Nome da função Lambda"
  type        = string
  default     = "image-resizer-lambda"
}

variable "bucket_name" {
  description = "Bucket S3 para uploads e thumbnails"
  type        = string
  default     = "image-resizer-bucket-marcelo-2025"
}
