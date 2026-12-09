resource "awscc_s3_bucket" "lake" {
  bucket_name = var.bucket_name

  public_access_block_configuration = {
    block_public_acls       = true
    block_public_policy     = true
    ignore_public_acls      = true
    restrict_public_buckets = true
  }

  ownership_controls = {
    rules = [
      {
        object_ownership = "BucketOwnerEnforced"
      }
    ]
  }
}

resource "aws_glue_catalog_database" "mercadofacil" {
  name        = "${var.project_name}_catalog"
  description = "Catalogo de dados da MercadoFacil"
}

resource "aws_glue_job" "etl" {
  name     = "${var.project_name}_etl"
  role_arn = var.lab_role_arn

  glue_version      = "4.0"
  worker_type       = var.glue_worker_type
  number_of_workers = var.glue_number_of_workers

  command {
    name            = "glueetl"
    script_location = "s3://${var.bucket_name}/scripts/etl_job.py"
    python_version  = "3"
  }

  default_arguments = {
    "--job-language"                     = "python"
    "--TempDir"                          = "s3://${var.bucket_name}/temp/"
    "--enable-metrics"                   = "true"
    "--enable-continuous-cloudwatch-log" = "true"
    "--input"                            = "s3://${var.bucket_name}/raw"
    "--output"                           = "s3://${var.bucket_name}/"
  }

  execution_property {
    max_concurrent_runs = 1
  }

  depends_on = [
    awscc_s3_bucket.lake
  ]
}

resource "aws_glue_crawler" "gold" {
  name          = "${var.project_name}-gold-crawler"
  role          = var.lab_role_arn
  database_name = aws_glue_catalog_database.mercadofacil.name

  s3_target {
    path = "s3://${var.bucket_name}/gold/"
  }

  depends_on = [
    aws_glue_catalog_database.mercadofacil,
    aws_glue_job.etl
  ]
}
