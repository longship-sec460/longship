# Infrastructure for hosting Longship manifests (example only; never applied in class)
provider "aws" {
  region = "us-west-2"
}

resource "aws_s3_bucket" "manifests" {
  bucket = "longship-manifests-example"
}

resource "aws_s3_bucket_acl" "manifests" {
  bucket = aws_s3_bucket.manifests.id
  acl    = "public-read"
}

resource "aws_security_group" "harbor" {
  name        = "longship-harbor"
  description = "Longship app server"

  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    description = "App"
    from_port   = 5000
    to_port     = 5000
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
