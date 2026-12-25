# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

from django.apps import AppConfig


class DjangoCheckoutExportFromMagentoApiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "django_checkout_import_from_magento_api"
    verbose_name = "Order Status Import from Magento 2"
    is_volkanos = True
