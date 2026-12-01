# Add VPC, node pool/cluster, storage, or kind module resources here per your target environment
resource "null_resource" "cluster_placeholder" {
  triggers = {
    cluster_name = var.cluster_name
  }
}
