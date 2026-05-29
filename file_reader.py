import os

VALID_EXTENSIONS = (
    ".java",
    ".xml",
    ".yml",
    ".yaml",
    ".properties",
    ".sql",

    ".js",
    ".jsx",
    ".ts",
    ".tsx",

    ".html",
    ".css",
    ".scss",

    ".json",

    ".py",

    ".cs",

    ".go",

    ".php",

    ".md",

    ".txt",   # Added

    ".log",   # Optional - recommended

    ".out"    # Optional - recommended

    ".csv"
)

IGNORE_FOLDERS = {
    ".git",
    ".idea",
    "target",
    "build",
    "node_modules"
}


def read_project(project_path):

    files_data = []

    for root, dirs, files in os.walk(project_path):

        dirs[:] = [d for d in dirs if d not in IGNORE_FOLDERS]

        for file in files:

            if file.endswith(VALID_EXTENSIONS):

                full_path = os.path.join(root, file)

                try:

                    with open(
                        full_path,
                        "r",
                        encoding="utf-8",
                        errors="ignore"
                    ) as f:

                        files_data.append({
                            "path": full_path,
                            "filename": file,
                            "content": f.read()
                        })

                except Exception:
                    pass

    return files_data