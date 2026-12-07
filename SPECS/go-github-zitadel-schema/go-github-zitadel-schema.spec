# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           schema
%define go_import_path  github.com/zitadel/schema

Name:           go-github-zitadel-schema
Version:        1.3.2
Release:        %autorelease
Summary:        Convert structs to and from form values in Go
License:        BSD-3-Clause
URL:            https://github.com/zitadel/schema
#!RemoteAsset:  sha256:a535848dbb0b18d8c89267e8845d0d601b99d5169e76f2d8768b619c874b6ac7
Source0:        https://github.com/zitadel/schema/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/zitadel/schema) = %{version}

%description
Package schema converts Go structs to and from URL form values, maintained as a
fork of gorilla/schema by ZITADEL.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
