terraform {
  required_version = ">= 1.6"
  required_providers { aws = { source = "hashicorp/aws", version = "~> 5.0" } }
}
variable "region" { type = string, default = "ap-south-1" }
variable "name" { type = string, default = "terraform-modules-tests" }
provider "aws" { region = var.region }
resource "aws_s3_bucket" "example" { bucket = "${var.name}-example", tags = { Project = var.name, ManagedBy = "terraform" } }
output "project" { value = var.name }
