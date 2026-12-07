# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-nanoid
%define go_import_path  github.com/matoous/go-nanoid

Name:           go-github-matoous-go-nanoid
Version:        1.5.1
Release:        %autorelease
Summary:        Tiny, secure, URL-friendly unique string ID generator for Go
License:        MIT
URL:            https://github.com/matoous/go-nanoid
#!RemoteAsset:  sha256:3d41c3d03810eb0b5dc3cdf92f18cd7f8d8516428b58881abf728c53aaddf988
Source0:        https://github.com/matoous/go-nanoid/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/matoous/go-nanoid) = %{version}

%description
go-nanoid is a Go implementation of NanoID, a compact, cryptographically strong,
URL-friendly unique string ID generator.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
