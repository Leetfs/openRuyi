# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           colorconv
%define go_import_path  github.com/crazy3lf/colorconv

Name:           go-github-crazy3lf-colorconv
Version:        1.2.0
Release:        %autorelease
Summary:        Color space conversion helpers for Go
License:        MIT
URL:            https://github.com/crazy3lf/colorconv
#!RemoteAsset:  sha256:1c49f15aa7aeb2071d2f61cafed580a2f3769b85f0fc2dfd36f73dde727b7e81
Source0:        https://github.com/crazy3lf/colorconv/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/crazy3lf/colorconv) = %{version}

%description
colorconv provides functions for converting colors between RGB, HSL, HSV, and
hexadecimal representations in Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
