# Obsidian Web Clipper Templates

Templates for [Obsidian Web Clipper](https://github.com/obsidianmd/obsidian-clipper).

To install templates, see instructions in the official [Obsidian Web Clipper documentation](https://help.obsidian.md/web-clipper/templates) repo.

> [!NOTE]
> These templates match my current Obsidian vault structure, so you may need to adjust the **Note location** to match _your_ vault structure after importing.

## Templates

- [Default (Generic)](./templates/default-clipper.json)
- [Goodreads](./templates/goodreads-clipper.json)
- [Google Maps](./templates/google-maps-clipper.json)
- [IMDB (Movies)](./templates/imdb-movie-clipper.json)
- [IMDB (TV series)](./templates/imdb-tv-series-clipper.json)
- [Recipes (Generic)](./templates/recipes-clipper.json)
- [Steam Game](./templates/steam-game-clipper.json)
- [Wikipedia](./templates/wikipedia-clipper.json)
- [YouTube](./templates/youtube-clipper.json)

## Backup

[Web Clipper 0.8.4](https://github.com/obsidianmd/obsidian-clipper/releases/tag/0.8.4) can now export all templates, but it does so as as a single settings file.  `split_export.py` splits that file into one JSON file per template (the same format as exporting each template one-at-a-time).

### Requirements

Either [uv](https://docs.astral.sh/uv/), or [Nix](https://nixos.org/) with flakes enabled. The script has no other dependencies.

With Nix, `nix develop` opens a shell with `uv` and Python ready to go.

### Steps

1. In the Web Clipper extension, open **Settings** and use the option to export all settings. This downloads a single JSON file (e.g. `obsidian-web-clipper-settings.json`).
2. From the root of this repo, split it into the `templates/` folder:

   ```sh
   uv run ./scripts/split_export.py path/to/obsidian-web-clipper-settings.json templates
   ```

   or, with Nix:

   ```sh
   nix run . -- path/to/obsidian-web-clipper-settings.json templates
   ```

3. Review the changes and commit:

   ```sh
   git diff
   git add templates
   git commit -m "Update templates"
   ```

Files are named after each template (`YouTube` becomes `youtube-clipper.json`) and overwrite their previous versions. If you rename a template in Web Clipper, the script will writes a new file with the new name and leave the old one untouched, so delete it and update the list above.

> [!WARNING]
> The full settings export also contains other settings (such as Interpreter configuration), which may include API keys. Don't commit the raw export file to a public repo. The split template files don't include those settings.

## Restore

1. Open the Web Clipper **Settings** and go to any template in the list.
2. Click **Import** in the top right, or drag and drop the `.json` files from `templates/` anywhere in the template area. You can select several files at once.
3. Adjust the **Note location** if your vault structure differs.

The split files don't record the order of your templates. Web Clipper uses the first template whose trigger matches, so drag the templates into the order you want after importing, with more specific templates above general ones.