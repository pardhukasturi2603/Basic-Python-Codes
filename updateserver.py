def update_server_config(file_path, key, value):
    updated = False

    with open(file_path, 'r') as file:
        lines = file.readlines()

    with open(file_path, 'w') as file:
        for line in lines:
            stripped = line.strip()

            # Skip comments and empty lines
            if stripped.startswith("#") or "=" not in stripped:
                file.write(line)
                continue

            current_key, _ = stripped.split("=", 1)

            if current_key == key:
                file.write(f"{key}={value}\n")
                updated = True
            else:
                file.write(line)

        # Add key if it was not found
        if not updated:
            file.write(f"\n{key}={value}\n")