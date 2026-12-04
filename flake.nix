{
  description = "Codo: AI agents and bots on the plans you already pay for";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAll = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
      # The version is read from the top of the single file, so the flake never needs a bump.
      head = builtins.substring 0 8192 (builtins.readFile ./codo);
      lines = builtins.filter builtins.isString (builtins.split "\n" head);
      found = builtins.filter (m: m != null) (map (builtins.match ''VERSION = "([^"]+)".*'') lines);
      version = builtins.head (builtins.head found);
    in
    {
      packages = forAll (pkgs: rec {
        codo = pkgs.stdenvNoCC.mkDerivation {
          pname = "codo";
          inherit version;
          src = pkgs.lib.fileset.toSource {
            root = ./.;
            fileset = pkgs.lib.fileset.unions [ ./codo ./LICENSE ];
          };
          nativeBuildInputs = [ pkgs.makeWrapper ];
          dontBuild = true;
          # Codo is one Python file with no dependencies beyond the standard library.
          # The Nix store is read only, so updates come from Nix: background updates are off.
          installPhase = ''
            runHook preInstall
            install -Dm644 codo $out/libexec/codo/codo
            install -Dm644 LICENSE $out/share/licenses/codo/LICENSE
            makeWrapper ${pkgs.python3}/bin/python3 $out/bin/codo \
              --add-flags $out/libexec/codo/codo \
              --set-default CODO_NO_AUTO_UPDATE 1
            runHook postInstall
          '';
          doInstallCheck = true;
          installCheckPhase = ''
            HOME=$TMPDIR CODO_LANG=en $out/bin/codo version | grep -F ${version}
          '';
          meta = {
            description = "AI agents and bots on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API or a local model";
            homepage = "https://github.com/DomaAI/Codo";
            license = pkgs.lib.licenses.asl20;
            mainProgram = "codo";
            platforms = pkgs.lib.platforms.unix;
          };
        };
        default = codo;
      });

      apps = forAll (pkgs: rec {
        codo = { type = "app"; program = "${self.packages.${pkgs.stdenv.hostPlatform.system}.codo}/bin/codo"; };
        default = codo;
      });
    };
}
