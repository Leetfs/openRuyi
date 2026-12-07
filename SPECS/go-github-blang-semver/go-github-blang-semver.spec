# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           semver
%define go_import_path  github.com/blang/semver

Name:           go-github-blang-semver
Version:        3.5.1
Release:        %autorelease
Summary:        Semantic Versioning library written in Go
License:        MIT
URL:            https://github.com/blang/semver
#!RemoteAsset:  sha256:3d9da53f4c2d3169bfa9b25f2f36f301a37556a47259c870881524c643c69c57
Source0:        https://github.com/blang/semver/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Go 1.27 vet rejects %q format on custom wildcardType in legacy range_test.go.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/blang/semver) = %{version}

%description
semver is a Semantic Versioning 2.0.0 parsing, comparison, and range-matching
library for Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
