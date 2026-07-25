output "instance_id" {
  description = "KVStore instance ID"
  value       = alicloud_kvstore_instance.this.id
}

output "connection_domain" {
  description = "Private connection endpoint"
  value       = alicloud_kvstore_instance.this.connection_domain
}
