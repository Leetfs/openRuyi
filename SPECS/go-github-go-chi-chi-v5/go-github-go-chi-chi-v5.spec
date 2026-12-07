# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           chi
%define go_import_path  github.com/go-chi/chi/v5

Name:           go-github-go-chi-chi-v5
Version:        5.3.2
Release:        %autorelease
Summary:        Lightweight, idiomatic and composable router for Go HTTP services
License:        MIT
URL:            https://github.com/go-chi/chi
#!RemoteAsset:  sha256:d9428d95a1ff5105c6e050e5f351140ebc8c00b6545ceccdea533429a4c286db
Source0:        https://github.com/go-chi/chi/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/go-chi/chi/v5) = %{version}

%description
chi is a lightweight, idiomatic and composable router for building Go HTTP
services, built on top of the standard net/http library with zero external
dependencies.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
