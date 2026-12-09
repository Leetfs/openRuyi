# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           flatjson
%define go_import_path  github.com/aybabtme/flatjson
%define commit_id       dfee75a600e6e4e6a255d900e4f74a28c552245d

Name:           go-github-aybabtme-flatjson
Version:        0.1.2+git20261209.dfee75a
Release:        %autorelease
Summary:        Fast streaming JSON parser for Go
License:        MIT
URL:            https://github.com/aybabtme/flatjson
#!RemoteAsset:  sha256:e93ceca8de822211fbf6e64bacd6f22704ac7a80464b298b69098dd6da01fd1f
Source0:        https://github.com/aybabtme/flatjson/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/buger/jsonparser)
BuildRequires:  go(github.com/valyala/fastjson)

Provides:       go(github.com/aybabtme/flatjson) = %{version}

%description
flatjson provides fast, low-allocation scanning of flat JSON objects in Go so
callers can decode only the fields they need.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
