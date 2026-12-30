terraform {
  required_version = ">= 1.6"
  required_providers { aws = { source = "hashicorp/aws", version = "~> 5.0" } }
}
variable "region" { type = string, default = "ap-south-1" }
variable "name" { type = string, default = "ecr-lifecycle-promotion" }
provider "aws" { region = var.region }
resource "aws_ecr_repository" "app" { name=var.name, image_tag_mutability="IMMUTABLE", image_scanning_configuration { scan_on_push=true } }
resource "aws_ecr_lifecycle_policy" "app" { repository=aws_ecr_repository.app.name, policy=jsonencode({rules=[{rulePriority=1,description="expire untagged 7d",selection={tagStatus="untagged",countType="sinceImagePushed",countUnit="days",countNumber=7},action={type="expire"}}]}) }
output "project" { value = var.name }
