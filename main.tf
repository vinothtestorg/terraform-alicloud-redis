resource "alicloud_kvstore_instance" "this" {
  db_instance_name    = var.name
  instance_class      = var.instance_class
  instance_type       = "Redis"
  engine_version      = var.engine_version
  vswitch_id          = var.vswitch_id
  zone_id             = var.zone_id
  payment_type        = "PostPaid"
  maintain_start_time = var.maintain_start_time
  tags                = var.tags
}
