{ pkgs ? import <nixpkgs> { } }:
pkgs.mkShell {
  buildInputs = with pkgs; [
    python312
    python312Packages.tkinter
    python312Packages.pip
  ];

  shellHook = ''
    echo "Python guessing game environment ready."
    echo "Run: python src/guess.py"
  '';
}
