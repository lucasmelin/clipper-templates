{
  description = "Development environment for Obsidian Web Clipper templates";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAllSystems = f:
        nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      # `nix develop` -> shell with uv and Python; then run the script directly:
      #   ./scripts/split_exports.py obsidian-web-clipper-settings.json templates
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShell {
          packages = [ pkgs.uv pkgs.python3 ];
          env = {
            # Use the Nix-provided Python instead of letting uv download one
            UV_PYTHON_DOWNLOADS = "never";
            UV_PYTHON = "${pkgs.python3}/bin/python3";
          };
        };
      });

      # `nix run . -- obsidian-web-clipper-settings.json templates`
      apps = forAllSystems (pkgs: {
        default = {
          type = "app";
          program = "${pkgs.writeShellApplication {
            name = "split-clipper-templates";
            runtimeInputs = [ pkgs.uv pkgs.python3 ];
            text = ''
              export UV_PYTHON_DOWNLOADS=never
              export UV_PYTHON=${pkgs.python3}/bin/python3
              exec uv run --script ${./scripts/split_export.py} "$@"
            '';
          }}/bin/split-clipper-templates";
        };
      });
    };
}
