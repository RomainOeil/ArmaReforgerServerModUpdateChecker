# ArmaReforgerServerModUpdateChecker
A simple Python script that check if the mods in a config file of a server are all up-to-date and can update the config if possible.

It look in the config file of the server, given in parameter, and for each mod, check the Arma Reforger Workshop website to compare the last version to the one the config file and detect if they are different and need an update.
And parameter allow the script to modify the config file to update the version of mods needing update.

The script in the console all actions and mods checked by it and display a list of mods needing update at the end, showing the version in the config file and the last version.

**It only change the mod info on the config file, it DOESN'T update the installed version of the mod. You will still need to start the server to download the update**

## Requirements
<ul>
    <li><a href="https://www.python.org/downloads/">Python</a> >= 3.10.0 to run the script</li>
    <li><a href="(https://pip.pypa.io/en/stable/installation/">Pip</a> to install the dependecies if needed (Come default if installed Python from python.org)</li>
    <li><a href="https://pypi.org/project/requests/">Requests</a>, for requests to the Arma Refoger Workshop website, included in [requirements.txt](requirements.txt)</li>
    <li><a href="https://pypi.org/project/beautifulsoup4/">Beautifulsoup4</a>, for parsing the webpage and finding mod version, included in [requirements.txt](requirements.txt)</li>
</ul>

You can check your Python version by typing `python --version` in a terminal.

## Installing requirements
The project include a [requirements.txt](requirements.txt) to install easily the requirements. Open a terminal in the project folder and execute:
>pip install -r requirements.txt

Once the requirements are installed, you can now execute the project anywhere on your PC.

## Executing the script
Place [modUpdateChecker.py](modUpdateChecker.py) where you want, for example, right next to the config file of your server and open a terminal here.
Type:
>python modUpdateChecker.py <string:path_to_config_json> [bool:update_config]

<ul>
    <li><code>path_to_config_json</code>: It is the path to the config file, if the script and config are in the same folder, just typing the name of the file is enough. The script can also take path to the file.</li>
    <li><code>update_config</code>: Optional boolean flag, False by default. If False, the script will only list the mods needing updates. If True, it will also change the config file to update the mod inside.</li>
</ul>
