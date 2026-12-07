# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           shorthand
%define go_import_path  github.com/danielgtaylor/shorthand/v2

Name:           go-github-danielgtaylor-shorthand-v2
Version:        2.4.0
Release:        %autorelease
Summary:        CLI-friendly JSON superset parser and query library for Go
License:        MIT
URL:            https://github.com/danielgtaylor/shorthand
#!RemoteAsset:  sha256:caf734db82a9f7fbbec875aabd512210ef89e026bc2c04a57a79e210ad9f85bf
Source0:        https://github.com/danielgtaylor/shorthand/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Go 1.27 vet rejects non-constant format strings in NewError calls in get.go.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/danielgtaylor/mexpr)
BuildRequires:  go(github.com/fxamacker/cbor/v2)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(github.com/danielgtaylor/shorthand/v2) = %{version}

Requires:       go(github.com/danielgtaylor/mexpr)
Requires:       go(github.com/fxamacker/cbor/v2)

%description
Shorthand is a CLI-friendly JSON superset and expression query library for Go,
supporting concise key/value syntax, CBOR marshaling, and mexpr queries.

%prep -a
# Remove standalone benchmark and CLI subpackages that require unpackaged
# third-party modules (gojq and go-toml v1).
rm -rf benchmarks cmd

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
