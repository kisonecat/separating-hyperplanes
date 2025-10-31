# shell.nix
{ pkgs ? import <nixpkgs> {} }:
let
  better_profanity = pkgs.python3Packages.buildPythonPackage rec {
    pname = "better-profanity";
    version = "0.7.0";
    # Fetch the tarball from Python Package Index (underscore in filename)
    src = pkgs.fetchurl {
      url = "https://files.pythonhosted.org/packages/source/b/better-profanity/better_profanity-0.7.0.tar.gz";
      # SHA256 of the source distribution (verified on PyPI)
      sha256 = "8a6fdc8606d7471e7b5f6801917eca98ec211098262e82f62da4f5de3a73145b"; # ([pypi.org](https://pypi.org/project/better-profanity/))
    };
    doCheck = false;
    propagatedBuildInputs = [ ];
    };
    
  my-python-packages = p: with p; [
    wordfreq
    better_profanity 
    (buildPythonPackage rec {
      pname = "sentence-transformers";
      version = "2.2.2";
      src = fetchPypi {
        inherit pname version;
        sha256 = "28YBY7J94hB2yaMNJLW3tvoFFB1ozyVT+pp3v3mikTY=";
      };
      doCheck = false;
      propagatedBuildInputs = [
        pkgs.python3Packages.numpy
        pkgs.python3Packages.scikit-learn
        pkgs.python3Packages.torch
        pkgs.python3Packages.sentencepiece
        pkgs.python3Packages.huggingface-hub
        pkgs.python3Packages.transformers
        pkgs.python3Packages.nltk
        pkgs.python3Packages.openai
        pkgs.python3Packages.torchvision
        pkgs.python3Packages.tqdm
        pkgs.python3Packages.geopy
        pkgs.python3Packages.xlsxwriter
        pkgs.python3Packages.notmuch
        pkgs.python3Packages.joblib
        pkgs.python3Packages.requests
        pkgs.python3Packages.scipy
        pkgs.python3Packages.ipwhois
        pkgs.python3Packages.scikitlearn
        pkgs.python3Packages.pandas
        pkgs.python3Packages.openpyxl
        pkgs.python3Packages.levenshtein
      ];
    })
  ];
  my-python = pkgs.python3.withPackages my-python-packages;
in my-python.env

# HSA_OVERRIDE_GFX_VERSION=9.0.0 
