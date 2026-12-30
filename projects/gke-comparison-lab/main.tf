terraform { required_providers { google = { source="hashicorp/google", version="~> 5.0" } } }
variable "project" { type=string }
provider "google" { project=var.project, region="asia-south1" }
resource "google_container_cluster" "gke" { name="gke-lab", location="asia-south1-a", initial_node_count=2, node_config { machine_type="e2-medium" } }
