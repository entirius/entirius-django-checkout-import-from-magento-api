# Changelog

## Unreleased

- The label in the Django admin and in the module registry is "Order Status Import from Magento 2" (was "Order Import
  from Magento"): the module imports order statuses, not orders. Package name, app label and settings are unchanged.

## 2.0.1 — 2026-11-29

- The app is listed in the module registry: its AppConfig sets `is_volkanos = True`, so django-munin's
  `GET /api/munin/v2/` reports it under the key `checkout_import_from_magento_api`. Before, the registry left it out
  although it was installed. Its label there and in the Django admin is "Order Import from Magento" (was
  "Django_Checkout_Import_From_Magento_Api").
