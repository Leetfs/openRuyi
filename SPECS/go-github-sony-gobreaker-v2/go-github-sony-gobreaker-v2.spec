# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gobreaker
%define go_import_path  github.com/sony/gobreaker/v2

Name:           go-github-sony-gobreaker-v2
Version:        2.4.0
Release:        %autorelease
Summary:        Circuit breaker implementation for Go (v2)
License:        MIT
URL:            https://github.com/sony/gobreaker
#!RemoteAsset:  sha256:f03475b8c44b415aa4edaa17075c91cd8a70b2523ffe5108a4cbb63167557380
Source0:        https://github.com/sony/gobreaker/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(github.com/sony/gobreaker/v2) = %{version}

%description
Package gobreaker implements the Circuit Breaker pattern in Go (v2 module).

%prep -a
# Promote the v2 module directory to the package root while keeping top-level
# README.md and LICENSE. Exclude the optional v2/redis submodule.
rm -rf example go.mod go.sum gobreaker.go gobreaker_test.go v2/redis
mv v2/* .
rmdir v2

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
