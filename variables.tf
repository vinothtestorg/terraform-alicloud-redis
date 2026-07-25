variable "name" {
  description = "Logical name of the Redis instance"
  type        = string
}

variable "instance_class" {
  description = "AliCloud KVStore instance class (platform-resolved from the t-shirt size, never set by a BU)"
  type        = string
}

variable "engine_version" {
  description = "Redis engine version"
  type        = string
  default     = "7.0"
}

variable "vswitch_id" {
  description = "VSwitch ID (platform-injected)"
  type        = string
}

variable "zone_id" {
  description = "Availability zone (platform-injected)"
  type        = string
}

variable "tags" {
  description = "Mandatory governance tags (platform-injected)"
  type        = map(string)
  default     = {}
}

variable "maintain_start_time" {
  description = "Maintenance window start (UTC HH:mmZ)"
  type        = string
  default     = "02:00Z"
}
