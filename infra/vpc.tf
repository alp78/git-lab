resource "google_compute_network" "main" {
  name                    = "data-platform-vpc"
  auto_create_subnetworks = false
  project                 = "bq-wh-nb"
}

resource "google_compute_subnetwork" "data" {
  name          = "data-subnet"
  ip_cidr_range = "10.0.1.0/24"
  region        = "europe-west1"
  network       = google_compute_network.main.id
}
