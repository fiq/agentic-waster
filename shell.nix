{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  buildInputs = [
    pkgs.python311
    pkgs.python311Packages."scikit-learn"
    pkgs.python311Packages.flask
    pkgs.git
    pkgs.vim
    pkgs.tmux
    pkgs.nodejs
  ];

  shellHook = ''
    export PATH=$HOME/.local/bin:$PATH
    echo "Local agentic dev environment ready"
  '';
}

