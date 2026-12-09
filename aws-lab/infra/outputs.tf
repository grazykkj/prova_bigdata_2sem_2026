output "bucket_name" {
  description = "Nome do bucket S3"
  value       = awscc_s3_bucket.lake.bucket_name
}

output "glue_job_name" {
  description = "Nome do Glue Job"
  value       = aws_glue_job.etl.name
}

output "glue_database_name" {
  description = "Nome do banco Glue Catalog"
  value       = aws_glue_catalog_database.mercadofacil.name
}

output "glue_crawler_name" {
  description = "Nome do crawler Gold"
  value       = aws_glue_crawler.gold.name
}
