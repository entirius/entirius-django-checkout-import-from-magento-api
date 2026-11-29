# Changelog

## 2.0.1 — 2026-11-29

- The app is listed in the module registry: its AppConfig sets `is_volkanos = True`, so django-munin's
  `GET /api/munin/v2/` reports it under the key `checkout_import_from_magento_api`. Before, the registry left it out
  although it was installed. Its label there and in the Django admin is "Order Import from Magento" (was
  "Django_Checkout_Import_From_Magento_Api").
