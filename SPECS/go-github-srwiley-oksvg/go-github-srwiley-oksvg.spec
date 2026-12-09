# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           oksvg
%define go_import_path  github.com/srwiley/oksvg
%define commit_id       be6e8873101c44443f4a5f471c3e50cbe38bab5e

Name:           go-github-srwiley-oksvg
Version:        0+git20261209.be6e887
Release:        %autorelease
Summary:        SVG 2.0 icon parser and rasterizer for Go
License:        BSD-3-Clause
URL:            https://github.com/srwiley/oksvg
#!RemoteAsset:  sha256:edbf3136e6e3b135b6a2b17b6caf977d75975eb75af21ea1dc5f8ae6ff4fdc6f
Source0:        https://github.com/srwiley/oksvg/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/srwiley/rasterx)
BuildRequires:  go(golang.org/x/image)
BuildRequires:  go(golang.org/x/net)

Provides:       go(github.com/srwiley/oksvg) = %{version}

Requires:       go(github.com/srwiley/rasterx)
Requires:       go(golang.org/x/image)
Requires:       go(golang.org/x/net)

%description
oksvg is a Go library that parses and rasterizes a subset of the SVG 2.0
specification using rasterx.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
