# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           rasterx
%define go_import_path  github.com/srwiley/rasterx
%define commit_id       2ab79fcdd4ef8b552e5b4e4b43d24f74fc87aa61

Name:           go-github-srwiley-rasterx
Version:        0+git20261209.2ab79fc
Release:        %autorelease
Summary:        Pure Go 2D vector graphics rasterizer
License:        BSD-3-Clause
URL:            https://github.com/srwiley/rasterx
#!RemoteAsset:  sha256:36d317a7adf08a3bff3046c89d51baaac60442b32f9028f7469173dcedd01d43
Source0:        https://github.com/srwiley/rasterx/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/image)

Provides:       go(github.com/srwiley/rasterx) = %{version}

Requires:       go(golang.org/x/image)

%description
rasterx implements a pure Go 2D vector graphics rasterizer supporting SVG
paths, strokes, fills, gradients, and dashed lines.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
