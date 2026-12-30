terraform {
  required_version = ">= 1.6"
  required_providers { aws = { source = "hashicorp/aws", version = "~> 5.0" } }
}
variable "region" { type = string, default = "ap-south-1" }
variable "name" { type = string, default = "s3-cloudfront-site" }
provider "aws" { region = var.region }
resource "aws_s3_bucket" "site" { bucket="${var.name}-site" }
resource "aws_cloudfront_origin_access_control" "oac" { name=var.name, origin_access_control_origin_type="s3", signing_behavior="always", signing_protocol="sigv4" }
resource "aws_cloudfront_distribution" "cdn" { enabled=true, default_root_object="index.html", origin { domain_name=aws_s3_bucket.site.bucket_regional_domain_name, origin_id="s3", origin_access_control_id=aws_cloudfront_origin_access_control.oac.id }, default_cache_behavior { allowed_methods=["GET","HEAD"], cached_methods=["GET","HEAD"], target_origin_id="s3", viewer_protocol_policy="redirect-to-https", forwarded_values { query_string=false, cookies { forward="none" } } }, restrictions { geo_restriction { restriction_type="none" } }, viewer_certificate { cloudfront_default_certificate=true } }
output "project" { value = var.name }
