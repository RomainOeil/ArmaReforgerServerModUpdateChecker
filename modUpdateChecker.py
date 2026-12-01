import sys
from pathlib import Path
import json
import re
import requests
from bs4 import BeautifulSoup

workshop_url = "https://reforger.armaplatform.com/workshop/"
regex_version = r"(\d+\.\d+\.\d+)"

def search_for_mods(config):
    mods_to_update = []
    for mod in config["game"]["mods"]:
        print(f"[INFO] Checking mod: {mod['name']}, ID: {mod['modId']}, Version: {mod['version']}")
        url = workshop_url + str(mod['modId'])
        try:
            response = requests.get(url)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')
            info_panel = soup.find_all('dd', class_='flex items-center gap-1')
            if '%' in info_panel[0].text.strip():
                version_element = info_panel[1].text.strip()
            else:
                version_element = info_panel[0].text.strip()
            is_version_match = re.search(regex_version, version_element)
            if not is_version_match:
                print(f"[WARNING] Could not find a valid version number for mod '{mod['name']}' (ID: {mod['modId']}). Skipping.")
                continue

            if version_element != mod['version']:
                print(f"[UPDATE] Mod '{mod['name']}' (ID: {mod['modId']}) has a new version: {version_element} (current: {mod['version']})")
                mods_to_update.append({"name": mod['name'], "modId": mod['modId'], "current_version": mod['version'], "new_version": version_element})
            else:
                print(f"[INFO] Mod '{mod['name']}' (ID: {mod['modId']}) is up to date.")
        except requests.RequestException as e:
            print(f"[ERROR] Failed to fetch mod page for '{mod['name']}' (ID: {mod['modId']}): {e}")
            continue

    print("[INFO] Finished checking mods.")
    return mods_to_update

def help():
    print("Usage: modUpdateChecker.py <string:path_to_config_json> [bool:update_config]")
    print("<string:path_to_config_json> - Path to the JSON configuration file containing mod information.")
    print("[bool:update_config] - Optional flag to indicate whether to update the configuration. Defaults to False if not provided.")

def main(args):
    if len(args) == 0:
        help()
        return 1
    elif len(args) > 2:
        print("[ERROR] Too many arguments provided.")
        help()
        return 1

    mods_path = Path(args[0])
    update_config = args[1].lower() == 'true' if len(args) > 1 else False

    if not mods_path.exists():
        print(f"[ERROR] The provided path '{mods_path}' does not exist.")
        return 1
    elif not mods_path.is_file():
        print(f"[ERROR] The provided path '{mods_path}' is not a file.")
        return 1
    elif not mods_path.suffix == '.json':
        print(f"[ERROR] The provided path '{mods_path}' is not a json file.")
        return 1
    print(f"[INFO] Checking for updates in mods in config json: {mods_path}")

    if update_config:
        print("[INFO] Update config flag is set to True. The configuration will be updated if necessary.")
    else:
        print("[INFO] Update config flag is set to False. The configuration will not be updated.")

    with open(mods_path, 'r') as f:
        try:
            config = json.load(f)
            print(f"[SUCCESS] Loaded config from '{mods_path}'")
        except json.JSONDecodeError as e:
            print(f"[ERROR] Failed to parse JSON file '{mods_path}': {e}")
            return 1

    mods_to_update = search_for_mods(config)

    if len(mods_to_update) != 0:
        print(f"\n\n[INFO] Found {len(mods_to_update)} mods that can be updated.")
    for mod in mods_to_update:
        print(f"[UPDATE] Mod '{mod['name']}' (ID: {mod['modId']}) can be updated from version {mod['current_version']} to {mod['new_version']}.")

    if update_config and mods_to_update:
        print("\n\n[INFO] Updating configuration file with new mod versions...")
        for mod in mods_to_update:
            for config_mod in config["game"]["mods"]:
                if config_mod['modId'] == mod['modId']:
                    print(f"[INFO] Updating mod '{config_mod['name']}' (ID: {config_mod['modId']}) from version {config_mod['version']} to {mod['new_version']}.")
                    config_mod['version'] = mod['new_version']
                    break
        with open(mods_path, 'w') as f:
            json.dump(config, f, indent=4)
            print(f"[SUCCESS] Updated configuration file '{mods_path}' with new mod versions.")

    print("\n")
    if update_config and not mods_to_update:
        print("[INFO] No mods needed updating. Configuration file remains unchanged.")
    elif update_config and mods_to_update:
        print(f"[INFO] Configuration file has been updated with the latest mod versions for {len(mods_to_update)} mods.")
    elif not update_config and mods_to_update:
        print(f"[INFO] {len(mods_to_update)} mods are available for update, but the configuration file was not updated because the update_config flag is set to False.")
    elif not update_config and not mods_to_update:
        print("[INFO] All mods are up to date. No updates available.")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))