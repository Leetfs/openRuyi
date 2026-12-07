# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           humanlog
%define go_import_path  github.com/aybabtme/humanlog

Name:           go-github-aybabtme-humanlog
Version:        0.4.1
Release:        %autorelease
Summary:        Human-friendly structured log handling library for Go
License:        Apache-2.0
URL:            https://github.com/humanlogio/humanlog
#!RemoteAsset:  sha256:12018abc42c3f62bcf9f4739ec1e6e0016ff993a4566e531d428d866253b2f8e
Source0:        https://github.com/humanlogio/humanlog/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/aybabtme/rgbterm)
BuildRequires:  go(github.com/fatih/color)
BuildRequires:  go(github.com/go-logfmt/logfmt)
BuildRequires:  go(github.com/kr/logfmt)
BuildRequires:  go(github.com/mattn/go-colorable)
BuildRequires:  go(github.com/urfave/cli)

Provides:       go(github.com/aybabtme/humanlog) = %{version}

Requires:       go(github.com/aybabtme/rgbterm)
Requires:       go(github.com/fatih/color)
Requires:       go(github.com/go-logfmt/logfmt)
Requires:       go(github.com/kr/logfmt)
Requires:       go(github.com/mattn/go-colorable)
Requires:       go(github.com/urfave/cli)

%description
This package provides the legacy v0.4.1 Go source library for humanlog under
its original github.com/aybabtme/humanlog import path.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
