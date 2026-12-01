terraform {
  required_version = ">= 1.6"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region  = var.region
  profile = "admin"
}

variable "region" {
  type    = string
  default = "eu-north-1" # Stockholm
}

variable "bucket_name" {
  type        = string
  description = "Globally unique"
}

variable "alert_email" {
  type = string
}

# --- Data lake bucket ---
resource "aws_s3_bucket" "data-lake" {
  bucket = var.bucket_name
}

resource "aws_s3_bucket_public_access_block" "lake" {
  bucket                  = aws_s3_bucket.data-lake.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# --- Pipeline user: read/write this bucket only ---
resource "aws_iam_user" "airflow" {
  name = "airflow"
}

data "aws_iam_policy_document" "lake_rw" {
  statement {
    actions   = ["s3:ListBucket"]
    resources = [aws_s3_bucket.data-lake.arn]
  }
  statement {
    actions   = ["s3:GetObject", "s3:PutObject", "s3:DeleteObject"]
    resources = ["${aws_s3_bucket.data-lake.arn}/*"]
  }
}

resource "aws_iam_user_policy" "airflow_lake" {
  name   = "lake-read-write"
  user   = aws_iam_user.airflow.name
  policy = data.aws_iam_policy_document.lake_rw.json
}

# --- $1 monthly budget alert ---
resource "aws_budgets_budget" "monthly" {
  name         = "monthly-1-usd"
  budget_type  = "COST"
  limit_amount = "1"
  limit_unit   = "USD"
  time_unit    = "MONTHLY"

  cost_types {
    include_credit = false # alert on usage before credits
  }

  notification {
    comparison_operator        = "GREATER_THAN"
    threshold                  = 100
    threshold_type             = "PERCENTAGE"
    notification_type          = "ACTUAL"
    subscriber_email_addresses = [var.alert_email]
  }
}

output "bucket_name" {
  value = aws_s3_bucket.data-lake.bucket
}