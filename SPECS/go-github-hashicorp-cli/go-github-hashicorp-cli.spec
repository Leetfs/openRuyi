# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cli
%define go_import_path  github.com/hashicorp/cli

Name:           go-github-hashicorp-cli
Version:        1.1.7
Release:        %autorelease
Summary:        Go library for implementing command-line interfaces
License:        MPL-2.0
URL:            https://github.com/hashicorp/cli
#!RemoteAsset:  sha256:0bf7954aae16d2a4a1b220e5f2cb9f4ac06193ce207479bcdb9394067b051088
Source0:        https://github.com/hashicorp/cli/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Masterminds/sprig/v3)
BuildRequires:  go(github.com/armon/go-radix)
BuildRequires:  go(github.com/bgentry/speakeasy)
BuildRequires:  go(github.com/fatih/color)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/posener/complete)

Provides:       go(github.com/hashicorp/cli) = %{version}

Requires:       go(github.com/Masterminds/sprig/v3)
Requires:       go(github.com/armon/go-radix)
Requires:       go(github.com/bgentry/speakeasy)
Requires:       go(github.com/fatih/color)
Requires:       go(github.com/mattn/go-isatty)
Requires:       go(github.com/posener/complete)

%description
cli is a Go library maintained by HashiCorp for implementing command-line
interfaces with subcommands, help output, autocomplete, and UI helpers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
