# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gu
%define go_import_path  github.com/muhlemmer/gu

Name:           go-github-muhlemmer-gu
Version:        0.3.1
Release:        %autorelease
Summary:        Generic utility functions for Go
License:        Unlicense
URL:            https://github.com/muhlemmer/gu
#!RemoteAsset:  sha256:82edcfb021b3f69bc4c8fb0b2a972893def3f059d11278dfdcedb7deda69bcf9
Source0:        https://github.com/muhlemmer/gu/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/muhlemmer/gu) = %{version}

%description
Package gu provides generic helper functions for pointers, slices, and maps in
Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
