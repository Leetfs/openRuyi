# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cors-go
%define go_import_path  connectrpc.com/cors

Name:           go-connectrpc-cors
Version:        0.1.0
Release:        %autorelease
Summary:        Helpers to configure CORS for Connect servers
License:        Apache-2.0
URL:            https://github.com/connectrpc/cors-go
#!RemoteAsset:  sha256:7244428f873e9cd408dc723fe7b96421a9c11e9d867e3b945fb5c7ff872381ab
Source0:        https://github.com/connectrpc/cors-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(connectrpc.com/cors) = %{version}

%description
Package cors provides helpers to configure cross-origin resource sharing (CORS)
for Connect HTTP servers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
