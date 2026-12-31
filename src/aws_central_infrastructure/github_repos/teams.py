# ============== WARNING ==============================================================================
# File is managed by copier template: gh:LabAutomationAndScreening/copier-aws-central-infrastructure.git
# See .config/.copier-managed-files.json for details.
#
# You are welcome to make changes to this file in your repo if they are custom to your project,
# but if the change should be shared with other projects, please backport it to the template repo.
# =====================================================================================================
from .lib import ROOT_GITHUB_ADMIN_USERNAME
from .lib import GithubOrgMembers
from .lib import GithubTeamConfig


def define_team_configs(
    *, configs: list[GithubTeamConfig], dev_sec_ops_team_config: GithubTeamConfig
) -> GithubOrgMembers:
    """Create the configurations for the repositories.

    example: `configs.append(GithubTeamConfig(name="Manhattan Project Team", description="Working on something big"))`
    """
    _ = dev_sec_ops_team_config  # this line can be removed once any adjustments have been made to the DevSecOps team config
    org_members = GithubOrgMembers(org_admins=[ROOT_GITHUB_ADMIN_USERNAME])
    org_members.everyone.extend(["zendern", "idonaldson"])
    configs.append(
        GithubTeamConfig(
            name="Super Maintainers",
            description="Members may merge pull requests without an approving review on repos that opt in via review_exempt_teams. CI still applies.",
            members=["ejfine"],
        )
    )
    configs.append(
        GithubTeamConfig(
            name="Copier Templates",
            description="Copier Templates Team",
            members=["ejfine", "zendern", "idonaldson"],
            repo_permissions={
                "copier-base-template": "push",
                "copier-aws-organization": "push",
                "copier-aws-central-infrastructure": "push",
                "copier-python-package-template": "push",
                "copier-pulumi-project": "push",
                "copier-nuxt-python-intranet-app": "push",
                "copier-nuxt-static-aws": "push",
                "copier-vue-package-template": "push",
                "copier-generic-project": "push",
                "copier-dotnet-plugin-template": "push",
            },
        )
    )
    configs.append(
        GithubTeamConfig(
            name="Pulumi Libraries",
            description="Pulumi Libraries Team",
            members=["ejfine", "zendern", "idonaldson"],
            repo_permissions={
                "ephemeral-pulumi-deploy": "push",
                "lab-auto-pulumi": "push",
            },
        )
    )
    configs.append(
        GithubTeamConfig(
            name="LaTeX",
            description="LaTeX Team",
            members=["ejfine", "zendern", "idonaldson"],
            repo_permissions={
                "latex-presentations": "push",
            },
        )
    )

    return org_members
