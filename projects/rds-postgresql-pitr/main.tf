terraform {
  required_version = ">= 1.6"
  required_providers { aws = { source = "hashicorp/aws", version = "~> 5.0" } }
}
variable "region" { type = string, default = "ap-south-1" }
variable "name" { type = string, default = "rds-postgresql-pitr" }
provider "aws" { region = var.region }
resource "aws_db_instance" "pg" { identifier=var.name, engine="postgres", engine_version="15", instance_class="db.t3.medium", allocated_storage=50, storage_encrypted=true, backup_retention_period=7, deletion_protection=true, skip_final_snapshot=false, username="appadmin", manage_master_user_password=true }
output "project" { value = var.name }
