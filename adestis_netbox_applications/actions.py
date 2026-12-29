try:
    from netbox.object_actions import ObjectAction
except ModuleNotFoundError as exc:
    if exc.name != 'netbox.object_actions':
        raise

    class ObjectAction:
        multi = False

    _legacy_actions = True
else:
    _legacy_actions = False


class PermissionOnlyAction(ObjectAction):
    @classmethod
    def render(cls, context, obj, **kwargs):
        return ''


class VirtualMachineApplicationAdd(PermissionOnlyAction):
    name = 'add'
    permissions_required = {'add'}


class VirtualMachineApplicationAssign(PermissionOnlyAction):
    name = 'assign'
    permissions_required = {'view', 'change'}


class VirtualMachineApplicationExport(PermissionOnlyAction):
    name = 'export'
    permissions_required = {'view'}


class BulkRemoveInstalledApplication(PermissionOnlyAction):
    name = 'bulk_remove_installedapplication'
    permissions_required = {'change'}
    multi = True


class BulkRemoveSoftware(PermissionOnlyBulkAction):
    name = 'bulk_remove_software'
    permissions_required = {'change'}


_actions = (
    VirtualMachineApplicationAdd,
    VirtualMachineApplicationAssign,
    VirtualMachineApplicationExport,
    BulkRemoveInstalledApplication,
)

if _legacy_actions:
    VIRTUAL_MACHINE_APPLICATION_ACTIONS = {
        action.name: action.permissions_required for action in _actions
    }
else:
    VIRTUAL_MACHINE_APPLICATION_ACTIONS = _actions
