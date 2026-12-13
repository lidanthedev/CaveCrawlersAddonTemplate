import re
import shutil
from pathlib import Path

OLD_NAME = "MyAddon"
OLD_GROUP = "com.example"
OLD_PACKAGE = "com.example.myaddon"
OLD_ABILITY_PREFIX = "MYADDON_"


def replace_in_file(path: Path, replacements: list[tuple[str, str]]) -> None:
    content = path.read_text(encoding="utf-8")
    for old, new in replacements:
        content = content.replace(old, new)
    path.write_text(content, encoding="utf-8")
    print(f"Updated '{path}'")


def main() -> None:
    old_package_path = Path("src/main/java", *OLD_PACKAGE.split("."))
    if not old_package_path.exists():
        raise FileNotFoundError(f"'{old_package_path}' does not exist. Was the project already renamed?")

    new_name = input("Enter the new project name (e.g. FishingAddon): ").strip()
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", new_name):
        raise ValueError("The project name must start with a letter and contain only letters and digits.")
    new_group = input(f"Enter your group (e.g. me.yourname) [{OLD_GROUP}]: ").strip() or OLD_GROUP
    if not re.fullmatch(r"[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*", new_group):
        raise ValueError("The group must be lowercase dot-separated words, like me.yourname.")
    new_package = f"{new_group}.{new_name.lower()}"
    new_package_path = Path("src/main/java", *new_package.split("."))
    if new_package_path.exists():
        raise FileExistsError(f"'{new_package_path}' already exists.")

    print(f"Project name: {OLD_NAME} -> {new_name}")
    print(f"Group: {OLD_GROUP} -> {new_group}")
    print(f"Package: {OLD_PACKAGE} -> {new_package}")
    print(f"Ability ID prefix: {OLD_ABILITY_PREFIX} -> {new_name.upper()}_")
    if input("Are you sure you want to proceed? (y/n): ").strip().lower() != "y":
        print("Renaming cancelled.")
        return

    replacements = [(OLD_PACKAGE, new_package), (OLD_NAME, new_name),
                    (OLD_ABILITY_PREFIX, new_name.upper() + "_")]
    files = [Path("settings.gradle.kts"), Path("src/main/resources/plugin.yml"), Path("README.md"),
             *old_package_path.rglob("*.java")]
    for file in files:
        replace_in_file(file, replacements)
    replace_in_file(Path("build.gradle.kts"), [(f'group = "{OLD_GROUP}"', f'group = "{new_group}"')])

    new_package_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(old_package_path, new_package_path)
    print(f"Moved '{old_package_path}' to '{new_package_path}'")
    shutil.move(new_package_path / f"{OLD_NAME}.java", new_package_path / f"{new_name}.java")
    print(f"Renamed '{OLD_NAME}.java' to '{new_name}.java'")

    # Remove the empty com/example folders the move left behind.
    for folder in reversed(old_package_path.parents):
        if folder != Path("src/main/java") and folder.is_relative_to("src/main/java") \
                and folder.exists() and not any(folder.iterdir()):
            folder.rmdir()


if __name__ == "__main__":
    main()
