variable "aws_region" {
  description = "Regiao AWS"
  type        = string
  default     = "us-east-1"
}

variable "lab_role_arn" {
  description = "ARN da LabRole do AWS Academy"
  type        = string
}

variable "bucket_name" {
  description = "Nome globalmente unico do bucket"
  type        = string
}

variable "project_name" {
  description = "Nome do projeto"
  type        = string
  default     = "mercadofacil"
}

variable "glue_worker_type" {
  description = "Tipo de worker do Glue"
  type        = string
  default     = "G.1X"
}

variable "glue_number_of_workers" {
  description = "Quantidade de workers"
  type        = number
  default     = 2
}
