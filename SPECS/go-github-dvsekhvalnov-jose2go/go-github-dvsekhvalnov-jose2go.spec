# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           jose2go
%define go_import_path  github.com/dvsekhvalnov/jose2go

Name:           go-github-dvsekhvalnov-jose2go
Version:        1.13.0
Release:        %autorelease
Summary:        JOSE and JWT signing, encryption, and compression library for Go
License:        MIT
URL:            https://github.com/dvsekhvalnov/jose2go
#!RemoteAsset:  sha256:fb5c3de9ff5bf21e5e1d8596f0fc2567712ad923fc035efe80c9bffd9d2ca07e
Source0:        https://github.com/dvsekhvalnov/jose2go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules
# Go 1.27 compress/flate produces a shorter valid deflated output than the hardcoded 32-byte length assertion.
Patch2000:      2000-test-do-not-hardcode-deflated-ciphertext-length.patch

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(gopkg.in/check.v1)

Provides:       go(github.com/dvsekhvalnov/jose2go) = %{version}

%description
jose2go is a pure Go implementation of Javascript Object Signing and Encryption
(JOSE) and JSON Web Token (JWT) signing, encryption, and compression.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
