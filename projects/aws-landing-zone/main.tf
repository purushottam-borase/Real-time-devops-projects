terraform {
  required_version = ">= 1.6"
  required_providers { aws = { source = "hashicorp/aws", version = "~> 5.0" } }
}
variable "region" { type = string, default = "ap-south-1" }
variable "name" { type = string, default = "aws-landing-zone" }
provider "aws" { region = var.region }
resource "aws_cloudtrail" "main" { name=var.name, s3_bucket=aws_s3_bucket.trail.id, is_multi_region_trail=true, enable_log_file_validation=true }
resource "aws_s3_bucket" "trail" { bucket="${var.name}-trail-logs" }
resource "aws_guardduty_detector" "main" { enable=true }
output "project" { value = var.name }
