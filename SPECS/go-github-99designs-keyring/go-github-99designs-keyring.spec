# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           keyring
%define go_import_path  github.com/99designs/keyring

Name:           go-github-99designs-keyring
Version:        1.2.2
Release:        %autorelease
Summary:        Uniform Go API over desktop credential storage engines
License:        MIT
URL:            https://github.com/99designs/keyring
#!RemoteAsset:  sha256:fcf00da720a2d3673884d3593b30ad5f84bbf9484f2dd36a08be5a5ac9b207fe
Source0:        https://github.com/99designs/keyring/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Go 1.27 vet rejects a non-constant format string in pass_test.go; skip pass
# and Secret Service tests requiring external pass/D-Bus daemons in OBS roots.
BuildOption(check):  -vet=off -skip '^(TestPassKeyring|TestLibSecret)'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/dvsekhvalnov/jose2go)
BuildRequires:  go(github.com/godbus/dbus)
BuildRequires:  go(github.com/gsterjov/go-libsecret)
BuildRequires:  go(github.com/mtibben/percent)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)

Provides:       go(github.com/99designs/keyring) = %{version}

Requires:       go(github.com/dvsekhvalnov/jose2go)
Requires:       go(github.com/godbus/dbus)
Requires:       go(github.com/gsterjov/go-libsecret)
Requires:       go(github.com/mtibben/percent)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)

%description
keyring provides a common Go interface to secure credential storage backends
including Secret Service, KWallet, kernel keyctl, pass, and encrypted files.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
