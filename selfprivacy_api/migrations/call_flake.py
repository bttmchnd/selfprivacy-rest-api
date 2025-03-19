from selfprivacy_api.migrations.migration import Migration

FLAKE_PATH = "/etc/nixos/flake.nix"


class RemoveSpModulesInput(Migration):
    """ Removes sp-modules input and changes invocation of nixosConfigurations-fun to pass path to the sp-modules flake """

    def get_migration_name(self) -> str:
        return "remove_sp_modules_input"

    def get_migration_description(self) -> str:
        return "Removes sp-modules input in flake and changes invocation of nixosConfigurations-fun to pass path to the sp-modules flake"

    def is_migration_needed(self) -> bool:
        with open(FLAKE_PATH) as flake:
            for line in file:
                if "inputs.sp-modules" in line:
                    return true
        return false

    def migrate(self) -> None:
        content = ""
        with open(FLAKE_PATH) as flake:
            for line in file:
                if line.strip().startswith("inputs.sp-modules"):
                    pass # don't copy the line where we include sp-modules, basically remove it.
                elif line.strip().startswith("sp-modules ="):
                    content += '        sp-modules-flake = ./sp-modules;\n'
                else:
                    content += line
                    content += "\n"

        # sp-nixos-upgrade service will update /etc/nixos/sp-modules and create separate flake.lock for it,
        # which allows us to safely call-flake it.

        upgrade_system()
