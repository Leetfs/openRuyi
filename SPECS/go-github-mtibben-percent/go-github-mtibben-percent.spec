# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           percent
%define go_import_path  github.com/mtibben/percent

Name:           go-github-mtibben-percent
Version:        0.2.1
Release:        %autorelease
Summary:        Percent-encoding helpers for strings in Go
License:        MIT
URL:            https://github.com/mtibben/percent
#!RemoteAsset:  sha256:495f5cc935909d229d574ce11fd77d4a97e35ea3fe2d539fabc45d5f258c003e
Source0:        https://github.com/mtibben/percent/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/mtibben/percent) = %{version}

%description
Package percent escapes and unescapes strings using RFC 3986 percent-encoding.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
