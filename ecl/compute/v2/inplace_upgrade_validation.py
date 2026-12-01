# -*- coding: utf-8 -*-

from ecl.compute import compute_service
from ecl import resource2


class InplaceUpgradeValidation(resource2.Resource):
    base_path = '/servers/%(server_id)s/inplace_upgrades/validation'
    service = compute_service.ComputeService()

    # capabilities
    allow_create = False
    allow_get = True
    allow_delete = False
    allow_list = False
    allow_update = False

    server_id = resource2.URI("server_id")
    instance_id = resource2.Body("instance_id")
    validation = resource2.Body("validation")
    upgradable_targets = resource2.Body("upgradable_targets")

    def get(self, session, requires_id=False):
        return super(InplaceUpgradeValidation, self).get(session, False)
