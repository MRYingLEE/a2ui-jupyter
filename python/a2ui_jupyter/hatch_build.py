from pathlib import Path

from hatchling.builders.hooks.plugin.interface import BuildHookInterface


class CustomBuildHook(BuildHookInterface):
    def initialize(self, version, build_data):
        project_root = Path(self.root)
        helper = project_root / "src/a2ui_form"
        if not helper.is_dir():
            helper = project_root.parent / "a2ui_form" / "src" / "a2ui_form"
        if not helper.is_dir():
            raise FileNotFoundError("The sibling a2ui_form package source is missing")

        destination = "a2ui_form" if self.target_name == "wheel" else "src/a2ui_form"
        build_data["force_include"][str(helper)] = destination
