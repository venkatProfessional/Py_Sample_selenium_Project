import os
import shutil

def rename_project_folder_safe(expected_old_name, new_folder_name):
    """
    Safely rename the project folder ONLY if the current folder name matches the expected one.
    """
    cwd = os.getcwd()
    current_folder_name = os.path.basename(cwd)
    parent_dir = os.path.dirname(cwd)

    print(f"📂 Current Project Name: {current_folder_name}")

    if current_folder_name != expected_old_name:
        raise ValueError(
            f"❌ Mismatch: Current project folder is '{current_folder_name}', "
            f"but you expected '{expected_old_name}'. Rename aborted!"
        )

    old_path = cwd
    new_path = os.path.join(parent_dir, new_folder_name)

    if os.path.exists(new_path):
        raise FileExistsError(f"❌ A folder named '{new_folder_name}' already exists in {parent_dir}")

    shutil.move(old_path, new_path)
    print(f"✅ Project folder renamed successfully: {new_path}")
    return new_path


if __name__ == "__main__":
    try:
        # Just print current project name (no rename)
        current_folder_name = os.path.basename(os.getcwd())
        print(f"📂 Current Project Name: {current_folder_name}")

        # Uncomment this to actually rename
        rename_project_folder_safe(expected_old_name="PY_SE_SAMPLE",
                                   new_folder_name="PY_SE_SAMPLE_Project")
    except Exception as e:
        print(f"Error: {e}")
